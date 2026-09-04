"""
KAVACH — Fire & Smoke Model Fine-tuning on D-Fire Dataset
==========================================================
Fine-tunes the existing YOLOv8n fire/smoke checkpoint on the D-Fire dataset
(21,527 images: fire + smoke classes, CCTV + outdoor + aerial scenarios).

Dataset: D-Fire (Pedro Vinícius Almeida Borges de Venâncio et al., 2022)
Kaggle:  https://www.kaggle.com/datasets/

Strategy:
  Phase 1 (10 epochs): Frozen backbone  — warm up detection head only
  Phase 2 (50 epochs): Full fine-tuning — all layers trainable

Result is saved to:
  C:/AI-Surveillance/fire_detection/results/<run_name>/weights/best.pt
  And deployed to: C:/AI-Surveillance/models/fire.pt  (if you confirm)

Usage:
  python fire_detection/train_fire.py
  python fire_detection/train_fire.py --skip-download
  python fire_detection/train_fire.py --dataset-path "C:/path/to/dfire"
"""

import sys
import os
import argparse
import shutil
import subprocess
import pathlib
import datetime

sys.stdout.reconfigure(line_buffering=True)

ROOT_DIR    = pathlib.Path(__file__).parent.parent.resolve()
RESULTS_DIR = ROOT_DIR / "fire_detection" / "results"
MODELS_DIR  = ROOT_DIR / "models"

DEFAULT_DATASET_PATH = pathlib.Path(r"C:\Users\Lenovo\Documents\DATASET KAVACH\D-Fire")

CHECKPOINT_IN  = ROOT_DIR / "models" / "fire.pt"
CHECKPOINT_OUT = MODELS_DIR / "fire.pt"

RESULTS_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Argument parsing
# ---------------------------------------------------------------------------

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-download",  action="store_true",
                        help="Skip Kaggle download, dataset already on disk")
    parser.add_argument("--dataset-path",   type=str, default=None,
                        help="Path to D-Fire root folder (overrides default)")
    parser.add_argument("--epochs-phase1",  type=int, default=10,
                        help="Head-only warmup epochs (default 10)")
    parser.add_argument("--epochs-phase2",  type=int, default=50,
                        help="Full fine-tuning epochs (default 50)")
    parser.add_argument("--imgsz",          type=int, default=640,
                        help="Training image size (default 640)")
    parser.add_argument("--batch",          type=int, default=16,
                        help="Batch size (default 16, reduce if OOM)")
    parser.add_argument("--lr",             type=float, default=1e-4,
                        help="Initial learning rate (default 1e-4)")
    return parser.parse_args()


# ---------------------------------------------------------------------------
# Dataset download
# ---------------------------------------------------------------------------

def download_dfire(dest: pathlib.Path):
    """Download D-Fire from Kaggle."""
    print("\n" + "="*70)
    print("Downloading D-Fire dataset from Kaggle...")
    print("="*70)

    dest.mkdir(parents=True, exist_ok=True)

    slugs = [
        "phucnsp/d-fire-dataset",
        "sovitrath/d-fire-fire-smoke-detection-dataset",
        "avnishsinha/d-fire",
    ]

    for slug in slugs:
        print(f"  Trying: kaggle datasets download -d {slug}")
        try:
            result = subprocess.run(
                ["kaggle", "datasets", "download", "-d", slug,
                 "--unzip", "-p", str(dest)],
                capture_output=True, text=True, timeout=600
            )
            if result.returncode == 0:
                print(f"  [OK] Downloaded from {slug}")
                return dest
            else:
                print(f"  [SKIP] {slug}: {result.stderr.strip()[:120]}")
        except FileNotFoundError:
            print("  [ERROR] kaggle CLI not found. Install: pip install kaggle")
            print("  Ensure C:\\Users\\Lenovo\\.kaggle\\kaggle.json exists.")
            sys.exit(1)
        except subprocess.TimeoutExpired:
            print(f"  [SKIP] {slug}: timeout")

    print("\n[ERROR] All Kaggle slugs failed.")
    print("  Download D-Fire manually and run with --dataset-path")
    sys.exit(1)


# ---------------------------------------------------------------------------
# Dataset validation
# ---------------------------------------------------------------------------

def find_yaml(dataset_root: pathlib.Path) -> pathlib.Path:
    candidates = list(dataset_root.rglob("data.yaml")) + \
                 list(dataset_root.rglob("dataset.yaml"))
    if not candidates:
        print(f"\n[ERROR] No data.yaml found under {dataset_root}")
        sys.exit(1)
    yaml_path = candidates[0]
    print(f"  Found data.yaml: {yaml_path}")
    return yaml_path


