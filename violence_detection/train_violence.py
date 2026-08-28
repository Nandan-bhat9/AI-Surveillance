"""
KAVACH - Violence Model Fine-tuning on RWF-2000
================================================
Fine-tunes the existing X3D-M checkpoint on the RWF-2000 dataset
(1000 fight + 1000 non-fight real surveillance clips).

Result (2026-08-28):  Best val_acc=90.5%  TPR=87.0%  FPR=6.0%  at epoch 8
Deployed to:          violence_detection/models/final/final_x3d_realtime.pt

Strategy:
  Phase 1 (epochs 1-5):  Frozen backbone, train classification head only (fast)
  Phase 2 (epochs 6-15): Unfreeze full backbone for end-to-end fine-tuning

Dataset expected at:
  C:/Users/Lenovo/Documents/rwf2000/RWF-2000/
    train_fight = DATASET_ROOT / "train" / "Train_Fight"
    train_norm  = DATASET_ROOT / "train" / "Train_NonFight"
    val_fight   = DATASET_ROOT / "val"   / "Val_Fight"
    val_norm    = DATASET_ROOT / "val"   / "Val_NonFight"

Usage:
  python violence_detection/train_violence.py
  python violence_detection/train_violence.py --epochs 10 --lr 5e-5
  python violence_detection/train_violence.py --phase head_only  # just phase 1
"""

import argparse
import sys
sys.stdout.reconfigure(line_buffering=True)
import json
import os
import pathlib
import random
import time
import datetime
from collections import OrderedDict

import cv2
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader

try:
    from pytorchvideo.models.hub import x3d_m
except ImportError:
    print("[ERROR] pytorchvideo not installed. Run: pip install pytorchvideo")
    sys.exit(1)

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

ROOT_DIR      = pathlib.Path(__file__).parent.parent
CHECKPOINT_IN = ROOT_DIR / "violence_detection" / "models" / "final" / "final_x3d_realtime.pt"
RESULTS_DIR   = ROOT_DIR / "violence_detection" / "results" / "rwf2000_training"
DATASET_ROOT  = pathlib.Path(r"C:\Users\Lenovo\Documents\DATASET KAVACH\RWF-2000\RWF-2000")

NUM_FRAMES  = 16
FRAME_SIZE  = 224
BATCH_SIZE  = 4       # safe for 6GB VRAM; reduce to 2 if OOM
DEVICE      = torch.device("cuda" if torch.cuda.is_available() else "cpu")

MEAN = torch.tensor([0.45, 0.45, 0.45]).view(3, 1, 1, 1)
STD  = torch.tensor([0.225, 0.225, 0.225]).view(3, 1, 1, 1)

# ---------------------------------------------------------------------------
# Dataset
# ---------------------------------------------------------------------------

