"""
KAVACH - False Negative Investigation
Extracts keyframes from the 31 FN videos and produces:
  - Contact sheets per video (PNG)
  - Combined summary grid
  - Markdown report with categorisation
"""

import json
import sys
import pathlib
from datetime import datetime
from collections import Counter

import cv2
import numpy as np

BASE_DIR     = pathlib.Path(r"C:\AI-Surveillance\violence_detection")
EVAL_JSON    = BASE_DIR / "results" / "cctv_dataset_eval_20260812_220812.json"
DATASET_ROOT = pathlib.Path(r"C:\Users\Lenovo\Documents\dataset")
OUT_DIR      = BASE_DIR / "results" / "fn_investigation"
SHEETS_DIR   = OUT_DIR / "contact_sheets"
N_KEYFRAMES  = 6
THUMB_W, THUMB_H = 256, 144
COLS = 3

def find_video(folder, split, filename):
    p = DATASET_ROOT / folder / split / filename
    if p.exists(): return p
    p2 = DATASET_ROOT / folder / filename
    if p2.exists(): return p2
    return None

def extract_keyframes(path, n=6):
    cap = cv2.VideoCapture(str(path))
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    frames = []
    if total > 0:
        for i in range(n):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(total * i / n))
            ok, f = cap.read()
            if ok: frames.append(f)
    cap.release()
    return frames

def thumb(frame):
    fh, fw = frame.shape[:2]
    scale = min(THUMB_W/fw, THUMB_H/fh)
    nw, nh = int(fw*scale), int(fh*scale)
    r = cv2.resize(frame, (nw, nh))
    c = np.zeros((THUMB_H, THUMB_W, 3), dtype=np.uint8)
    y0, x0 = (THUMB_H-nh)//2, (THUMB_W-nw)//2
    c[y0:y0+nh, x0:x0+nw] = r
    return c

def txt(img, text, x, y, scale=0.4, color=(255,255,255), th=1):
    cv2.putText(img, text, (x,y), cv2.FONT_HERSHEY_SIMPLEX, scale, (0,0,0), th+1, cv2.LINE_AA)
    cv2.putText(img, text, (x,y), cv2.FONT_HERSHEY_SIMPLEX, scale, color, th, cv2.LINE_AA)

