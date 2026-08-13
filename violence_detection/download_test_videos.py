"""
Download additional test videos for expanded validation.

Targets edge cases that are important for KAVACH:
  - More normal scenes (parks, offices, parking lots)
  - Fast-movement non-violent (sports, dancing, kids playing)
  - Surveillance-style scenes

Uses Pexels free videos (CC0 license).
"""

import os
import urllib.request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VIDEO_DIR = os.path.join(BASE_DIR, "videos", "validation")


# Curated list of Pexels videos
# These URLs point to actual downloadable MP4 files
VIDEOS = {
    # Normal activity - various settings
    "normal_office.mp4":
        "https://videos.pexels.com/video-files/7534195/7534195-hd_1920_1080_25fps.mp4",

    "normal_park.mp4":
        "https://videos.pexels.com/video-files/4812204/4812204-hd_1920_1080_25fps.mp4",

    "normal_traffic.mp4":
        "https://videos.pexels.com/video-files/2053100/2053100-hd_1920_1080_30fps.mp4",

    "normal_mall.mp4":
        "https://videos.pexels.com/video-files/4427543/4427543-hd_1920_1080_25fps.mp4",

    # Edge cases - fast movement but NOT violence
    "edge_sport_boxing_training.mp4":
        "https://videos.pexels.com/video-files/4761437/4761437-uhd_2732_1440_25fps.mp4",

    "edge_kids_playing.mp4":
        "https://videos.pexels.com/video-files/8088445/8088445-hd_1920_1080_25fps.mp4",

    "edge_concert_crowd.mp4":
        "https://videos.pexels.com/video-files/3249935/3249935-uhd_2560_1440_25fps.mp4",

    "edge_martial_arts.mp4":
        "https://videos.pexels.com/video-files/6004605/6004605-uhd_2560_1440_25fps.mp4",
}


def download_video(name, url):
    path = os.path.join(VIDEO_DIR, name)

    if os.path.exists(path):
        size = os.path.getsize(path)
        if size > 10000:
            print(f"  [EXISTS] {name} ({size / 1024 / 1024:.1f} MB)")
            return True

    print(f"  Downloading {name}...")

    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urllib.request.urlopen(req, timeout=90) as resp:
            data = resp.read()

        with open(path, "wb") as f:
            f.write(data)

        size = len(data) / 1024 / 1024
        print(f"    [OK] {size:.1f} MB")
        return True

    except Exception as e:
        print(f"    [FAIL] {e}")
        return False


def main():
    os.makedirs(VIDEO_DIR, exist_ok=True)

    print("=" * 60)
    print("Downloading additional validation videos")
    print("=" * 60)
    print(f"Target: {VIDEO_DIR}\n")

    success = 0
    failed = 0

    for name, url in VIDEOS.items():
        if download_video(name, url):
            success += 1
        else:
            failed += 1

    print(f"\nDownloaded: {success}, Failed: {failed}")

    # List all validation videos
    if os.path.isdir(VIDEO_DIR):
        files = sorted(os.listdir(VIDEO_DIR))
        total_size = 0
        print(f"\nAll validation videos ({len(files)}):")
        for f in files:
            fp = os.path.join(VIDEO_DIR, f)
            size = os.path.getsize(fp)
            total_size += size
            print(f"  {f}: {size / 1024 / 1024:.1f} MB")
        print(f"\nTotal: {total_size / 1024 / 1024:.1f} MB")


if __name__ == "__main__":
    main()
