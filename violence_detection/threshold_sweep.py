"""
KAVACH - Threshold Sweep & ROC Analysis
=========================================
Part 1 (instant): Sweeps thresholds 0.05->0.50 against the cached
                  per-video max_violence scores in the eval JSON.
                  Produces TPR at each threshold for 500 violence videos.

Part 2 (GPU, ~30s): Runs inference on 6 non-violence clips across the
                    same threshold range to measure FPR.

Part 3 (plot): Prints an ASCII ROC table and saves a matplotlib PNG.

Output:
  results/threshold_sweep/
    sweep_results.json
    roc_curve.png
    sweep_report.md
"""

import json
import os
import sys
import time
import pathlib
import datetime

import cv2
import numpy as np
import torch
import torch.nn as nn
from collections import OrderedDict

try:
    from pytorchvideo.models.hub import x3d_m
    HAS_MODEL = True
except ImportError:
    HAS_MODEL = False

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    HAS_MPL = True
except ImportError:
    HAS_MPL = False

# ── Config ────────────────────────────────────────────────────────────────────
BASE_DIR      = pathlib.Path(r"C:\AI-Surveillance\violence_detection")
MODEL_PATH    = BASE_DIR / "models" / "final" / "final_x3d_realtime.pt"
EVAL_JSON     = BASE_DIR / "results" / "cctv_dataset_eval_20260812_220812.json"
NON_VIO_DIR   = BASE_DIR / "videos" / "validation"
EXTRA_NORMAL  = BASE_DIR / "videos" / "normal.mp4"
OUT_DIR       = BASE_DIR / "results" / "threshold_sweep"

THRESHOLDS    = [round(t / 100, 2) for t in range(5, 55, 5)]   # 0.05..0.50
DEVICE        = torch.device("cuda" if torch.cuda.is_available() else "cpu")
NUM_FRAMES    = 16
FRAME_SIZE    = 224
WINDOW_SPAN   = 2.0
MEAN = torch.tensor([0.45, 0.45, 0.45]).view(3, 1, 1, 1)
STD  = torch.tensor([0.225, 0.225, 0.225]).view(3, 1, 1, 1)

# ── Model ─────────────────────────────────────────────────────────────────────
def load_model():
    model = x3d_m(pretrained=False)
    model.blocks[5].proj = nn.Sequential(nn.Identity(), nn.Linear(2048, 2))
    checkpoint = torch.load(str(MODEL_PATH), map_location="cpu", weights_only=False)
    clean = OrderedDict()
    for k, v in checkpoint["model"].items():
        if k.startswith("backbone."):
            k = k[len("backbone."):]
        clean[k] = v
    model.load_state_dict(clean, strict=True)
    return model.to(DEVICE).eval()

# ── Video inference ────────────────────────────────────────────────────────────
def preprocess(frames):
    tensors = []
    for f in frames:
        t = torch.from_numpy(cv2.resize(f, (FRAME_SIZE, FRAME_SIZE))).float().permute(2, 0, 1) / 255.0
        tensors.append(t)
    video = torch.stack(tensors, dim=1)
    return ((video - MEAN) / STD).unsqueeze(0)

@torch.inference_mode()
def predict(model, frames):
    return model(preprocess(frames).to(DEVICE))[0][1].item()

