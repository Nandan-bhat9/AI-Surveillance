"""
Alert Service — KAVACH AI Surveillance Platform

Sends real alerts when critical/high threats are detected.

Channels supported:
  - Email         (SMTP / Gmail)
  - SMS           (Twilio)
  - Phone Call    (Twilio Voice)
  - Sound         (local audio playback)
  - Dashboard     (in-app notification — handled by existing NotificationService)

Design principles:
  - Every channel is independently enabled/disabled via settings or .env
  - Per-channel cooldown prevents alert storms (default 60 s for CRITICAL)
  - All sends are non-blocking (threaded) so the detection loop never stalls
  - Failures in one channel never block others
  - Full audit trail written to the surveillance logger

Usage (from event_manager or camera_registry):
    from backend.services.alert_service import AlertService
    alert = AlertService()
    alert.dispatch(threat_level="CRITICAL", class_name="Handgun",
                   camera="Camera 1", confidence=0.92, snapshot_path="/path/img.jpg")
"""

import os
import sys
import threading
import time
import logging
from datetime import datetime

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

logger = logging.getLogger("AI-Surveillance")

# ─────────────────────────────────────────────────────────────
# Optional heavy imports — silently degrade if not installed
# ─────────────────────────────────────────────────────────────
try:
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText
    from email.mime.image import MIMEImage
    _EMAIL_AVAILABLE = True
except ImportError:
    _EMAIL_AVAILABLE = False

try:
    from twilio.rest import Client as TwilioClient
    _TWILIO_AVAILABLE = True
except ImportError:
    _TWILIO_AVAILABLE = False



try:
    import pygame
    _PYGAME_AVAILABLE = True
except ImportError:
    _PYGAME_AVAILABLE = False


# ─────────────────────────────────────────────────────────────
# Threat levels that should fire alerts
# ─────────────────────────────────────────────────────────────
ALERT_LEVELS = {"CRITICAL", "HIGH"}

# Cooldown in seconds per channel, per camera.
# Prevents 100 identical alerts when a gun is visible for 30 seconds.
DEFAULT_COOLDOWN = {
    "CRITICAL": 60,   # 1 minute between same-type CRITICAL alerts per camera
    "HIGH":    120,   # 2 minutes for HIGH
}


