"""
Violence Detector - KAVACH Stage 2 Integration

Wraps the validated X3D-M violence classifier (Stage 1) for use inside the main
KAVACH detection pipeline.

Key design:
  - One model is loaded once and shared across all camera instances via a
    module-level singleton so only one copy of the weights sits in VRAM.
  - Each camera gets its own ViolenceDetector instance which owns an independent
    rolling frame buffer.  Buffers are never shared, so cameras do not pollute
    each other's temporal context.
  - Inference runs in a background thread (one per camera).  The capture thread
    calls update(frame) synchronously for free; the result is polled on each
    call and returned as a synthetic Detection object when violence is confirmed.
  - A global GPU lock ensures only one X3D-M inference runs at a time, keeping
    VRAM pressure predictable regardless of camera count.
  - A per-instance alert cooldown (default 30 s) prevents the event manager
    from being flooded with repeated violence events for the same fight.
  - Motion-guided triggering: a cheap per-frame pixel-difference measurement
    detects motion spikes (fights often cause sudden large motion) and fires
    an out-of-stride inference immediately, improving recall on long videos
    where violence is a brief localised burst.
"""

import os
import sys
import time
import threading
from collections import deque, OrderedDict
from typing import Optional

import cv2
import numpy as np
import torch
import torch.nn as nn

# ---------------------------------------------------------------------------
# Ensure project root is importable when this module is used from sub-packages
# ---------------------------------------------------------------------------
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from utils.logger import logger
from detection.detection import Detection


# ---------------------------------------------------------------------------
# Paths & hyperparameters
# ---------------------------------------------------------------------------

# Active model: RWF-2000 fine-tuned (2026-08-28) — val_acc=90.5%, TPR=87% on RWF-2000
# On hold:      backup_cctv_20260828_final_x3d_realtime.pt — TPR=94.8% on CCTV-only
_CHECKPOINT_PATH = os.path.join(
    ROOT_DIR,
    "violence_detection", "models", "final", "final_x3d_realtime.pt",
)

_NUM_FRAMES      = 16           # frames per inference window
_FRAME_SIZE      = 224          # spatial resolution (H x W)
_THRESHOLD       = 0.70         # violence score threshold — RWF-2000 model scores ~73% on real fights
_WINDOW_SPAN_S   = 2.0          # rolling buffer duration in seconds
_STRIDE_S        = 1.0          # how often (in real-time seconds) to run inference
_COOLDOWN_S      = 30.0         # minimum seconds between consecutive violence events

# Motion-guided triggering parameters:
#   _MOTION_EMA_ALPHA     : EMA smoothing for baseline (smaller = slower adaptation)
#   _MOTION_SPIKE_FACTOR  : how many x above baseline triggers an immediate inference
#   _MOTION_MIN_FRAMES    : minimum frames in buffer before motion triggering is active
#   _MOTION_COOLDOWN_F    : minimum frames between consecutive motion-triggered inferences
_MOTION_EMA_ALPHA    = 0.05    # slow baseline -- adapts over ~20 frames
_MOTION_SPIKE_FACTOR = 3.0     # spike must be 3x the baseline to trigger
_MOTION_MIN_FRAMES   = 32      # need at least 2 buffer-lengths before trusting EMA
_MOTION_COOLDOWN_F   = 15      # ~0.5 s at 30 fps between motion-triggered inferences

# Kinetics-400 normalisation
_MEAN = torch.tensor([0.45, 0.45, 0.45]).view(3, 1, 1, 1)
_STD  = torch.tensor([0.225, 0.225, 0.225]).view(3, 1, 1, 1)

# One GPU lock shared across ALL ViolenceDetector instances.
_GPU_LOCK = threading.Lock()


# ---------------------------------------------------------------------------
# Model singleton
# ---------------------------------------------------------------------------

class _ModelSingleton:
    """
    Loads the X3D-M checkpoint once and caches it.
    Thread-safe: multiple ViolenceDetector instances calling get() concurrently
    will block until the first load completes, then all reuse the same model.
    """

    _lock  = threading.Lock()
    _model = None
    _device = None
    _available = None   # None = not yet checked; True/False = result cached

    @classmethod
    def get(cls):
        """Return (model, device) or raise RuntimeError if unavailable."""
        with cls._lock:
            if cls._available is False:
                raise RuntimeError("X3D-M checkpoint unavailable (already failed to load).")

            if cls._model is not None:
                return cls._model, cls._device

            # First call -- try to load
            if not os.path.isfile(_CHECKPOINT_PATH):
                cls._available = False
                raise FileNotFoundError(
                    f"Violence model checkpoint not found:\n  {_CHECKPOINT_PATH}\n"
                    "Place final_x3d_realtime.pt at that path to enable violence detection."
                )

            try:
                from pytorchvideo.models.hub import x3d_m  # type: ignore
            except ImportError:
                cls._available = False
                raise ImportError(
                    "pytorchvideo is not installed. "
                    "Run: pip install pytorchvideo  to enable violence detection."
                )

            device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
            logger.info("[ViolenceDetector] Loading X3D-M checkpoint...")

            model = x3d_m(pretrained=False)
            model.blocks[5].proj = nn.Sequential(nn.Identity(), nn.Linear(2048, 2))

            ckpt = torch.load(_CHECKPOINT_PATH, map_location="cpu", weights_only=False)
            state_dict = ckpt["model"]
            clean = OrderedDict(
                (k[len("backbone."):] if k.startswith("backbone.") else k, v)
                for k, v in state_dict.items()
            )
            model.load_state_dict(clean, strict=True)
            model = model.to(device)
            model.eval()

            cls._model    = model
            cls._device   = device
            cls._available = True
            logger.info(
                f"[ViolenceDetector] X3D-M loaded -- device={device} "
                f"({'CUDA: ' + torch.cuda.get_device_name(0) if device.type == 'cuda' else 'CPU'})"
            )
            return model, device