def validate_and_patch_yaml(yaml_path: pathlib.Path) -> pathlib.Path:
    import yaml
    with open(yaml_path, "r") as f:
        cfg = yaml.safe_load(f)

    print(f"\n  Classes in dataset : {cfg.get('names')}")
    print(f"  Number of classes  : {cfg.get('nc')}")

    dataset_root = yaml_path.parent

    for split in ("train", "val", "valid", "test"):
        if split in cfg and cfg[split]:
            p = pathlib.Path(cfg[split])
            if not p.is_absolute():
                cfg[split] = str(dataset_root / p)

    if "valid" in cfg and "val" not in cfg:
        cfg["val"] = cfg.pop("valid")

    for split in ("train", "val"):
        img_dir = pathlib.Path(cfg.get(split, ""))
        if img_dir.exists():
            n = len(list(img_dir.rglob("*.jpg")) + list(img_dir.rglob("*.png")))
            print(f"  {split:6s}: {n} images in {img_dir}")

    out_yaml = RESULTS_DIR / "dfire_data.yaml"
    with open(out_yaml, "w") as f:
        yaml.dump(cfg, f, default_flow_style=False)

    return out_yaml


# ---------------------------------------------------------------------------
# Training
# ---------------------------------------------------------------------------

def train(args, yaml_path: pathlib.Path):
    from ultralytics import YOLO

    run_name = f"dfire_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"

    print("\n" + "="*70)
    print(f"  Starting fine-tuning on D-Fire")
    print(f"  Base checkpoint : {CHECKPOINT_IN}")
    print(f"  Run name        : {run_name}")
    print("="*70)

    # Phase 1: Frozen backbone warmup
    print(f"\nPhase 1: Head warmup ({args.epochs_phase1} epochs, backbone frozen)")
    model = YOLO(str(CHECKPOINT_IN))
    model.train(
        data            = str(yaml_path),
        epochs          = args.epochs_phase1,
        imgsz           = args.imgsz,
        batch           = args.batch,
        lr0             = args.lr,
        lrf             = 0.1,
        freeze          = 10,
        project         = str(RESULTS_DIR),
        name            = run_name + "_phase1",
        exist_ok        = True,
        patience        = 5,
        save            = True,
        plots           = True,
        device          = 0,
        workers         = 4,
        label_smoothing = 0.1,
        augment         = True,
    )

    phase1_best = RESULTS_DIR / (run_name + "_phase1") / "weights" / "best.pt"
    if not phase1_best.exists():
        phase1_best = RESULTS_DIR / (run_name + "_phase1") / "weights" / "last.pt"
    print(f"  Phase 1 done. Best: {phase1_best}")

    # Phase 2: Full fine-tuning
    print(f"\nPhase 2: Full fine-tuning ({args.epochs_phase2} epochs, all layers)")
    model2 = YOLO(str(phase1_best))
    model2.train(
        data            = str(yaml_path),
        epochs          = args.epochs_phase2,
        imgsz           = args.imgsz,
        batch           = args.batch,
        lr0             = args.lr * 0.1,
        lrf             = 0.01,
        freeze          = 0,
        project         = str(RESULTS_DIR),
        name            = run_name + "_phase2",
        exist_ok        = True,
        patience        = 15,
        save            = True,
        plots           = True,
        device          = 0,
        workers         = 4,
        label_smoothing = 0.05,
        augment         = True,
        cos_lr          = True,
        mosaic          = 1.0,
        mixup           = 0.1,
    )

    phase2_best = RESULTS_DIR / (run_name + "_phase2") / "weights" / "best.pt"
    if not phase2_best.exists():
        phase2_best = RESULTS_DIR / (run_name + "_phase2") / "weights" / "last.pt"

    print(f"  Phase 2 done. Best: {phase2_best}")
    return phase2_best, run_name


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    args = parse_args()

    dataset_root = pathlib.Path(args.dataset_path) if args.dataset_path else DEFAULT_DATASET_PATH

    print("=" * 70)
    print("  KAVACH — Fire & Smoke Model Fine-tuning on D-Fire")
    print("=" * 70)
    print(f"  Dataset path : {dataset_root}")
    print(f"  Base model   : {CHECKPOINT_IN}")

    if not args.skip_download and not dataset_root.exists():
        download_dfire(dataset_root)
    elif args.skip_download:
        print("  [--skip-download] Using existing dataset.")
    else:
        print(f"  [OK] Dataset folder found: {dataset_root}")

    yaml_path = find_yaml(dataset_root)
    patched_yaml = validate_and_patch_yaml(yaml_path)

    best_weights, run_name = train(args, patched_yaml)

    # Backup + deploy
    print("\n" + "=" * 70)
    backup_path = MODELS_DIR / f"backup_fire_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.pt"
    shutil.copy2(CHECKPOINT_OUT, backup_path)
    print(f"  Backed up old model: {backup_path.name}")

    answer = input(f"\n  Deploy to production? This will REPLACE:\n"
                   f"    {CHECKPOINT_OUT}\n"
                   f"  Type 'yes' to deploy, anything else to skip: ")
    if answer.strip().lower() == "yes":
        shutil.copy2(best_weights, CHECKPOINT_OUT)
        print(f"  [OK] Deployed to models/fire.pt")
    else:
        print(f"  Skipped. New model at: {best_weights}")

    print("\n" + "=" * 70)
    print(f"  Done! Run name: {run_name}")
    print("=" * 70)


if __name__ == "__main__":
    main()
