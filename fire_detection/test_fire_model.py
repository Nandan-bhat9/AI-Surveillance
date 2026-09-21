"""
KAVACH — Fire & Smoke Model Visual Test Script
==============================================
Quick visual verification tool for models/fire.pt.

Usage:
  # 1. Test on a random sample of validation images:
  python fire_detection/test_fire_model.py --sample 10

  # 2. Test on a specific image:
  python fire_detection/test_fire_model.py --source path/to/image.jpg

  # 3. Test on a video file:
  python fire_detection/test_fire_model.py --source path/to/video.mp4

  # 4. Test live with webcam:
  python fire_detection/test_fire_model.py --source 0
"""

import os
import sys
import random
import pathlib
import argparse
import cv2

# Add root directory to python path
ROOT = pathlib.Path(__file__).parent.parent.resolve()
sys.path.insert(0, str(ROOT))

from detection.fire_detector import FireDetector

OUTPUT_DIR = ROOT / "fire_detection" / "results" / "test_output"
VAL_IMAGES_DIR = ROOT / "fire_detection" / "results" / "merged_dataset" / "val" / "images"

COLOR_MAP = {
    "fire": (0, 0, 255),    # Red (BGR)
    "smoke": (128, 128, 128) # Grey (BGR)
}


def draw_detections(frame, detections):
    """Draw bounding boxes and confidence labels on the frame."""
    annotated = frame.copy()
    for det in detections:
        color = COLOR_MAP.get(det.class_name.lower(), (0, 255, 0))
        # Bounding box
        cv2.rectangle(annotated, (det.x1, det.y1), (det.x2, det.y2), color, 2)
        
        # Label text
        label = f"{det.class_name.upper()} {det.confidence:.1%}"
        (w, h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 1)
        cv2.rectangle(annotated, (det.x1, det.y1 - 20), (det.x1 + w, det.y1), color, -1)
        cv2.putText(annotated, label, (det.x1, det.y1 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1, cv2.LINE_AA)
    return annotated


def test_image(detector, image_path, save_output=True):
    """Test detector on a single image."""
    img = cv2.imread(str(image_path))
    if img is None:
        print(f"  [ERROR] Failed to load image: {image_path}")
        return

    detections = detector.detect(img)
    print(f"\n  Image: {pathlib.Path(image_path).name}")
    print(f"  Detections: {len(detections)}")
    for d in detections:
        print(f"    - {d.class_name} | conf: {d.confidence:.1%} | bbox: ({d.x1}, {d.y1}, {d.x2}, {d.y2})")

    if save_output:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        annotated = draw_detections(img, detections)
        out_path = OUTPUT_DIR / f"test_{pathlib.Path(image_path).name}"
        cv2.imwrite(str(out_path), annotated)
        print(f"  Saved result to: {out_path}")


def test_sample(detector, count=10):
    """Test on a random sample of images from merged validation set."""
    if not VAL_IMAGES_DIR.exists():
        print(f"  [ERROR] Validation directory not found: {VAL_IMAGES_DIR}")
        return

    all_images = list(VAL_IMAGES_DIR.glob("*.jpg")) + list(VAL_IMAGES_DIR.glob("*.png"))
    if not all_images:
        print(f"  [ERROR] No images found in {VAL_IMAGES_DIR}")
        return

    sample = random.sample(all_images, min(count, len(all_images)))
    print(f"\nTesting model on {len(sample)} random validation images...")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for img_path in sample:
        test_image(detector, img_path, save_output=True)

    print(f"\n✓ Completed. All annotated images saved in: {OUTPUT_DIR}")


def test_stream(detector, source):
    """Test on video file or webcam stream."""
    is_cam = source.isdigit()
    cap = cv2.VideoCapture(int(source) if is_cam else source)

    if not cap.isOpened():
        print(f"  [ERROR] Could not open video source: {source}")
        return

    print(f"\nStarting detection stream (Source: {source}). Press 'q' to exit...")
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        detections = detector.detect(frame)
        annotated = draw_detections(frame, detections)
        cv2.imshow("KAVACH — Fire & Smoke Test", annotated)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


def main():
    parser = argparse.ArgumentParser(description="KAVACH Fire & Smoke Model Tester")
    parser.add_argument("--source", type=str, default="",
                        help="Path to image/video or webcam index (e.g. 0)")
    parser.add_argument("--sample", type=int, default=0,
                        help="Test on N random images from validation dataset")
    args = parser.parse_args()

    print("=" * 60)
    print("  KAVACH — Fire & Smoke Model Tester")
    print("=" * 60)

    detector = FireDetector()
    print(f"  Loaded model: models/fire.pt")
    print(f"  Classes: {detector.class_names}")

    if args.sample > 0:
        test_sample(detector, count=args.sample)
    elif args.source:
        src = args.source
        if os.path.isfile(src) and src.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            test_image(detector, src, save_output=True)
        else:
            test_stream(detector, src)
    else:
        # Default behavior: run 5 random validation images
        test_sample(detector, count=5)


if __name__ == "__main__":
    main()