# ---------------------------------------------------------------------------
# Preprocessing helper
# ---------------------------------------------------------------------------

def _preprocess_clip(frames, device) -> torch.Tensor:
    """
    Convert a list of _NUM_FRAMES RGB numpy arrays (HxWx3, uint8) into a
    normalised tensor [1, 3, T, 224, 224] on device.
    """
    processed = []
    for frame in frames:
        resized = cv2.resize(frame, (_FRAME_SIZE, _FRAME_SIZE), interpolation=cv2.INTER_LINEAR)
        t = torch.from_numpy(resized).float() / 255.0   # HxWx3
        t = t.permute(2, 0, 1)                          # 3xHxW
        processed.append(t)

    video = torch.stack(processed, dim=1)   # 3xTxHxW
    video = (video - _MEAN) / _STD
    return video.unsqueeze(0).to(device, non_blocking=True)  # 1x3xTxHxW


# ---------------------------------------------------------------------------
# Motion energy helper
# ---------------------------------------------------------------------------

def _motion_energy(frame_gray: np.ndarray, prev_gray: np.ndarray) -> float:
    """
    Compute normalised mean absolute pixel difference between two grayscale
    frames.  Returns a value in [0, 1] -- fast enough to run every frame.
    """
    diff = cv2.absdiff(frame_gray, prev_gray)
    return float(diff.mean()) / 255.0


# ---------------------------------------------------------------------------
# Per-camera ViolenceDetector
# ---------------------------------------------------------------------------

