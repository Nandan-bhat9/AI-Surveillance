"""
Monitoring Service — Phase 6

Provides live system metrics (CPU, RAM, Disk, GPU) and AI performance data
for the System Status Panel and Performance Panel on the dashboard.

Requires: psutil
"""

import os
import sys
import time
import sqlite3
from datetime import datetime

try:
    import psutil
    _HAS_PSUTIL = True
except ImportError:
    _HAS_PSUTIL = False

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import config

# ---------------------------------------------------------------------------
# Optional GPU via torch
# ---------------------------------------------------------------------------
try:
    import torch
    _HAS_TORCH = True
except ImportError:
    _HAS_TORCH = False


class MonitoringService:

    def __init__(self):
        self._db_path = os.path.join(ROOT_DIR, "events.db")
        self._start_time = time.time()
        self._cpu_cache = 0.0
        self._gpu_util_cache = 0.0

        # Background thread: sample CPU + GPU every 1 s so endpoints never block
        import threading

        if _HAS_PSUTIL:
            # Prime the CPU counter (first call always returns 0.0)
            psutil.cpu_percent(interval=None)

        def _sampler_loop():
            while True:
                # CPU
                if _HAS_PSUTIL:
                    try:
                        self._cpu_cache = round(psutil.cpu_percent(interval=1.0), 1)
                    except Exception:
                        time.sleep(1)
                else:
                    time.sleep(1)

                # GPU compute utilisation via nvidia-smi
                try:
                    import subprocess
                    result = subprocess.run(
                        ["nvidia-smi",
                         "--query-gpu=utilization.gpu",
                         "--format=csv,noheader,nounits"],
                        capture_output=True, text=True, timeout=2
                    )
                    val = result.stdout.strip().split("\n")[0].strip()
                    self._gpu_util_cache = float(val) if val else 0.0
                except Exception:
                    self._gpu_util_cache = 0.0

        t = threading.Thread(target=_sampler_loop, daemon=True, name="hw-sampler")
        t.start()

    # ------------------------------------------------------------------
    # System Status
    # ------------------------------------------------------------------

    def get_system_status(self):
        """
        Return a comprehensive system status snapshot suitable for the
        System Status Panel (refreshed every 2 s on the dashboard).
        """
        cpu_pct = self._cpu()
        ram = self._ram()
        disk = self._disk()
        gpu = self._gpu()
        db_status = self._db_status()

        return {
            "ai_model":      self._model_status(),
            "gpu_name":      gpu["name"],
            "gpu_pct":       gpu["pct"],         # VRAM usage %
            "gpu_util_pct":  round(self._gpu_util_cache, 1),  # Compute utilisation %
            "gpu_vram_used": gpu["vram_used_mb"],
            "gpu_vram_total":gpu["vram_total_mb"],
            "cpu_pct":       cpu_pct,
            "ram_pct":       ram["pct"],
            "ram_used_gb":   ram["used_gb"],
            "ram_total_gb":  ram["total_gb"],
            "disk_pct":      disk["pct"],
            "disk_used_gb":  disk["used_gb"],
            "disk_total_gb": disk["total_gb"],
            "database":      db_status,
            "backend":       "Online",
            "api":           "Online",
            "uptime_seconds":round(time.time() - self._start_time),
        }

    # ------------------------------------------------------------------
    # Performance Metrics
    # ------------------------------------------------------------------

    def get_performance_metrics(self, registry=None):
        """
        Return AI / camera performance metrics.
        registry: the CameraRegistry instance (optional, for FPS data).
        """
        fps_data = self._collect_fps(registry)
        detections_today = self._detections_today()

        return {
            "detection_latency_ms":  self._avg_inference_ms(),
            "avg_inference_time_ms": self._avg_inference_ms(),
            "current_fps":           fps_data["current"],
            "avg_fps":               fps_data["average"],
            "dropped_frames":        fps_data["dropped"],
            "frames_processed":      fps_data["total"],
            "detections_today":      detections_today,
            "detection_accuracy":    None,   # placeholder — model doesn't expose this yet
        }

    # ------------------------------------------------------------------
    # Storage Info
    # ------------------------------------------------------------------

    def get_storage_info(self, snapshot_folder=None):
        """Return snapshot storage statistics."""
        folder = snapshot_folder or getattr(config, "SNAPSHOT_FOLDER", "storage/snapshots")

        total_bytes = 0
        count = 0
        if os.path.isdir(folder):
            for fname in os.listdir(folder):
                fpath = os.path.join(folder, fname)
                if os.path.isfile(fpath):
                    total_bytes += os.path.getsize(fpath)
                    count += 1

        disk = self._disk()
        free_bytes = (disk["total_gb"] - disk["used_gb"]) * 1024 ** 3

        return {
            "snapshot_count":   count,
            "used_bytes":       total_bytes,
            "used_mb":          round(total_bytes / (1024 ** 2), 2),
            "free_bytes":       int(free_bytes),
            "free_mb":          round(free_bytes / (1024 ** 2), 2),
            "disk_total_gb":    disk["total_gb"],
            "disk_used_gb":     disk["used_gb"],
            "disk_free_gb":     round(disk["total_gb"] - disk["used_gb"], 2),
        }

    # ------------------------------------------------------------------
    # Camera Diagnostics
    # ------------------------------------------------------------------

    def get_camera_diagnostics(self, camera_id, registry=None):
        """Return diagnostic data for a single camera stream."""
        connected = False
        latency_ms = None
        dropped = 0
        reconnect_count = 0
        resolution = "Unknown"
        fps = 0
        codec = "Unknown"

        if registry is not None:
            stream = registry.get_stream(camera_id)
            if stream is not None:
                connected = stream.is_online
                fps = getattr(stream, "fps_actual", 0) or 0
                resolution = getattr(stream, "resolution", "Unknown")
                reconnect_count = getattr(stream, "reconnect_count", 0)
                dropped = getattr(stream, "dropped_frames", 0)
                codec = getattr(stream, "codec", "MJPEG")

        return {
            "connected":       connected,
            "latency_ms":      latency_ms,
            "fps":             fps,
            "dropped_frames":  dropped,
            "reconnect_count": reconnect_count,
            "resolution":      resolution,
            "codec":           codec,
        }

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _cpu(self):
        return self._cpu_cache

    def _ram(self):
        if _HAS_PSUTIL:
            vm = psutil.virtual_memory()
            return {
                "pct":      round(vm.percent, 1),
                "used_gb":  round(vm.used / (1024 ** 3), 2),
                "total_gb": round(vm.total / (1024 ** 3), 2),
            }
        return {"pct": 0.0, "used_gb": 0.0, "total_gb": 0.0}

    def _disk(self):
        if _HAS_PSUTIL:
            du = psutil.disk_usage(ROOT_DIR)
            return {
                "pct":      round(du.percent, 1),
                "used_gb":  round(du.used / (1024 ** 3), 2),
                "total_gb": round(du.total / (1024 ** 3), 2),
            }
        return {"pct": 0.0, "used_gb": 0.0, "total_gb": 0.0}

    def _gpu(self):
        if _HAS_TORCH and torch.cuda.is_available():
            try:
                name = torch.cuda.get_device_name(0)
                props = torch.cuda.get_device_properties(0)
                vram_total = round(props.total_memory / (1024 ** 2))
                vram_used  = round(torch.cuda.memory_allocated(0) / (1024 ** 2))
                # Rough utilisation estimate from memory usage
                pct = round((vram_used / vram_total) * 100, 1) if vram_total else 0
                return {"name": name, "pct": pct, "vram_used_mb": vram_used, "vram_total_mb": vram_total}
            except Exception:
                pass
        return {"name": "CPU (no GPU)", "pct": 0.0, "vram_used_mb": 0, "vram_total_mb": 0}

    def _db_status(self):
        try:
            conn = sqlite3.connect(self._db_path, timeout=1)
            conn.close()
            return "Connected"
        except Exception:
            return "Disconnected"

    def _model_status(self):
        """Heuristic: if torch + CUDA available, model is on GPU."""
        if _HAS_TORCH:
            device = getattr(config, "DEVICE", "cpu")
            return f"Loaded ({device.upper()})"
        return "Loaded (CPU)"

    def _avg_inference_ms(self):
        """Read average processing_time_ms from recent detections."""
        try:
            conn = sqlite3.connect(self._db_path, timeout=1)
            conn.row_factory = sqlite3.Row
            cur = conn.cursor()
            cur.execute(
                "SELECT AVG(processing_time_ms) as avg FROM detections WHERE deleted = 0 ORDER BY id DESC LIMIT 100"
            )
            row = cur.fetchone()
            conn.close()
            val = row["avg"] if row and row["avg"] else 0
            return round(float(val), 2)
        except Exception:
            return 0.0

    def _detections_today(self):
        today = datetime.now().strftime("%Y-%m-%d")
        try:
            conn = sqlite3.connect(self._db_path, timeout=1)
            cur = conn.cursor()
            cur.execute(
                "SELECT COUNT(*) FROM detections WHERE timestamp LIKE ? AND deleted = 0",
                (f"{today}%",),
            )
            count = cur.fetchone()[0]
            conn.close()
            return count
        except Exception:
            return 0

    def _collect_fps(self, registry):
        if registry is None:
            return {"current": 0, "average": 0, "dropped": 0, "total": 0}
        streams = []
        try:
            # registry may expose a dict or list
            if hasattr(registry, "_streams"):
                streams = list(registry._streams.values())
            elif hasattr(registry, "streams"):
                streams = list(registry.streams.values())
        except Exception:
            pass

        current_list = [getattr(s, "fps_actual", 0) or 0 for s in streams]
        dropped = sum(getattr(s, "dropped_frames", 0) for s in streams)
        total = sum(getattr(s, "frames_processed", 0) for s in streams)
        current = round(sum(current_list) / len(current_list), 1) if current_list else 0
        return {"current": current, "average": current, "dropped": dropped, "total": total}