class AlertService:
    """
    Central alert dispatcher for KAVACH.

    Constructor reads credentials from environment variables (or a .env file
    loaded by python-dotenv if present).  All settings can also be passed
    as constructor kwargs for programmatic control.
    """

    def __init__(
        self,
        # Email
        email_enabled: bool | None = None,
        smtp_host: str | None = None,
        smtp_port: int | None = None,
        smtp_user: str | None = None,
        smtp_password: str | None = None,
        email_from: str | None = None,
        email_to: str | None = None,           # comma-separated list

        # Twilio SMS + Voice
        twilio_enabled: bool | None = None,
        twilio_account_sid: str | None = None,
        twilio_auth_token: str | None = None,
        twilio_from_number: str | None = None,
        sms_to: str | None = None,             # comma-separated list
        call_to: str | None = None,            # comma-separated list



        # Sound
        sound_enabled: bool | None = None,
        sound_critical: str | None = None,     # path to .wav/.mp3
        sound_high: str | None = None,

        # Behaviour
        cooldown_critical: int | None = None,
        cooldown_high: int | None = None,
        alert_on_levels: set | None = None,
    ):
        # ── try to load .env silently ─────────────────────────────────────
        try:
            from dotenv import load_dotenv
            load_dotenv(os.path.join(ROOT_DIR, ".env"))
        except ImportError:
            pass

        def _env(key, default=None):
            return os.environ.get(key, default)

        # ── Email ──────────────────────────────────────────────────────────
        self.email_enabled   = email_enabled   if email_enabled   is not None else _env("ALERT_EMAIL_ENABLED", "false").lower() == "true"
        self.smtp_host       = smtp_host       or _env("SMTP_HOST", "smtp.gmail.com")
        self.smtp_port       = smtp_port       or int(_env("SMTP_PORT", "587"))
        self.smtp_user       = smtp_user       or _env("SMTP_USER", "")
        self.smtp_password   = smtp_password   or _env("SMTP_PASSWORD", "")
        self.email_from      = email_from      or _env("ALERT_EMAIL_FROM", self.smtp_user)
        self.email_to        = [e.strip() for e in (email_to or _env("ALERT_EMAIL_TO", "")).split(",") if e.strip()]

        # ── Twilio ─────────────────────────────────────────────────────────
        self.twilio_enabled       = twilio_enabled       if twilio_enabled       is not None else _env("ALERT_TWILIO_ENABLED", "false").lower() == "true"
        self.twilio_account_sid   = twilio_account_sid   or _env("TWILIO_ACCOUNT_SID", "")
        self.twilio_auth_token    = twilio_auth_token    or _env("TWILIO_AUTH_TOKEN", "")
        self.twilio_from_number   = twilio_from_number   or _env("TWILIO_FROM_NUMBER", "")
        self.sms_to               = [n.strip() for n in (sms_to  or _env("ALERT_SMS_TO", "")).split(",") if n.strip()]
        self.call_to              = [n.strip() for n in (call_to or _env("ALERT_CALL_TO", "")).split(",") if n.strip()]



        # ── Sound ──────────────────────────────────────────────────────────
        self.sound_enabled   = sound_enabled   if sound_enabled   is not None else _env("ALERT_SOUND_ENABLED", "true").lower() == "true"
        self.sound_critical  = sound_critical  or _env("ALERT_SOUND_CRITICAL",  os.path.join(ROOT_DIR, "assets", "alert_critical.wav"))
        self.sound_high      = sound_high      or _env("ALERT_SOUND_HIGH",      os.path.join(ROOT_DIR, "assets", "alert_high.wav"))

        # ── Behaviour ──────────────────────────────────────────────────────
        self.cooldown = {
            "CRITICAL": cooldown_critical if cooldown_critical is not None else int(_env("ALERT_COOLDOWN_CRITICAL", str(DEFAULT_COOLDOWN["CRITICAL"]))),
            "HIGH":     cooldown_high     if cooldown_high     is not None else int(_env("ALERT_COOLDOWN_HIGH",     str(DEFAULT_COOLDOWN["HIGH"]))),
        }
        self.alert_on_levels = alert_on_levels or ALERT_LEVELS

        # ── Cooldown state: (camera, class_name, level) → last_sent epoch ─
        self._last_sent: dict[tuple, float] = {}
        self._lock = threading.Lock()

        # ── pygame init (sound) ────────────────────────────────────────────
        if self.sound_enabled and _PYGAME_AVAILABLE:
            try:
                pygame.mixer.init()
            except Exception as exc:
                logger.warning(f"[Alert] pygame mixer init failed: {exc}")

        logger.info("[Alert] AlertService initialised. channels="
                    f"email={self.email_enabled}, twilio={self.twilio_enabled}, "
                    f"sound={self.sound_enabled}")

    # ─────────────────────────────────────────────────────────────────────
    # Public API
    # ─────────────────────────────────────────────────────────────────────

    def dispatch(
        self,
        threat_level: str,
        class_name: str,
        camera: str,
        confidence: float,
        snapshot_path: str | None = None,
    ) -> bool:
        """
        Main entry point.  Call this from EventManager whenever an event is saved.

        Returns True if alerts were dispatched, False if suppressed by cooldown
        or threat level not in alert_on_levels.
        """
        if threat_level not in self.alert_on_levels:
            return False

        # ── Cooldown check ─────────────────────────────────────────────────
        key = (camera, class_name, threat_level)
        now = time.time()
        cooldown_secs = self.cooldown.get(threat_level, 60)

        with self._lock:
            last = self._last_sent.get(key, 0)
            if now - last < cooldown_secs:
                return False   # still in cooldown window
            self._last_sent[key] = now

        # ── Fire all channels in parallel ──────────────────────────────────
        ctx = AlertContext(
            threat_level=threat_level,
            class_name=class_name,
            camera=camera,
            confidence=confidence,
            snapshot_path=snapshot_path,
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        )

        logger.info(f"[Alert] Dispatching alerts | {threat_level} | {class_name} | {camera} | {confidence:.0%}")

        threads = []
        if self.email_enabled:
            threads.append(threading.Thread(target=self._send_email,    args=(ctx,), daemon=True))
        if self.twilio_enabled and self.sms_to:
            threads.append(threading.Thread(target=self._send_sms,      args=(ctx,), daemon=True))
        if self.twilio_enabled and self.call_to:
            threads.append(threading.Thread(target=self._send_call,     args=(ctx,), daemon=True))

        if self.sound_enabled:
            threads.append(threading.Thread(target=self._play_sound,    args=(ctx,), daemon=True))

        for t in threads:
            t.start()

        return True

    # ─────────────────────────────────────────────────────────────────────
    # Channel implementations
    # ─────────────────────────────────────────────────────────────────────

    def _send_email(self, ctx: "AlertContext"):
        """Send HTML alert email with optional snapshot attachment."""
        if not _EMAIL_AVAILABLE:
            logger.error("[Alert][Email] smtplib not available.")
            return
        if not self.email_to:
            logger.warning("[Alert][Email] No recipient configured (ALERT_EMAIL_TO).")
            return

        subject = f"🚨 KAVACH ALERT: {ctx.threat_level} — {ctx.class_name} on {ctx.camera}"
        html_body = _email_html(ctx)

        try:
            msg = MIMEMultipart("related")
            msg["Subject"] = subject
            msg["From"]    = self.email_from
            msg["To"]      = ", ".join(self.email_to)

            alt = MIMEMultipart("alternative")
            alt.attach(MIMEText(html_body, "html"))
            msg.attach(alt)

            # Attach snapshot inline if available
            if ctx.snapshot_path and os.path.isfile(ctx.snapshot_path):
                with open(ctx.snapshot_path, "rb") as f:
                    img = MIMEImage(f.read())
                    img.add_header("Content-ID", "<snapshot>")
                    img.add_header("Content-Disposition", "inline", filename=os.path.basename(ctx.snapshot_path))
                    msg.attach(img)

            with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                server.ehlo()
                server.starttls()
                server.login(self.smtp_user, self.smtp_password)
                server.sendmail(self.email_from, self.email_to, msg.as_string())

            logger.info(f"[Alert][Email] Sent to {self.email_to}")

        except Exception as exc:
            logger.error(f"[Alert][Email] FAILED: {exc}")

    def _send_sms(self, ctx: "AlertContext"):
        """Send SMS via Twilio to all configured numbers."""
        if not _TWILIO_AVAILABLE:
            logger.error("[Alert][SMS] twilio package not installed. pip install twilio")
            return
        if not self.twilio_account_sid or not self.twilio_auth_token:
            logger.error("[Alert][SMS] Twilio credentials not configured.")
            return

        body = (
            f"🚨 KAVACH ALERT\n"
            f"Threat: {ctx.threat_level}\n"
            f"Object: {ctx.class_name}\n"
            f"Camera: {ctx.camera}\n"
            f"Confidence: {ctx.confidence:.0%}\n"
            f"Time: {ctx.timestamp}"
        )

        try:
            client = TwilioClient(self.twilio_account_sid, self.twilio_auth_token)
            for number in self.sms_to:
                msg = client.messages.create(
                    body=body,
                    from_=self.twilio_from_number,
                    to=number,
                )
                logger.info(f"[Alert][SMS] Sent to {number} — SID: {msg.sid}")
        except Exception as exc:
            logger.error(f"[Alert][SMS] FAILED: {exc}")

    def _send_call(self, ctx: "AlertContext"):
        """Trigger an automated voice call via Twilio."""
        if not _TWILIO_AVAILABLE:
            logger.error("[Alert][Call] twilio package not installed. pip install twilio")
            return
        if not self.twilio_account_sid or not self.twilio_auth_token:
            logger.error("[Alert][Call] Twilio credentials not configured.")
            return

        # TwiML — text spoken on the call
        twiml = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
  <Say voice="alice" language="en-IN">
    KAVACH Security Alert.
    {ctx.threat_level} threat detected.
    {ctx.class_name} detected on {ctx.camera}.
    Confidence: {int(ctx.confidence * 100)} percent.
    Please check the surveillance dashboard immediately.
  </Say>
  <Pause length="1"/>
  <Say voice="alice" language="en-IN">Repeating. {ctx.class_name} on {ctx.camera}. This is a {ctx.threat_level} alert.</Say>