class ViolenceDetector:
    """
    Per-camera violence detector with motion-guided inference triggering.

    Usage inside the detection pipeline:

        detector = ViolenceDetector(camera_id=1, camera_fps=30.0)

        # In the per-frame pipeline callable:
        violence_det = detector.update(frame_bgr)
        if violence_det:
            detections.append(violence_det)

    Parameters
    ----------
    camera_id : int
        Database ID of the owning camera (used for logging only).
    camera_fps : float
        Stream FPS -- used to size the rolling buffer and stride counter.
        Defaults to 30.0 if unknown.
    cooldown_s : float
        Minimum wall-clock seconds between successive violence Detection events
        for this camera.  Prevents alert floods during a prolonged fight.
    motion_guided : bool
        Whether to enable motion-spike triggered inference (default True).
        Disable for testing/benchmarking to isolate the stride-only behaviour.
    """

    def __init__(
        self,
        camera_id: int = 0,
        camera_fps: float = 30.0,
        cooldown_s: float = _COOLDOWN_S,
        motion_guided: bool = True,
    ):
        self.camera_id      = camera_id
        self._cooldown      = cooldown_s
        self._motion_guided = motion_guided

        try:
            self._model, self._device = _ModelSingleton.get()
            self._available = True
        except Exception as exc:
            logger.warning(f"[ViolenceDetector cam={camera_id}] Disabled -- {exc}")
            self._available = False
            self._model     = None
            self._device    = None

        if not self._available:
            return

        fps = camera_fps if camera_fps > 0 else 30.0
        buffer_frames = max(_NUM_FRAMES, int(_WINDOW_SPAN_S * fps))
        self._buffer: deque = deque(maxlen=buffer_frames)

        self._stride_frames = max(1, int(_STRIDE_S * fps))
        self._frame_count   = 0

        # Background inference thread plumbing
        self._pending_clip: Optional[list] = None
        self._pending_lock  = threading.Lock()
        self._result_prob: float = 0.0
        self._result_lock   = threading.Lock()
        self._infer_thread  = threading.Thread(
            target=self._inference_loop,
            daemon=True,
            name=f"violence-infer-cam{camera_id}",
        )
        self._running     = True
        self._infer_event = threading.Event()
        self._infer_thread.start()

        self._last_alert_time: float = 0.0

        # Motion-guided triggering state
        self._prev_gray: Optional[np.ndarray] = None
        self._motion_baseline: float = 0.02          # conservative start
        self._motion_frames_since_trigger: int = _MOTION_COOLDOWN_F  # allow immediately

        logger.info(
            f"[ViolenceDetector cam={camera_id}] "
            f"buffer={buffer_frames}f stride={self._stride_frames}f "
            f"threshold={_THRESHOLD} cooldown={_COOLDOWN_S}s "
            f"motion_guided={motion_guided}"
        )

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def update(self, frame_bgr: np.ndarray) -> Optional[Detection]:
        """
        Feed one BGR frame into the rolling buffer.

        Called synchronously from the camera capture thread -- must return fast.

        Returns a synthetic Detection(class_name="violence") when violence
        is confirmed AND the cooldown has elapsed; None otherwise.
        """
        if not self._available:
            return None

        # Convert BGR->RGB and buffer
        frame_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
        self._buffer.append(frame_rgb)
        self._frame_count += 1

        triggered = False

        # ---- Motion-guided triggering -------------------------------------------
        if self._motion_guided and len(self._buffer) >= _NUM_FRAMES:
            # Cheap grayscale for motion measurement (downsample to 64x64)
            small = cv2.resize(frame_bgr, (64, 64), interpolation=cv2.INTER_AREA)
            gray  = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)

            if self._prev_gray is not None:
                energy = _motion_energy(gray, self._prev_gray)

                # Update EMA baseline (slow adaptation -- ignores spikes)
                self._motion_baseline = (
                    _MOTION_EMA_ALPHA * energy
                    + (1.0 - _MOTION_EMA_ALPHA) * self._motion_baseline
                )

                # Spike check: fire only after enough frames to trust the EMA
                # and after the per-trigger cooldown has elapsed
                if (self._frame_count >= _MOTION_MIN_FRAMES
                        and self._motion_frames_since_trigger >= _MOTION_COOLDOWN_F
                        and energy > _MOTION_SPIKE_FACTOR * self._motion_baseline):
                    triggered = True
                    self._motion_frames_since_trigger = 0
                    logger.debug(
                        f"[ViolenceDetector cam={self.camera_id}] "
                        f"Motion spike: energy={energy:.4f} "
                        f"baseline={self._motion_baseline:.4f} "
                        f"ratio={energy / max(self._motion_baseline, 1e-9):.1f}x"
                    )
                else:
                    self._motion_frames_since_trigger += 1
            else:
                self._motion_frames_since_trigger += 1

            self._prev_gray = gray

        # ---- Stride-based triggering (fallback / supplement) --------------------
        if (not triggered
                and self._frame_count % self._stride_frames == 0
                and len(self._buffer) >= _NUM_FRAMES):
            triggered = True

        # ---- Submit clip to background inference thread -------------------------
        if triggered:
            buf_list = list(self._buffer)
            indices  = np.linspace(0, len(buf_list) - 1, _NUM_FRAMES, dtype=int)
            clip     = [buf_list[i] for i in indices]
            with self._pending_lock:
                self._pending_clip = clip
            self._infer_event.set()

        # ---- Return latest cached result ----------------------------------------
        with self._result_lock:
            prob = self._result_prob

        if prob < _THRESHOLD:
            return None

        # Cooldown check
        now = time.monotonic()
        if now - self._last_alert_time < self._cooldown:
            return None

        self._last_alert_time = now
        logger.info(
            f"[ViolenceDetector cam={self.camera_id}] "
            f"VIOLENCE -- confidence={prob:.3f}"
        )
        return Detection(
            class_id=99,            # sentinel id -- not a YOLO class
            class_name="violence",
            confidence=round(prob, 4),
            x1=0, y1=0, x2=0, y2=0,   # clip-level: no spatial bbox
            inference_time=0.0,
        )

    def stop(self):
        """Signal the inference thread to exit (called when camera stream stops)."""
        if not self._available:
            return
        self._running = False
        self._infer_event.set()
        self._infer_thread.join(timeout=3)

    # ------------------------------------------------------------------
    # Background inference loop
    # ------------------------------------------------------------------

    def _inference_loop(self):
        """Runs in a daemon thread; picks up pending clips and runs X3D-M."""
        while self._running:
            self._infer_event.wait(timeout=2.0)
            self._infer_event.clear()

            if not self._running:
                break

            with self._pending_lock:
                clip = self._pending_clip
                self._pending_clip = None

            if clip is None:
                continue

            try:
                prob = self._run_inference(clip)
                with self._result_lock:
                    self._result_prob = prob
            except Exception as exc:
                logger.error(
                    f"[ViolenceDetector cam={self.camera_id}] Inference error: {exc}"
                )

    @torch.inference_mode()
    def _run_inference(self, clip: list) -> float:
        """Preprocess clip and run X3D-M inference under the global GPU lock."""
        tensor = _preprocess_clip(clip, self._device)
        with _GPU_LOCK:
            if self._device.type == "cuda":
                torch.cuda.synchronize()
            output = self._model(tensor)
            if self._device.type == "cuda":
                torch.cuda.synchronize()
        probs = torch.softmax(output[0], dim=0)
        return probs[1].item()   # violence class
