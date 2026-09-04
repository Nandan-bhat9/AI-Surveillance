"""
KAVACH — Fire & Smoke Model Fine-tuning
=======================================
Trains the existing fire.pt on the D-Fire dataset.
Run in terminal — live progress visible.

Usage:
  cd C:\AI-Surveillance
  $env:PYTHONUNBUFFERED="1"
  python fire_detection\train_fire.py
"""

import sys, shutil, pathlib, datetime, yaml, argparse
sys.stdout.reconfigure(line_buffering=True)

# ─── Paths ────────────────────────────────────────────────────────────────────
ROOT        = pathlib.Path(__file__).parent.parent.resolve()
DATASET     = pathlib.Path(r"C:\Users\Lenovo\Documents\DATASET KAVACH\archive")
RESULTS_DIR = ROOT / "fire_detection" / "results"
MODEL_IN    = ROOT / "models" / "fire.pt"
MODEL_OUT   = ROOT / "models" / "fire.pt"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

# ─── Training config ──────────────────────────────────────────────────────────
EPOCHS_P1 = 10     # frozen backbone warmup
EPOCHS_P2 = 50     # full fine-tune
IMGSZ     = 640
BATCH     = 16     # reduce to 8 if you get CUDA out-of-memory
LR        = 5e-4


def make_yaml():
    """Create data.yaml pointing to the archive dataset."""
    DATA_YAML = RESULTS_DIR / "dfire_data.yaml"
    cfg = {
        "path" : str(DATASET),
        "train": str(DATASET / "train" / "images"),
        "val"  : str(DATASET / "test"  / "images"),
        "nc"   : 2,
        "names": {0: "fire", 1: "smoke"},
    }
    with open(DATA_YAML, "w") as f:
        yaml.dump(cfg, f)
    return DATA_YAML


def find_latest_checkpoint():
    """Find the most recent last.pt in the results directory."""
    checkpoints = sorted(RESULTS_DIR.rglob("last.pt"), key=lambda p: p.stat().st_mtime)
    return checkpoints[-1] if checkpoints else None


def main():
    from ultralytics import YOLO

    parser = argparse.ArgumentParser()
    parser.add_argument("--resume", action="store_true",
                        help="Resume from the last saved checkpoint")
    args = parser.parse_args()

    # ── Resume mode ──────────────────────────────────────────────────────────
    if args.resume:
        ckpt = find_latest_checkpoint()
        if ckpt is None:
            print("[ERROR] No checkpoint found in fire_detection/results/. Cannot resume.")
            sys.exit(1)
        print(f"\n  Resuming from: {ckpt}")
        print(f"  (Delete this file to start fresh)\n")
        model = YOLO(str(ckpt))
        model.train(resume=True)
        print("\n  [OK] Resume complete.")
        return

    RUN_NAME = f"dfire_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"

    train_imgs = list((DATASET / "train" / "images").glob("*.jpg")) + \
                 list((DATASET / "train" / "images").glob("*.png"))
    val_imgs   = list((DATASET / "test"  / "images").glob("*.jpg")) + \
                 list((DATASET / "test"  / "images").glob("*.png"))

    print("=" * 70)
    print("  KAVACH — Fire & Smoke Model Fine-tuning on D-Fire")
    print("=" * 70)
    print(f"  Train images : {len(train_imgs):,}")
    print(f"  Val images   : {len(val_imgs):,}")
    print(f"  Base model   : {MODEL_IN}")
    print(f"  Run name     : {RUN_NAME}")
    print(f"  Batch / imgsz: {BATCH} / {IMGSZ}")
    print("=" * 70)

    DATA_YAML = make_yaml()

    # ── Phase 1: Frozen backbone warmup ───────────────────────────────────────
    print(f"\n{'─'*70}")
    print(f"  Phase 1: Frozen backbone warmup — {EPOCHS_P1} epochs")
    print(f"{'─'*70}\n")

    model = YOLO(str(MODEL_IN))
    model.train(
        data            = str(DATA_YAML),
        epochs          = EPOCHS_P1,
        imgsz           = IMGSZ,
        batch           = BATCH,
        lr0             = LR,
        lrf             = 0.1,
        freeze          = 10,
        project         = str(RESULTS_DIR),
        name            = RUN_NAME + "_phase1",
        exist_ok        = True,
        patience        = 5,
        save            = True,
        device          = 0,
        workers         = 0,        # 0 = no multiprocessing (Windows safe)
        label_smoothing = 0.1,
        verbose         = True,
    )

    phase1_best = RESULTS_DIR / (RUN_NAME + "_phase1") / "weights" / "best.pt"
    if not phase1_best.exists():
        phase1_best = RESULTS_DIR / (RUN_NAME + "_phase1") / "weights" / "last.pt"
    print(f"\n  Phase 1 complete. Best: {phase1_best.name}")

    # ── Phase 2: Full fine-tuning ─────────────────────────────────────────────
    print(f"\n{'─'*70}")
    print(f"  Phase 2: Full fine-tuning — {EPOCHS_P2} epochs (all layers unlocked)")
    print(f"{'─'*70}\n")

    model2 = YOLO(str(phase1_best))
    model2.train(
        data            = str(DATA_YAML),
        epochs          = EPOCHS_P2,
        imgsz           = IMGSZ,
        batch           = BATCH,
        lr0             = LR * 0.1,
        lrf             = 0.01,
        freeze          = 0,
        project         = str(RESULTS_DIR),
        name            = RUN_NAME + "_phase2",
        exist_ok        = True,
        patience        = 15,
        save            = True,
        device          = 0,
        workers         = 0,        # 0 = no multiprocessing (Windows safe)
        label_smoothing = 0.05,
        cos_lr          = True,
        mosaic          = 1.0,
        mixup           = 0.1,
        verbose         = True,
    )

    phase2_best = RESULTS_DIR / (RUN_NAME + "_phase2") / "weights" / "best.pt"
    if not phase2_best.exists():
        phase2_best = RESULTS_DIR / (RUN_NAME + "_phase2") / "weights" / "last.pt"

    # ── Results ───────────────────────────────────────────────────────────────
    print(f"\n{'='*70}")
    print(f"  Training complete!")
    print(f"  Best model: {phase2_best}")
    print(f"{'='*70}")

    backup = MODEL_OUT.parent / f"backup_fire_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.pt"
    shutil.copy2(MODEL_OUT, backup)
    print(f"\n  Old model backed up: {backup.name}")

    ans = input("\n  Deploy to production? Replaces models/fire.pt\n  Type 'yes' to deploy: ")
    if ans.strip().lower() == "yes":
        shutil.copy2(phase2_best, MODEL_OUT)
        print("  [OK] Deployed to models/fire.pt")
    else:
        print(f"  Skipped. Model at: {phase2_best}")


if __name__ == "__main__":
    main()
