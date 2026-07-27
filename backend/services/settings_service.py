"""
Settings Service — Phase 5

Wraps DatabaseManager settings CRUD and applies live mutations to the
running `config` module so that detectors pick up changes immediately
without a backend restart.
"""

import logging
import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import config
from database.db import DatabaseManager, DEFAULT_SETTINGS

# Mapping from setting key → the config attribute it controls (if any)
_CONFIG_MAP = {
    "confidence_threshold":  "CONFIDENCE_THRESHOLD",
    "compute_mode":          "DEVICE",
    "logging_level":         None,   # handled specially
}

# Keys whose values must be cast before writing to config
_FLOAT_KEYS  = {"confidence_threshold"}
_INT_KEYS    = {"auto_refresh_interval", "camera_reconnect_delay",
                "max_snapshot_storage", "data_retention_days"}
_BOOL_KEYS   = {"snapshot_enabled", "notifications_enabled"}


def _cast(key: str, raw: str):
    """Cast a raw string setting value to its native Python type."""
    if key in _FLOAT_KEYS:
        return float(raw)
    if key in _INT_KEYS:
        return int(raw)
    if key in _BOOL_KEYS:
        return raw.lower() in ("true", "1", "yes")
    return raw  # str for everything else


class SettingsService:

    def __init__(self):
        self.db = DatabaseManager()

    # ------------------------------------------------------------------
    # Read
    # ------------------------------------------------------------------

    def get_all(self) -> dict:
        """Return all settings as a typed {key: native_value} dict."""
        raw = self.db.get_all_settings()
        return {k: _cast(k, v) for k, v in raw.items()}

    def get(self, key: str):
        """Return a single setting value (typed), or None."""
        raw = self.db.get_setting(key)
        if raw is None:
            return None
        return _cast(key, raw)

    # ------------------------------------------------------------------
    # Write
    # ------------------------------------------------------------------

    def update(self, key: str, value) -> bool:
        """
        Persist a setting and apply it live where possible.
        Returns False if the key is unknown.
        """
        if key not in DEFAULT_SETTINGS:
            return False

        ok = self.db.set_setting(key, value)
        if ok:
            self._apply_live(key, value)
        return ok

    def bulk_update(self, payload: dict) -> dict:
        """
        Update multiple settings at once.
        Returns {key: bool} indicating success per key.
        """
        results = {}
        for key, value in payload.items():
            results[key] = self.update(key, value)
        return results

    def reset(self):
        """Reset all settings to defaults and re-apply live."""
        self.db.reset_settings()
        # Re-apply all defaults to config
        for key, raw_value in DEFAULT_SETTINGS.items():
            self._apply_live(key, raw_value)

    # ------------------------------------------------------------------
    # Live application (no restart needed)
    # ------------------------------------------------------------------

    def _apply_live(self, key: str, raw_value):
        """Mutate the running config module / logging level in-process."""
        try:
            value = _cast(key, str(raw_value))

            if key == "confidence_threshold":
                config.CONFIDENCE_THRESHOLD = float(value)

            elif key == "compute_mode":
                # Only update if it's a concrete override (not "auto")
                if str(value).lower() == "cpu":
                    config.DEVICE = "cpu"
                elif str(value).lower() == "cuda":
                    import torch
                    config.DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
                # "auto" — leave existing config.DEVICE as-is

            elif key == "logging_level":
                level_str = str(value).upper()
                level = getattr(logging, level_str, logging.INFO)
                logging.getLogger().setLevel(level)

        except Exception as exc:
            logging.warning("settings_service: could not apply '%s' live: %s", key, exc)