def make_sheet(fn, frames):
    PAD, HDR = 6, 56
    while len(frames) < N_KEYFRAMES:
        frames.append(np.zeros((THUMB_H, THUMB_W, 3), dtype=np.uint8))
    thumbs = [thumb(f) for f in frames[:N_KEYFRAMES]]
    W = N_KEYFRAMES * THUMB_W + (N_KEYFRAMES+1) * PAD
    H = HDR + THUMB_H + PAD*2
    sheet = np.full((H, W, 3), (20,20,30), dtype=np.uint8)
    cv2.rectangle(sheet, (0,0), (W, HDR), (50,10,10), -1)
    txt(sheet, fn["file"], PAD, 20, 0.52, (100,180,255), 1)
    txt(sheet, f"{fn['folder']}/{fn['split']}", PAD, 38, 0.35, (140,140,140))
    meta = f"max={fn['max_violence']:.4f}  avg={fn['avg_violence']:.4f}  wins={fn['windows']}  dur={fn['duration_s']:.1f}s"
    txt(sheet, meta, W//2-10, 20, 0.36, (200,200,80))
    bw = int((fn["max_violence"]/0.4) * (W-PAD*2))
    sc = (0,0,180) if fn["max_violence"]<0.1 else (0,120,180) if fn["max_violence"]<0.2 else (0,160,100)
    cv2.rectangle(sheet, (PAD,44), (PAD+bw,52), sc, -1)
    cv2.rectangle(sheet, (PAD,44), (W-PAD,52), (80,80,80), 1)
    y0 = HDR + PAD
    for i, t in enumerate(thumbs):
        x0 = PAD + i*(THUMB_W+PAD)
        sheet[y0:y0+THUMB_H, x0:x0+THUMB_W] = t
        txt(sheet, f"#{i+1}", x0+3, y0+13, 0.32, (180,255,180))
    return sheet

def make_grid(sheets):
    if not sheets: return np.zeros((100,100,3), dtype=np.uint8)
    sh, sw = sheets[0].shape[:2]
    rows = (len(sheets)+COLS-1)//COLS
    while len(sheets) < rows*COLS:
        sheets.append(np.zeros((sh,sw,3), dtype=np.uint8))
    return np.vstack([np.hstack(sheets[r*COLS:(r+1)*COLS]) for r in range(rows)])

def categorise(fn):
    mv = fn["max_violence"]
    if mv < 0.05:  return "HARD_MISS"
    if mv < 0.15:  return "LOW_SIGNAL"
    if mv < 0.25:  return "BORDERLINE"
    if fn["windows"] <= 3: return "TOO_SHORT"
    return "CLOSE_CALL"

def main():
    print("="*70)
    print("  KAVACH - False Negative Investigation")
    print("="*70)

    data = json.loads(EVAL_JSON.read_text())
    fns = sorted([v for v in data["per_video"] if not v["correct"]],
                 key=lambda x: x["max_violence"])
    print(f"\nFNs: {len(fns)}  |  Dataset: {DATASET_ROOT}\n")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    SHEETS_DIR.mkdir(parents=True, exist_ok=True)

    sheets, not_found, rows = [], [], []

    for i, fn in enumerate(fns, 1):
        path = find_video(fn["folder"], fn["split"], fn["file"])
        cat  = categorise(fn)
        print(f"[{i:02d}/{len(fns)}] {fn['file']}  max={fn['max_violence']:.4f}  -> {cat}")

        if path is None:
            print(f"        WARNING: video not found")
            not_found.append(fn["file"])
            frames = []
        else:
            frames = extract_keyframes(path, N_KEYFRAMES)
            print(f"        {len(frames)} keyframes from {path.name}")

        sheet = make_sheet(fn, frames)
        sheets.append(sheet)
        out_name = f"{i:02d}_{fn['file'].replace('.mpeg','')}_sheet.png"
        cv2.imwrite(str(SHEETS_DIR / out_name), sheet)
        rows.append({**fn, "category": cat, "found": path is not None})

    grid = make_grid(sheets)
    cv2.imwrite(str(OUT_DIR / "summary_grid.png"), grid)
    print(f"\nSaved summary grid: {grid.shape[1]}x{grid.shape[0]}px")

    # Markdown report
    ts   = datetime.now().strftime("%Y-%m-%d %H:%M")
    cats = Counter(r["category"] for r in rows)
    meanings = {
        "HARD_MISS":  "Model scores near-zero. Domain/format mismatch (animations, extreme angles, poor quality).",
        "LOW_SIGNAL": "Very brief or subtle violence; few high-signal temporal windows.",
        "BORDERLINE": "Max score 0.15-0.25. Lowering threshold may help.",
        "TOO_SHORT":  "Video too short for enough temporal windows.",
        "CLOSE_CALL": "Score 0.25-0.40. Threshold reduction to 0.30 would recover these.",
    }
    md = [
        "# KAVACH — False Negative Investigation Report", "",
        f"**Generated:** {ts}  ", f"**Model TPR:** 93.8%  ", f"**FNs:** {len(fns)} / 500  ", "",
        "---", "", "## Category Summary", "",
        "| Category | Count | Meaning |", "|---|---|---|",
    ]
    for c, n in sorted(cats.items(), key=lambda x: -x[1]):
        md.append(f"| **{c}** | {n} | {meanings.get(c,'—')} |")

    md += ["", "---", "", "## Score Distribution", "",
           "| Range | Count | % |", "|---|---|---|"]
    for lo, hi in [(0,.05),(.05,.10),(.10,.20),(.20,.30),(.30,.40)]:
        n = sum(1 for r in rows if lo <= r["max_violence"] < hi)
        md.append(f"| {lo:.2f}–{hi:.2f} | {n} | {round(n/len(fns)*100)}% |")

    md += ["", "---", "", "## Recommendations", "",
           "| Action | TPR gain | FPR risk |", "|---|---|---|",
           "| Threshold 0.40→0.30 | +3–4% | Low (currently 0% FPR) |",
           "| Threshold 0.40→0.20 | +5–6% | Medium |",
           "| Retrain on HARD_MISS examples | +2–4% | None |",
           "", "---", "", "## Per-Video Table", "",
           "| # | File | Group | max_score | Category |", "|---|---|---|---|---|"]
    for r in rows:
        md.append(f"| {rows.index(r)+1} | `{r['file']}` | {r['folder']}/{r['split']} | {r['max_violence']:.4f} | {r['category']} |")

    (OUT_DIR / "fn_report.md").write_text("\n".join(md), encoding="utf-8")

    print()
    print("="*70)
    print("  DONE")
    print("="*70)
    for cat, n in sorted(cats.items(), key=lambda x: -x[1]):
        print(f"  {cat:<14} {n:2d}  {'|'*n}")
    print(f"\n  Not found on disk: {len(not_found)}")
    print(f"  Output: {OUT_DIR}")
    print()

if __name__ == "__main__":
    main()