class RWFVideoDataset(Dataset):
    """
    Loads RWF-2000 videos from:
      <root>/<split>/Fight/*.avi
      <root>/<split>/NonFight/*.avi

    Samples NUM_FRAMES evenly spaced from each video.
    Applies temporal jitter during training (random start offset).
    """

    def __init__(self, root: pathlib.Path, split: str, augment: bool = True):
        self.augment = augment
        self.samples = []  # list of (path, label)

        # RWF-2000 uses Train_Fight/Train_NonFight and Val_Fight/Val_NonFight
        prefix = "Train" if split == "train" else "Val"
        label_map = {f"{prefix}_Fight": 1, f"{prefix}_NonFight": 0}

        for label_name, label_idx in label_map.items():
            folder = root / split / label_name
            if not folder.exists():
                print(f"[WARN] Missing: {folder}")
                continue
            for ext in ("*.avi", "*.mp4", "*.mpeg"):
                for p in sorted(folder.glob(ext)):
                    self.samples.append((p, label_idx))

        random.shuffle(self.samples)
        fight_n    = sum(1 for _, l in self.samples if l == 1)
        nonfight_n = sum(1 for _, l in self.samples if l == 0)
        print(f"  [{split}] {len(self.samples)} videos: {fight_n} fight, {nonfight_n} non-fight")

    def __len__(self):
        return len(self.samples)

    def _load_frames(self, path: pathlib.Path) -> list:
        cap = cv2.VideoCapture(str(path))
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        if total < NUM_FRAMES:
            total = NUM_FRAMES  # will repeat last frame

        # Training: random start within first 20% of video
        if self.augment and total > NUM_FRAMES * 2:
            max_start = total // 5
            start = random.randint(0, max_start)
            end   = min(start + total * 4 // 5, total)
        else:
            start, end = 0, total

        indices = [int(start + (end - start) * i / NUM_FRAMES) for i in range(NUM_FRAMES)]
        frames = []
        for idx in indices:
            idx = min(idx, total - 1)
            cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
            ok, frame = cap.read()
            if ok:
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frames.append(frame)
            elif frames:
                frames.append(frames[-1])
            else:
                frames.append(np.zeros((FRAME_SIZE, FRAME_SIZE, 3), dtype=np.uint8))
        cap.release()

        # Pad if needed
        while len(frames) < NUM_FRAMES:
            frames.append(frames[-1])
        return frames[:NUM_FRAMES]

    def _to_tensor(self, frames: list) -> torch.Tensor:
        tensors = []
        for f in frames:
            # Random horizontal flip during training
            if self.augment and random.random() < 0.5:
                f = f[:, ::-1].copy()
            resized = cv2.resize(f, (FRAME_SIZE, FRAME_SIZE))
            t = torch.from_numpy(resized).float().permute(2, 0, 1) / 255.0
            tensors.append(t)
        video = torch.stack(tensors, dim=1)     # 3 x T x H x W
        return (video - MEAN) / STD

    def __getitem__(self, idx):
        path, label = self.samples[idx]
        try:
            frames = self._load_frames(path)
            tensor = self._to_tensor(frames)
        except Exception as e:
            print(f"[WARN] Failed to load {path.name}: {e} — using zeros")
            tensor = torch.zeros(3, NUM_FRAMES, FRAME_SIZE, FRAME_SIZE)
        return tensor, label

# ---------------------------------------------------------------------------
# Model loading
# ---------------------------------------------------------------------------

def load_checkpoint():
    """Load the existing KAVACH X3D-M checkpoint."""
    print(f"Loading checkpoint: {CHECKPOINT_IN}")
    model = x3d_m(pretrained=False)
    model.blocks[5].proj = nn.Sequential(nn.Identity(), nn.Linear(2048, 2))

    ckpt  = torch.load(str(CHECKPOINT_IN), map_location="cpu", weights_only=False)
    state = ckpt["model"]
    clean = OrderedDict(
        (k[len("backbone."):] if k.startswith("backbone.") else k, v)
        for k, v in state.items()
    )
    model.load_state_dict(clean, strict=True)
    print(f"  Loaded. Best epoch was: {ckpt.get('best_epoch')} / {ckpt.get('epochs_run')}")
    print(f"  Original val accuracy: {ckpt.get('final_metrics', {}).get('acc', '?')}")
    return model

def freeze_backbone(model):
    """Freeze all layers except the classification head."""
    for name, param in model.named_parameters():
        if "proj" not in name:
            param.requires_grad = False
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    total     = sum(p.numel() for p in model.parameters())
    print(f"  Frozen backbone: {trainable:,} / {total:,} params trainable")

def unfreeze_last_blocks(model, n_blocks=2):
    """Unfreeze the last n X3D blocks for full fine-tuning."""
    for name, param in model.named_parameters():
        param.requires_grad = True  # unfreeze everything first
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    print(f"  Full unfreeze: {trainable:,} params trainable")

# ---------------------------------------------------------------------------
# Training loop
# ---------------------------------------------------------------------------

def train_epoch(model, loader, optimizer, criterion, device):
    model.train()
    total_loss, correct, total = 0.0, 0, 0
    for batch_idx, (videos, labels) in enumerate(loader):
        videos = videos.to(device, non_blocking=True)
        labels = labels.to(device, non_blocking=True)

        optimizer.zero_grad()
        outputs = model(videos)
        loss    = criterion(outputs, labels)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()

        total_loss += loss.item()
        preds       = outputs.argmax(dim=1)
        correct    += (preds == labels).sum().item()
        total      += labels.size(0)

        if (batch_idx + 1) % 20 == 0:
            print(f"    batch {batch_idx+1}/{len(loader)}  "
                  f"loss={total_loss/(batch_idx+1):.4f}  "
                  f"acc={correct/total*100:.1f}%")

    return total_loss / len(loader), correct / total

@torch.inference_mode()
def eval_epoch(model, loader, criterion, device):
    model.eval()
    total_loss, correct, total = 0.0, 0, 0
    tp = fp = fn = tn = 0
    for videos, labels in loader:
        videos = videos.to(device)
        labels = labels.to(device)
        outputs = model(videos)
        loss    = criterion(outputs, labels)
        total_loss += loss.item()
        preds       = outputs.argmax(dim=1)
        correct    += (preds == labels).sum().item()
        total      += labels.size(0)
        for p, l in zip(preds.cpu(), labels.cpu()):
            if l == 1 and p == 1: tp += 1
            elif l == 0 and p == 1: fp += 1
            elif l == 1 and p == 0: fn += 1
            else: tn += 1

    acc = correct / total
    tpr = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0.0
    f1  = 2*tp / (2*tp + fp + fn) if (2*tp + fp + fn) > 0 else 0.0
    return total_loss / len(loader), acc, tpr, fpr, f1, {"tp":tp,"fp":fp,"fn":fn,"tn":tn}

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--epochs",   type=int,   default=15)
    parser.add_argument("--lr",       type=float, default=5e-5)
    parser.add_argument("--batch",    type=int,   default=BATCH_SIZE)
    parser.add_argument("--phase",    choices=["both", "head_only", "full"], default="both")
    parser.add_argument("--workers",  type=int,   default=2)
    args = parser.parse_args()

    print("=" * 70)
    print("  KAVACH - Violence Model Fine-tuning on RWF-2000")
    print("=" * 70)
    print(f"  Device    : {DEVICE}" + (f" ({torch.cuda.get_device_name(0)})" if DEVICE.type=='cuda' else ""))
    print(f"  Epochs    : {args.epochs}")
    print(f"  LR        : {args.lr}")
    print(f"  Batch     : {args.batch}")
    print(f"  Phase     : {args.phase}")
    print(f"  Dataset   : {DATASET_ROOT}")
    print()

    if not DATASET_ROOT.exists():
        print(f"[ERROR] Dataset not found at {DATASET_ROOT}")
        print("  Please extract RWF-2000 there first.")
        sys.exit(1)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Datasets
    print("Loading datasets...")
    train_ds = RWFVideoDataset(DATASET_ROOT, "train", augment=True)
    val_ds   = RWFVideoDataset(DATASET_ROOT, "val",   augment=False)

    train_loader = DataLoader(train_ds, batch_size=args.batch, shuffle=True,
                              num_workers=args.workers, pin_memory=True, drop_last=True)
    val_loader   = DataLoader(val_ds,   batch_size=args.batch, shuffle=False,
                              num_workers=args.workers, pin_memory=True)
    print()

    # Model
    model = load_checkpoint().to(DEVICE)
    criterion = nn.CrossEntropyLoss(label_smoothing=0.1)

    # Phase configuration
    phase1_epochs = 5  if args.phase == "both" else (args.epochs if args.phase == "head_only" else 0)
    phase2_epochs = args.epochs - phase1_epochs if args.phase in ("both", "full") else 0

    history = []
    best_val_acc = 0.0
    best_epoch   = 0
    best_ckpt_path = RESULTS_DIR / "best_rwf2000.pt"

    # ── Phase 1: Head only ────────────────────────────────────────────────
    if phase1_epochs > 0:
        print(f"\nPhase 1: Head-only fine-tuning ({phase1_epochs} epochs)")
        freeze_backbone(model)
        optimizer = optim.AdamW(
            [p for p in model.parameters() if p.requires_grad],
            lr=args.lr * 2, weight_decay=0.01
        )
        scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=phase1_epochs)

        for ep in range(1, phase1_epochs + 1):
            t0 = time.time()
            print(f"\n  [Phase1 Epoch {ep}/{phase1_epochs}]")
            tr_loss, tr_acc = train_epoch(model, train_loader, optimizer, criterion, DEVICE)
            vl_loss, vl_acc, tpr, fpr, f1, cm = eval_epoch(model, val_loader, criterion, DEVICE)
            scheduler.step()
            elapsed = time.time() - t0
            print(f"  train_loss={tr_loss:.4f} train_acc={tr_acc*100:.1f}%  |  "
                  f"val_loss={vl_loss:.4f} val_acc={vl_acc*100:.1f}%  "
                  f"TPR={tpr*100:.1f}% FPR={fpr*100:.1f}% F1={f1:.4f}  [{elapsed:.0f}s]")

            row = dict(phase=1, epoch=ep, tr_loss=round(tr_loss,4), tr_acc=round(tr_acc,4),
                       vl_loss=round(vl_loss,4), vl_acc=round(vl_acc,4),
                       tpr=round(tpr,4), fpr=round(fpr,4), f1=round(f1,4))
            history.append(row)

            if vl_acc > best_val_acc:
                best_val_acc = vl_acc
                best_epoch   = ep
                torch.save({"model": model.state_dict(), "epoch": ep,
                            "val_acc": vl_acc, "metrics": cm}, str(best_ckpt_path))
                print(f"  ** New best: {vl_acc*100:.1f}% — saved checkpoint **")

    # ── Phase 2: Full fine-tuning ─────────────────────────────────────────
    if phase2_epochs > 0:
        print(f"\nPhase 2: Full backbone fine-tuning ({phase2_epochs} epochs)")
        unfreeze_last_blocks(model)
        optimizer = optim.AdamW(model.parameters(), lr=args.lr, weight_decay=0.01)
        scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=phase2_epochs, eta_min=1e-6)

        for ep in range(1, phase2_epochs + 1):
            t0 = time.time()
            print(f"\n  [Phase2 Epoch {ep}/{phase2_epochs}]")
            tr_loss, tr_acc = train_epoch(model, train_loader, optimizer, criterion, DEVICE)
            vl_loss, vl_acc, tpr, fpr, f1, cm = eval_epoch(model, val_loader, criterion, DEVICE)
            scheduler.step()
            elapsed = time.time() - t0
            print(f"  train_loss={tr_loss:.4f} train_acc={tr_acc*100:.1f}%  |  "
                  f"val_loss={vl_loss:.4f} val_acc={vl_acc*100:.1f}%  "
                  f"TPR={tpr*100:.1f}% FPR={fpr*100:.1f}% F1={f1:.4f}  [{elapsed:.0f}s]")

            global_ep = phase1_epochs + ep
            row = dict(phase=2, epoch=global_ep, tr_loss=round(tr_loss,4), tr_acc=round(tr_acc,4),
                       vl_loss=round(vl_loss,4), vl_acc=round(vl_acc,4),
                       tpr=round(tpr,4), fpr=round(fpr,4), f1=round(f1,4))
            history.append(row)

            if vl_acc > best_val_acc:
                best_val_acc = vl_acc
                best_epoch   = global_ep
                torch.save({"model": model.state_dict(), "epoch": global_ep,
                            "val_acc": vl_acc, "metrics": cm}, str(best_ckpt_path))
                print(f"  ** New best: {vl_acc*100:.1f}% — saved checkpoint **")

    # ── Save final checkpoint ─────────────────────────────────────────────
    print("\n" + "=" * 70)
    print(f"  Training complete. Best val_acc={best_val_acc*100:.2f}% at epoch {best_epoch}")
    print("=" * 70)

    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    final_path = RESULTS_DIR / f"rwf2000_finetuned_{ts}.pt"
    deploy_path = ROOT_DIR / "violence_detection" / "models" / "final" / "final_x3d_realtime.pt"

    # Load best weights back
    best = torch.load(str(best_ckpt_path), map_location="cpu", weights_only=False)
    model.load_state_dict(best["model"])

    # Save full checkpoint (compatible with existing pipeline)
    full_ckpt = {
        "model":       best["model"],
        "epoch":       best["epoch"],
        "val_acc":     best["val_acc"],
        "final_metrics": best["metrics"],
        "training_history": history,
        "trained_on":  "RWF-2000 + fine-tuned from CCTV checkpoint",
        "timestamp":   ts,
        "hyper_params": vars(args),
    }
    torch.save(full_ckpt, str(final_path))
    print(f"\n  Saved: {final_path}")

    # Ask before overwriting production model
    print(f"\n  Deploy to production? This will REPLACE:")
    print(f"    {deploy_path}")
    ans = input("  Type 'yes' to deploy, anything else to skip: ").strip().lower()
    if ans == "yes":
        import shutil
        # Backup old model first
        backup = deploy_path.parent / f"backup_{ts}_final_x3d_realtime.pt"
        shutil.copy(str(deploy_path), str(backup))
        print(f"  Backed up old model to: {backup.name}")
        torch.save(full_ckpt, str(deploy_path))
        print(f"  [OK] Deployed! New model is live.")
    else:
        print(f"  Skipped deploy. New model at: {final_path}")

    # Save history JSON
    hist_path = RESULTS_DIR / f"history_{ts}.json"
    hist_path.write_text(json.dumps(history, indent=2))
    print(f"  History: {hist_path}")

if __name__ == "__main__":
    main()