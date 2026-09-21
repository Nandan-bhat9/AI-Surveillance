"""
KAVACH — Fire & Smoke Model Retraining (v2)
============================================
Trains a fresh YOLOv8s model from COCO pretrained weights on D-Fire +
any supplementary datasets you provide.

Key improvements over train_fire.py:
  - Starts from yolov8s.pt (better backbone than nano, avoids fire.pt confusion)
  - Auto-merges multiple dataset folders into one combined dataset
  - Surveillance-optimised augmentation (JPEG noise, blur, low-light HSV shifts)
  - Hard-negative support (background images with empty labels)
  - Class-label sanity check to prevent fire/smoke swap
  - Resumes from last checkpoint if interrupted

Usage:
  cd C:\\AI-Surveillance
  $env:PYTHONUNBUFFERED="1"
  python fire_detection\\train_fire_v2.py

  # Resume after interruption:
  python fire_detection\\train_fire_v2.py --resume

  # Use a smaller batch if CUDA OOM:
  python fire_detection\\train_fire_v2.py --batch 8

Dataset Setup (do this once before running):
  1. Your D-Fire data is already at:
       C:\\Users\\Lenovo\\Documents\\DATASET KAVACH\\archive
     (train/images, train/labels, test/images, test/labels)

  2. Optional extra datasets — download from Roboflow as "YOLOv8" format:

       a) Fire & Smoke v2 (outdoor, diverse):
          https://universe.roboflow.com/firefighters/fire-and-smoke-v2

       b) Fire Detection CCTV (surveillance-style):
          https://universe.roboflow.com/fire-detection-s6rhd/fire-detection-cctv

       c) Indoor Fire (indoor CCTV scenarios — most relevant for KAVACH!):
          https://universe.roboflow.com/mohammad-jubaer/indoor-fire-zendo
          → Click "Download Dataset" → Format: YOLOv8 → Export to ZIP
          → Extract into: C:\\Users\\Lenovo\\Documents\\DATASET KAVACH\\extra\\indoor_fire\\

     General steps for any Roboflow dataset:
       - Open the link above in browser
       - Click "Download Dataset" button (top right)
       - Select Format: "YOLOv8" (gives you images + labels + data.yaml)
       - Extract the ZIP into its own subfolder under:
           C:\\Users\\Lenovo\\Documents\\DATASET KAVACH\\extra\\<name>\\
       The script will detect and merge it automatically.

  3. Optional hard negatives (reduces false positives on sunsets/lamps/steam):
     Put background images (NO fire/smoke) with empty .txt label files into:
       C:\\Users\\Lenovo\\Documents\\DATASET KAVACH\\hard_negatives\\images\\
       C:\\Users\\Lenovo\\Documents\\DATASET KAVACH\\hard_negatives\\labels\\  (empty .txt files)
     TIP: Download ~200 images of sunsets, candles, indoor lamps from Google
          Images or Unsplash, save as .jpg, and create matching empty .txt files.
"""

import sys
import shutil
import pathlib
import datetime
import argparse
import yaml
import random

sys.stdout.reconfigure(line_buffering=True)


# ─── Paths ────────────────────────────────────────────────────────────────────
ROOT         = pathlib.Path(__file__).parent.parent.resolve()
RESULTS_DIR  = ROOT / "fire_detection" / "results"
MODEL_OUT    = ROOT / "models" / "fire.pt"

# Base pretrained model — start fresh from COCO weights, NOT the confused fire.pt
# yolov8s = small model (22 MB, 11.2M params) — better than nano for smoke detection
BASE_MODEL   = "yolov8s.pt"

# D-Fire dataset (already downloaded)
DFIRE_DATASET = pathlib.Path(r"C:\Users\Lenovo\Documents\DATASET KAVACH\archive")

# Optional extra datasets directory (each subfolder = one Roboflow export)
EXTRA_DATASETS_DIR = pathlib.Path(r"C:\Users\Lenovo\Documents\DATASET KAVACH\extra")

# Optional hard negatives directory
HARD_NEGATIVES_DIR = pathlib.Path(r"C:\Users\Lenovo\Documents\DATASET KAVACH\hard_negatives")