</Response>"""

        try:
            client = TwilioClient(self.twilio_account_sid, self.twilio_auth_token)
            for number in self.call_to:
                call = client.calls.create(
                    twiml=twiml,
                    from_=self.twilio_from_number,
                    to=number,
                )
                logger.info(f"[Alert][Call] Call initiated to {number} — SID: {call.sid}")
        except Exception as exc:
            logger.error(f"[Alert][Call] FAILED: {exc}")



    def _play_sound(self, ctx: "AlertContext"):
        """Play a local alert sound using pygame."""
        if not _PYGAME_AVAILABLE:
            logger.warning("[Alert][Sound] pygame not installed. pip install pygame")
            return

        sound_file = self.sound_critical if ctx.threat_level == "CRITICAL" else self.sound_high

        if not sound_file or not os.path.isfile(sound_file):
            logger.warning(f"[Alert][Sound] Sound file not found: {sound_file}")
            # ── Fallback: generate a simple beep using pygame.sndarray ──
            self._beep_fallback(ctx.threat_level)
            return

        try:
            sound = pygame.mixer.Sound(sound_file)
            sound.play()
            # Wait for it to finish (non-blocking relative to detection loop
            # because this runs in its own daemon thread)
            pygame.time.wait(int(sound.get_length() * 1000))
            logger.info(f"[Alert][Sound] Played: {sound_file}")
        except Exception as exc:
            logger.error(f"[Alert][Sound] FAILED: {exc}")
            self._beep_fallback(ctx.threat_level)

    def _beep_fallback(self, threat_level: str):
        """Generate a synthetic beep if no sound file is configured."""
        try:
            import numpy as np
            sample_rate = 44100
            freq   = 1000 if threat_level == "CRITICAL" else 700
            dur    = 0.5  # seconds
            t      = np.linspace(0, dur, int(sample_rate * dur), False)
            wave   = (np.sin(2 * np.pi * freq * t) * 32767).astype(np.int16)
            stereo = np.column_stack([wave, wave])
            sound  = pygame.sndarray.make_sound(stereo)
            sound.play()
            pygame.time.wait(int(dur * 1000))
        except Exception as exc:
            logger.warning(f"[Alert][Sound] Beep fallback failed: {exc}")


# ─────────────────────────────────────────────────────────────
# Data class
# ─────────────────────────────────────────────────────────────

class AlertContext:
    __slots__ = ("threat_level", "class_name", "camera", "confidence", "snapshot_path", "timestamp")

    def __init__(self, threat_level, class_name, camera, confidence, snapshot_path, timestamp):
        self.threat_level  = threat_level
        self.class_name    = class_name
        self.camera        = camera
        self.confidence    = confidence
        self.snapshot_path = snapshot_path
        self.timestamp     = timestamp


# ─────────────────────────────────────────────────────────────
# Email HTML template
# ─────────────────────────────────────────────────────────────

def _email_html(ctx: AlertContext) -> str:
    level_color = {"CRITICAL": "#dc2626", "HIGH": "#ea580c", "MEDIUM": "#d97706"}.get(ctx.threat_level, "#6b7280")
    has_snapshot = ctx.snapshot_path and os.path.isfile(ctx.snapshot_path)
    snapshot_html = '<img src="cid:snapshot" style="max-width:100%;border-radius:8px;margin-top:16px;" alt="Snapshot"/>' if has_snapshot else ""

    return f"""<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"/></head>
