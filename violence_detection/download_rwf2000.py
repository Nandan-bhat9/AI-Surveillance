"""
KAVACH - RWF-2000 Dataset Downloader
Downloads 13 split .7z parts from Zenodo and extracts to Documents/rwf2000
Total size: ~9.4 GB
"""

import urllib.request
import subprocess
import pathlib
import sys
import time

DEST = pathlib.Path(r"C:\Users\Lenovo\Documents\rwf2000")
PARTS_DIR = DEST / "parts"
EXTRACT_DIR = DEST / "RWF-2000"
SEVEN_ZIP = r"C:\Program Files\7-Zip\7z.exe"

PARTS = [
    ("RWF-2000.7z.001", "https://zenodo.org/api/records/15687512/files/RWF-2000.7z.001/content"),
    ("RWF-2000.7z.002", "https://zenodo.org/api/records/15687512/files/RWF-2000.7z.002/content"),
    ("RWF-2000.7z.003", "https://zenodo.org/api/records/15687512/files/RWF-2000.7z.003/content"),
    ("RWF-2000.7z.004", "https://zenodo.org/api/records/15687512/files/RWF-2000.7z.004/content"),
    ("RWF-2000.7z.005", "https://zenodo.org/api/records/15687512/files/RWF-2000.7z.005/content"),
    ("RWF-2000.7z.006", "https://zenodo.org/api/records/15687512/files/RWF-2000.7z.006/content"),
    ("RWF-2000.7z.007", "https://zenodo.org/api/records/15687512/files/RWF-2000.7z.007/content"),
    ("RWF-2000.7z.008", "https://zenodo.org/api/records/15687512/files/RWF-2000.7z.008/content"),
    ("RWF-2000.7z.009", "https://zenodo.org/api/records/15687512/files/RWF-2000.7z.009/content"),
    ("RWF-2000.7z.010", "https://zenodo.org/api/records/15687512/files/RWF-2000.7z.010/content"),
    ("RWF-2000.7z.011", "https://zenodo.org/api/records/15687512/files/RWF-2000.7z.011/content"),
    ("RWF-2000.7z.012", "https://zenodo.org/api/records/15687512/files/RWF-2000.7z.012/content"),
    ("RWF-2000.7z.013", "https://zenodo.org/api/records/15687512/files/RWF-2000.7z.013/content"),
]

EXPECTED_SIZES = {
    "RWF-2000.7z.013": 591849959,
}
DEFAULT_SIZE = 734003200

def fmt_size(b):
    return f"{b/1024/1024:.1f} MB" if b < 1e9 else f"{b/1024/1024/1024:.2f} GB"

def download_part(name, url, dest_path):
    expected = EXPECTED_SIZES.get(name, DEFAULT_SIZE)
    if dest_path.exists() and dest_path.stat().st_size >= expected * 0.99:
        print(f"  [EXISTS] {name} ({fmt_size(dest_path.stat().st_size)})")
        return True

    print(f"  Downloading {name} ({fmt_size(expected)})...")
    t0 = time.time()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=300) as resp:
            total = int(resp.headers.get("Content-Length", expected))
            downloaded = 0
            with open(dest_path, "wb") as f:
                while True:
                    chunk = resp.read(1024 * 1024)  # 1MB chunks
                    if not chunk:
                        break
                    f.write(chunk)
                    downloaded += len(chunk)
                    pct = downloaded / total * 100
                    elapsed = time.time() - t0
                    speed = downloaded / elapsed / 1024 / 1024 if elapsed > 0 else 0
                    print(f"\r    {pct:.1f}%  {fmt_size(downloaded)}/{fmt_size(total)}  {speed:.1f} MB/s", end="", flush=True)
        print(f"\n    [OK] {fmt_size(dest_path.stat().st_size)} in {time.time()-t0:.0f}s")
        return True
    except Exception as e:
        print(f"\n    [FAIL] {e}")
        if dest_path.exists():
            dest_path.unlink()
        return False

def main():
    print("=" * 70)
    print("  KAVACH - RWF-2000 Dataset Downloader")
    print("=" * 70)
    print(f"  Destination: {DEST}")
    print(f"  Parts: {len(PARTS)} files (~9.4 GB total)\n")

    PARTS_DIR.mkdir(parents=True, exist_ok=True)
    EXTRACT_DIR.mkdir(parents=True, exist_ok=True)

    # Download all parts
    failed = []
    for i, (name, url) in enumerate(PARTS, 1):
        print(f"[{i:02d}/{len(PARTS)}] {name}")
        dest = PARTS_DIR / name
        if not download_part(name, url, dest):
            failed.append(name)
        print()

    if failed:
        print(f"[ERROR] {len(failed)} parts failed: {failed}")
        print("Re-run the script to retry failed parts.")
        sys.exit(1)

    # Extract
    print("=" * 70)
    print("  Extracting (this takes ~5-10 min)...")
    print("=" * 70)
    first_part = PARTS_DIR / "RWF-2000.7z.001"
    result = subprocess.run(
        [SEVEN_ZIP, "x", str(first_part), f"-o{EXTRACT_DIR}", "-y"],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"[ERROR] Extraction failed:\n{result.stderr}")
        sys.exit(1)

    print("[OK] Extraction complete!")
    print()

    # Verify structure
    print("Verifying dataset structure...")
    train_fight = EXTRACT_DIR / "train" / "Fight"
    train_norm  = EXTRACT_DIR / "train" / "NonFight"
    val_fight   = EXTRACT_DIR / "val"   / "Fight"
    val_norm    = EXTRACT_DIR / "val"   / "NonFight"

    for p in [train_fight, train_norm, val_fight, val_norm]:
        count = len(list(p.glob("*.avi")) + list(p.glob("*.mp4"))) if p.exists() else 0
        status = "OK" if count > 0 else "MISSING"
        print(f"  [{status}] {p.relative_to(EXTRACT_DIR)}: {count} videos")

    print()
    print(f"Dataset ready at: {EXTRACT_DIR}")
    print("You can now run: python violence_detection/train_violence.py")

if __name__ == "__main__":
    main()