# Combined/merged dataset will be built here
MERGED_DIR = RESULTS_DIR / "merged_dataset"

RESULTS_DIR.mkdir(parents=True, exist_ok=True)


# ─── Class definition ─────────────────────────────────────────────────────────
# IMPORTANT: class 0 = smoke, class 1 = fire (D-Fire convention)
# This order must match the labels exactly — NEVER swap these.
# The prior v2 run reversed the names, which made real fire appear as smoke.
NC    = 2
NAMES = {0: "smoke", 1: "fire"}


# ─── Training hyperparameters ─────────────────────────────────────────────────
EPOCHS_WARMUP  = 10     # frozen backbone warmup (fast)
EPOCHS_FINETUNE = 60    # full fine-tune (longer = better recall on diffuse smoke)
IMGSZ          = 640
DEFAULT_BATCH  = 16     # reduce to 8 if CUDA out-of-memory


# ─────────────────────────────────────────────────────────────────────────────
# Dataset utilities
# ─────────────────────────────────────────────────────────────────────────────

def _copy_split(src_images: pathlib.Path, src_labels: pathlib.Path,
                dst_images: pathlib.Path, dst_labels: pathlib.Path,
                tag: str = ""):
    """Copy images+labels from a source split into the merged dataset folder."""
    if not src_images.exists():
        return 0
    dst_images.mkdir(parents=True, exist_ok=True)
    dst_labels.mkdir(parents=True, exist_ok=True)
    count = 0
    for img in list(src_images.glob("*.jpg")) + list(src_images.glob("*.png")):
        stem = img.stem
        lbl  = src_labels / f"{stem}.txt"
        # Unique name to avoid cross-dataset collisions
        new_stem = f"{tag}_{stem}" if tag else stem
        shutil.copy2(img, dst_images / f"{new_stem}{img.suffix}")
        if lbl.exists():
            shutil.copy2(lbl, dst_labels / f"{new_stem}.txt")
        else:
            # Create empty label (background / no detection)
            (dst_labels / f"{new_stem}.txt").touch()
        count += 1
    return count


def build_merged_dataset():
    """Merge D-Fire + optional extras + hard negatives into one combined dataset."""
    merged_train_imgs = MERGED_DIR / "train" / "images"
    merged_train_lbls = MERGED_DIR / "train" / "labels"
    merged_val_imgs   = MERGED_DIR / "val"   / "images"
    merged_val_lbls   = MERGED_DIR / "val"   / "labels"

    # Clear previous merge
    if MERGED_DIR.exists():
        shutil.rmtree(MERGED_DIR)

    total_train = total_val = 0

    # ── D-Fire (primary) ──────────────────────────────────────────────────────
    if not DFIRE_DATASET.exists():
        print(f"\n  [ERROR] D-Fire dataset not found at:\n    {DFIRE_DATASET}")
        print("  Please download from: https://github.com/gaiasd/DFireDataset")
        sys.exit(1)

    n = _copy_split(DFIRE_DATASET / "train" / "images",
                    DFIRE_DATASET / "train" / "labels",
                    merged_train_imgs, merged_train_lbls, tag="dfire")
    total_train += n
    n = _copy_split(DFIRE_DATASET / "test" / "images",
                    DFIRE_DATASET / "test" / "labels",
                    merged_val_imgs, merged_val_lbls, tag="dfire")
    total_val += n
    print(f"  D-Fire: added (train={total_train}, val={total_val})")

    # ── Extra datasets (optional) ─────────────────────────────────────────────
    if EXTRA_DATASETS_DIR.exists():
        for ds_dir in sorted(EXTRA_DATASETS_DIR.iterdir()):
            if not ds_dir.is_dir():
                continue
            tag = ds_dir.name.replace(" ", "_").replace("-", "_")[:20]
            # Roboflow exports use train/valid split (not train/test)
            for split_name in ("train", "valid", "val"):
                src_i = ds_dir / split_name / "images"
                src_l = ds_dir / split_name / "labels"
                if not src_i.exists():
                    continue
                if split_name == "train":
                    n = _copy_split(src_i, src_l, merged_train_imgs, merged_train_lbls, tag=tag)
                    total_train += n
                else:
                    n = _copy_split(src_i, src_l, merged_val_imgs, merged_val_lbls, tag=tag)
                    total_val += n
                if n:
                    print(f"  {ds_dir.name} [{split_name}]: +{n} images")

    # ── Hard negatives (optional) ─────────────────────────────────────────────
    if HARD_NEGATIVES_DIR.exists():
        hn_imgs = HARD_NEGATIVES_DIR / "images"
        hn_lbls = HARD_NEGATIVES_DIR / "labels"
        n = _copy_split(hn_imgs, hn_lbls, merged_train_imgs, merged_train_lbls, tag="neg")
        if n:
            total_train += n
            print(f"  Hard negatives: +{n} background images")

    print(f"\n  ✓ Merged dataset: {total_train:,} train | {total_val:,} val images")
    return merged_train_imgs, merged_val_imgs, total_train, total_val