<body style="margin:0;padding:0;background:#0f1117;font-family:monospace,sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0" style="background:#0f1117;padding:24px;">
    <tr><td align="center">
      <table width="600" cellpadding="0" cellspacing="0" style="background:#1a1d27;border-radius:12px;overflow:hidden;border:1px solid #2d3148;">
        <tr><td style="background:{level_color};padding:20px 32px;">
          <h1 style="margin:0;color:#fff;font-size:22px;letter-spacing:2px;">🚨 KAVACH SECURITY ALERT</h1>
          <p style="margin:6px 0 0;color:rgba(255,255,255,0.85);font-size:13px;">{ctx.threat_level} THREAT DETECTED</p>
        </td></tr>
        <tr><td style="padding:28px 32px;">
          <table width="100%">
            <tr>
              <td style="color:#6b7280;font-size:12px;padding:6px 0;width:140px;">OBJECT DETECTED</td>
              <td style="color:#f1f5f9;font-size:14px;font-weight:bold;">{ctx.class_name}</td>
            </tr>
            <tr>
              <td style="color:#6b7280;font-size:12px;padding:6px 0;">CAMERA</td>
              <td style="color:#f1f5f9;font-size:14px;">{ctx.camera}</td>
            </tr>
            <tr>
              <td style="color:#6b7280;font-size:12px;padding:6px 0;">CONFIDENCE</td>
              <td style="color:#f1f5f9;font-size:14px;">{ctx.confidence:.0%}</td>
            </tr>
            <tr>
              <td style="color:#6b7280;font-size:12px;padding:6px 0;">THREAT LEVEL</td>
              <td style="color:{level_color};font-size:14px;font-weight:bold;">{ctx.threat_level}</td>
            </tr>
            <tr>
              <td style="color:#6b7280;font-size:12px;padding:6px 0;">TIMESTAMP</td>
              <td style="color:#f1f5f9;font-size:14px;">{ctx.timestamp}</td>
            </tr>
          </table>
          {snapshot_html}
          <p style="margin:24px 0 0;color:#6b7280;font-size:11px;border-top:1px solid #2d3148;padding-top:16px;">
            This is an automated alert from the KAVACH AI Surveillance Platform.<br/>
            Please check your dashboard immediately.
          </p>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>"""