def run_video(model, path):
    cap = cv2.VideoCapture(str(path))
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    if total < NUM_FRAMES:
        cap.release()
        return None
    duration = total / fps
    span_f = max(NUM_FRAMES, int(WINDOW_SPAN * fps))
    stride_s = 1.0 if duration <= 30 else 3.0 if duration <= 120 else 5.0
    stride_f = max(1, int(stride_s * fps))
    starts = list(range(0, max(1, total - span_f + 1), stride_f))
    scores = []
    for s in starts:
        end = min(s + span_f, total)
        actual = end - s
        if actual < NUM_FRAMES:
            indices = list(range(s, end))
            while len(indices) < NUM_FRAMES:
                indices.append(indices[-1])
        else:
            indices = [s + int(i) for i in np.linspace(0, actual - 1, NUM_FRAMES)]
        frames = []
        for idx in indices:
            cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
            ok, frame = cap.read()
            if ok:
                frames.append(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            elif frames:
                frames.append(frames[-1])
            else:
                frames.append(np.zeros((224, 224, 3), dtype=np.uint8))
        scores.append(predict(model, frames))
    cap.release()
    return max(scores) if scores else None

# ── ASCII bar ─────────────────────────────────────────────────────────────────
def bar(v, width=30):
    filled = round(v * width)
    return "[" + "#" * filled + "-" * (width - filled) + f"] {v*100:.1f}%"

# ── Main ──────────────────────────────────────────────────────────────────────
def main():
    print("=" * 70)
    print("  KAVACH - Threshold Sweep & ROC Analysis")
    print("=" * 70)
    print(f"  Device    : {DEVICE}" + (f" ({torch.cuda.get_device_name(0)})" if DEVICE.type == 'cuda' else ""))
    print(f"  Thresholds: {THRESHOLDS}")
    print()

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # ── Part 1: TPR from cached eval JSON scores ──────────────────────────────
    print("Part 1: Computing TPR from cached eval scores (instant)...")
    data = json.loads(EVAL_JSON.read_text())
    vio_scores = [v["max_violence"] for v in data["per_video"]]
    n_vio = len(vio_scores)
    print(f"  Loaded {n_vio} violence video scores")
    print()

    tpr_by_thresh = {}
    for t in THRESHOLDS:
        tp = sum(1 for s in vio_scores if s >= t)
        tpr_by_thresh[t] = tp / n_vio

    # ── Part 2: FPR — run inference on non-violence clips ────────────────────
    non_vio_paths = list(NON_VIO_DIR.glob("*.mp4")) + list(NON_VIO_DIR.glob("*.mpeg"))
    if EXTRA_NORMAL.exists():
        non_vio_paths.append(EXTRA_NORMAL)
    n_nv = len(non_vio_paths)

    print(f"Part 2: FPR inference on {n_nv} non-violence clips...")
    if not HAS_MODEL:
        print("  [SKIP] pytorchvideo not available")
        nv_scores = []
        fpr_by_thresh = {t: 0.0 for t in THRESHOLDS}
    else:
        print("  Loading model...")
        model = load_model()
        print("  [OK] Model loaded\n")
        nv_scores = []
        for i, p in enumerate(sorted(non_vio_paths), 1):
            t0 = time.perf_counter()
            score = run_video(model, p)
            elapsed = time.perf_counter() - t0
            if score is not None:
                nv_scores.append(score)
                print(f"  [{i}/{n_nv}] {p.name:<35} max={score:.4f}  {elapsed:.1f}s")
            else:
                print(f"  [{i}/{n_nv}] {p.name:<35} SKIPPED (too short)")
        print()

        fpr_by_thresh = {}
        for t in THRESHOLDS:
            fp = sum(1 for s in nv_scores if s >= t)
            fpr_by_thresh[t] = fp / len(nv_scores) if nv_scores else 0.0

    # ── Part 3: Results table ─────────────────────────────────────────────────
    print("=" * 70)
    print("  RESULTS: TPR vs FPR by Threshold")
    print("=" * 70)
    print(f"  {'Thresh':>8}  {'TPR':>7}  {'FPR':>7}  {'TP':>5}  {'FP':>4}  F1-proxy")
    print(f"  {'-'*8}  {'-'*7}  {'-'*7}  {'-'*5}  {'-'*4}  {'-'*8}")

    results = []
    current_marker = "  "
    for t in THRESHOLDS:
        tpr = tpr_by_thresh[t]
        fpr = fpr_by_thresh[t]
        tp  = round(tpr * n_vio)
        fp  = round(fpr * len(nv_scores)) if nv_scores else 0
        # Simple F1 proxy (assuming equal weight of TPR vs FPR avoidance)
        f1 = (2 * tpr * (1 - fpr)) / (tpr + 1 - fpr + 1e-9) if (tpr + 1 - fpr) > 0 else 0
        marker = " <-- CURRENT" if t == 0.40 else ""
        results.append({"threshold": t, "tpr": round(tpr, 4), "fpr": round(fpr, 4),
                         "tp": tp, "fp": fp, "f1_proxy": round(f1, 4)})
        print(f"  {t:>8.2f}  {tpr*100:>6.1f}%  {fpr*100:>6.1f}%  {tp:>5}  {fp:>4}  {f1:.4f}{marker}")

    print()

    # Best threshold by F1 proxy
    best = max(results, key=lambda x: x["f1_proxy"])
    print(f"  Best threshold by F1-proxy: {best['threshold']} "
          f"(TPR={best['tpr']*100:.1f}%, FPR={best['fpr']*100:.1f}%)")
    print()

    # -- ASCII ROC curve --
    print("  ROC curve (FPR -> TPR, each row = one threshold):")
    print("  FPR axis ->")
    for r in results:
        fpr_pos = int(r["fpr"] * 40)
        tpr_str = f"{r['tpr']*100:.0f}%"
        marker = "<0.40" if r["threshold"] == 0.40 else f" {r['threshold']:.2f}"
        print(f"  {marker} |{'.'*fpr_pos}*  TPR={tpr_str}")
    print()

    # ── Save JSON ─────────────────────────────────────────────────────────────
    out_json = {
        "timestamp": datetime.datetime.now().isoformat(),
        "n_violence_videos": n_vio,
        "n_nonviolence_videos": len(nv_scores),
        "violence_scores_summary": {
            "min": round(min(vio_scores), 4),
            "max": round(max(vio_scores), 4),
            "mean": round(sum(vio_scores)/len(vio_scores), 4),
        },
        "nonviolence_scores": [round(s, 4) for s in nv_scores],
        "results": results,
        "best_threshold": best["threshold"],
    }
    out_path = OUT_DIR / "sweep_results.json"
    out_path.write_text(json.dumps(out_json, indent=2))
    print(f"  Saved: {out_path}")

    # ── Matplotlib plot ───────────────────────────────────────────────────────
    if HAS_MPL:
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        fig.patch.set_facecolor("#0f1117")

        thresholds = [r["threshold"] for r in results]
        tprs = [r["tpr"] * 100 for r in results]
        fprs = [r["fpr"] * 100 for r in results]
        f1s  = [r["f1_proxy"] for r in results]

        # --- Left: TPR & FPR vs Threshold ---
        ax = axes[0]
        ax.set_facecolor("#1a1d27")
        ax.plot(thresholds, tprs, "o-", color="#3b82f6", linewidth=2.5, label="TPR (Violence recall)")
        ax.plot(thresholds, fprs, "s--", color="#ef4444", linewidth=2, label="FPR (False alarm rate)")
        ax.plot(thresholds, [f*100 for f in f1s], "^:", color="#22c55e", linewidth=1.5, label="F1-proxy ×100")
        ax.axvline(x=0.40, color="#f59e0b", linewidth=1.5, linestyle="--", label="Current threshold (0.40)")
        ax.axvline(x=best["threshold"], color="#a78bfa", linewidth=1.5, linestyle="-.", label=f"Best threshold ({best['threshold']:.2f})")
        ax.set_xlabel("Threshold", color="white")
        ax.set_ylabel("Rate (%)", color="white")
        ax.set_title("TPR & FPR vs Threshold", color="white", fontweight="bold")
        ax.legend(fontsize=8, facecolor="#1a1d27", labelcolor="white")
        ax.tick_params(colors="white")
        ax.spines[:].set_color("#374151")
        ax.set_xlim(0, 0.55); ax.set_ylim(-2, 102)
        ax.grid(True, color="#374151", alpha=0.5)

        # Annotate current & best
        curr_tpr = tpr_by_thresh[0.40] * 100
        ax.annotate(f"0.40: TPR={curr_tpr:.1f}%", xy=(0.40, curr_tpr),
                    xytext=(0.40+0.03, curr_tpr-8),
                    arrowprops=dict(arrowstyle="->", color="#f59e0b"),
                    color="#f59e0b", fontsize=8)

        # --- Right: ROC curve ---
        ax2 = axes[1]
        ax2.set_facecolor("#1a1d27")
        # Plot ROC (FPR vs TPR)
        fpr_vals = [r["fpr"] * 100 for r in results]
        tpr_vals = [r["tpr"] * 100 for r in results]
        ax2.plot(fpr_vals, tpr_vals, "o-", color="#a78bfa", linewidth=2.5, label="ROC curve", zorder=3)
        ax2.plot([0, 100], [0, 100], "--", color="#6b7280", linewidth=1, label="Random classifier")
        # Annotate each threshold
        for r in results:
            ax2.annotate(f"{r['threshold']:.2f}",
                         xy=(r["fpr"]*100, r["tpr"]*100),
                         xytext=(r["fpr"]*100 + 0.3, r["tpr"]*100 - 2.5),
                         color="#d1d5db", fontsize=7)
        # Highlight current & best
        curr_r = next(r for r in results if r["threshold"] == 0.40)
        ax2.scatter([curr_r["fpr"]*100], [curr_r["tpr"]*100], s=120, color="#f59e0b", zorder=5, label="Current (0.40)")
        best_r = next(r for r in results if r["threshold"] == best["threshold"])
        ax2.scatter([best_r["fpr"]*100], [best_r["tpr"]*100], s=120, color="#22c55e", zorder=5, label=f"Best ({best['threshold']:.2f})")

        ax2.set_xlabel("False Positive Rate (%)", color="white")
        ax2.set_ylabel("True Positive Rate (%)", color="white")
        ax2.set_title("ROC Curve", color="white", fontweight="bold")
        ax2.legend(fontsize=8, facecolor="#1a1d27", labelcolor="white")
        ax2.tick_params(colors="white")
        ax2.spines[:].set_color("#374151")
        ax2.grid(True, color="#374151", alpha=0.5)
        ax2.set_xlim(-1, max(fpr_vals)+3 if fpr_vals else 10)
        ax2.set_ylim(80, 102)

        plt.suptitle("KAVACH X3D-M — Threshold Sweep", color="white",
                     fontsize=14, fontweight="bold", y=1.01)
        plt.tight_layout()
        plot_path = OUT_DIR / "roc_curve.png"
        plt.savefig(str(plot_path), dpi=150, bbox_inches="tight",
                    facecolor="#0f1117")
        plt.close()
        print(f"  Saved: {plot_path}")

    # ── Markdown report ───────────────────────────────────────────────────────
    md = [
        "# KAVACH — Threshold Sweep Report", "",
        f"**Generated:** {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}  ",
        f"**Violence videos evaluated:** {n_vio}  ",
        f"**Non-violence clips for FPR:** {len(nv_scores)}  ",
        f"**Current threshold:** 0.40  ",
        f"**Best threshold (F1-proxy):** {best['threshold']}  ",
        "",
        "---", "", "## Results Table", "",
        "| Threshold | TPR | FPR | TP | FP | F1-proxy |",
        "|---|---|---|---|---|---|",
    ]
    for r in results:
        marker = " ← current" if r["threshold"] == 0.40 else ""
        best_m = " ← best" if r["threshold"] == best["threshold"] else ""
        md.append(f"| **{r['threshold']:.2f}** | {r['tpr']*100:.1f}% | {r['fpr']*100:.1f}% | "
                  f"{r['tp']} | {r['fp']} | {r['f1_proxy']:.4f}{marker}{best_m} |")

    md += [
        "", "---", "", "## Non-violence clip scores (FPR baseline)", "",
        "| Clip | max_violence_score |", "|---|---|",
    ]
    for p, s in zip(sorted(non_vio_paths), nv_scores):
        md.append(f"| `{p.name}` | {s:.4f} |")

    md += [
        "", "---", "", "## Recommendation", "",
        f"Lower threshold from **0.40 → {best['threshold']:.2f}** to recover close-call FNs.",
        f"This improves TPR by ~{(tpr_by_thresh[best['threshold']] - tpr_by_thresh[0.40])*100:.1f}pp",
        f"with FPR impact of {fpr_by_thresh.get(best['threshold'], 0)*100:.1f}% on the non-violence test clips.",
    ]

    (OUT_DIR / "sweep_report.md").write_text("\n".join(md), encoding="utf-8")
    print(f"  Saved: {OUT_DIR / 'sweep_report.md'}")
    print()
    print("  DONE.")
    print()

if __name__ == "__main__":
    main()