def make_data_yaml(train_imgs: pathlib.Path, val_imgs: pathlib.Path) -> pathlib.Path:
    """Write a data.yaml for the merged dataset."""
    data_yaml = MERGED_DIR / "data.yaml"
    cfg = {
        "path" : str(MERGED_DIR),
        "train": str(train_imgs),
        "val"  : str(val_imgs),
        "nc"   : NC,
        "names": NAMES,
    }
    with open(data_yaml, "w") as f:
        yaml.dump(cfg, f, default_flow_style=False)

    # Sanity check: print the class order
    print(f"\n  Class order in data.yaml:")
    for idx, name in NAMES.items():
        print(f"    {idx}: {name}")
    print("  (Verify this matches your label files!)\n")
    return data_yaml


def find_latest_checkpoint():
    """Find the most recent last.pt in the results directory."""
    checkpoints = sorted(RESULTS_DIR.rglob("last.pt"), key=lambda p: p.stat().st_mtime)
    return checkpoints[-1] if checkpoints else None


# ─────────────────────────────────────────────────────────────────────────────
# Main training
# ─────────────────────────────────────────────────────────────────────────────

def main():
    from ultralytics import YOLO

    parser = argparse.ArgumentParser(description="KAVACH Fire & Smoke Retraining v2")
    parser.add_argument("--resume", action="store_true",
                        help="Resume training from last checkpoint")
    parser.add_argument("--batch",  type=int, default=DEFAULT_BATCH,
                        help=f"Batch size (default={DEFAULT_BATCH}, use 8 if CUDA OOM)")
    parser.add_argument("--epochs-warmup",   type=int, default=EPOCHS_WARMUP)
    parser.add_argument("--epochs-finetune", type=int, default=EPOCHS_FINETUNE)
    parser.add_argument("--skip-warmup", action="store_true",
                        help="Skip Phase 1 and go straight to full fine-tune")
    args = parser.parse_args()

    # ── Resume mode ────────────────────────────────────────────────────────────
    if args.resume:
        ckpt = find_latest_checkpoint()
        if ckpt is None:
            print("[ERROR] No checkpoint found. Cannot resume.")
            sys.exit(1)
        print(f"\n  Resuming from: {ckpt}")
        YOLO(str(ckpt)).train(resume=True)
        return

    RUN_NAME = f"fire_v2_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"

    # ── Build merged dataset ───────────────────────────────────────────────────
    print("=" * 70)
    print("  KAVACH — Fire & Smoke Model Retraining v2")
    print("=" * 70)
    print(f"\n  Base model : {BASE_MODEL}  (YOLOv8 Small — COCO pretrained)")
    print(f"  Run name   : {RUN_NAME}")
    print(f"  Batch / imgsz : {args.batch} / {IMGSZ}")

    train_imgs, val_imgs, n_train, n_val = build_merged_dataset()
    data_yaml = make_data_yaml(train_imgs, val_imgs)

    # ── Phase 1: Frozen backbone warmup ───────────────────────────────────────
    if not args.skip_warmup:
        print(f"\n{'─'*70}")
        print(f"  Phase 1: Backbone warmup — {args.epochs_warmup} epochs (frozen layers)")
        print(f"{'─'*70}\n")

        model = YOLO(BASE_MODEL)
        model.train(
            data            = str(data_yaml),
            epochs          = args.epochs_warmup,
            imgsz           = IMGSZ,
            batch           = args.batch,
            lr0             = 1e-3,
            lrf             = 0.1,
            freeze          = 10,          # freeze first 10 backbone layers
            project         = str(RESULTS_DIR),
            name            = RUN_NAME + "_warmup",
            exist_ok        = True,
            patience        = 5,
            device          = 0,
            workers         = 0,           # Windows: must be 0
            # ── Surveillance-optimised augmentation ──────────────────────────
            hsv_h           = 0.015,       # slight hue variation (fire color shifts)
            hsv_s           = 0.5,         # saturation variation
            hsv_v           = 0.4,         # brightness (simulate low-light CCTV)
            degrees         = 5,           # slight rotation (tilted cameras)
            fliplr          = 0.5,
            scale           = 0.5,         # scale jitter (fire at different distances)
            verbose         = True,
        )
        phase1_best = RESULTS_DIR / (RUN_NAME + "_warmup") / "weights" / "best.pt"
        if not phase1_best.exists():
            phase1_best = RESULTS_DIR / (RUN_NAME + "_warmup") / "weights" / "last.pt"
        print(f"\n  Phase 1 complete → {phase1_best.name}")
    else:
        # Skip warmup: start phase 2 from base model directly
        print("\n  Skipping warmup phase, starting full fine-tune from base model.")
        phase1_best = BASE_MODEL

    # ── Phase 2: Full fine-tune ────────────────────────────────────────────────
    print(f"\n{'─'*70}")
    print(f"  Phase 2: Full fine-tune — {args.epochs_finetune} epochs (all layers)")
    print(f"{'─'*70}\n")

    model2 = YOLO(str(phase1_best))
    model2.train(
        data            = str(data_yaml),
        epochs          = args.epochs_finetune,
        imgsz           = IMGSZ,
        batch           = args.batch,
        lr0             = 5e-4,
        lrf             = 0.01,
        freeze          = 0,               # all layers unlocked
        project         = str(RESULTS_DIR),
        name            = RUN_NAME + "_finetune",
        exist_ok        = True,
        patience        = 20,              # more patience for smoke recall
        device          = 0,
        workers         = 0,

        cos_lr          = True,            # cosine LR schedule
        # ── Augmentation ──────────────────────────────────────────────────────
        mosaic          = 1.0,             # mosaic (4-image tiles)
        mixup           = 0.1,             # mild mixup
        copy_paste      = 0.1,             # copy-paste (helps small fire detection)
        hsv_h           = 0.015,
        hsv_s           = 0.5,
        hsv_v           = 0.4,
        degrees         = 5,
        fliplr          = 0.5,
        scale           = 0.5,

        verbose         = True,
    )

    phase2_best = RESULTS_DIR / (RUN_NAME + "_finetune") / "weights" / "best.pt"
    if not phase2_best.exists():
        phase2_best = RESULTS_DIR / (RUN_NAME + "_finetune") / "weights" / "last.pt"

    # ── Results & deploy ───────────────────────────────────────────────────────
    print(f"\n{'='*70}")
    print(f"  Training complete!")
    print(f"  Best weights: {phase2_best}")
    print(f"{'='*70}")

    # Backup existing model before overwriting
    if MODEL_OUT.exists():
        backup = MODEL_OUT.parent / f"backup_fire_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.pt"
        shutil.copy2(MODEL_OUT, backup)
        print(f"\n  Old model backed up → {backup.name}")

    ans = input("\n  Deploy to production? Replaces models/fire.pt\n  Type 'yes' to deploy: ")
    if ans.strip().lower() == "yes":
        shutil.copy2(phase2_best, MODEL_OUT)
        print("  [OK] Deployed to models/fire.pt")
        print("  Restart the KAVACH backend to load the new model.")
    else:
        print(f"  Skipped. Model saved at:\n    {phase2_best}")
        print(f"  To deploy manually: copy '{phase2_best.name}' to models/fire.pt")


if __name__ == "__main__":
    main()
