import { useState, useEffect, useCallback } from "react";
import {
  Settings as SettingsIcon,
  SlidersHorizontal,
  Bell,
  Monitor,
  RotateCcw,
  Save,
  CheckCircle2,
  XCircle,
  Loader2,
  ChevronRight,
  Trash2,
  AlertTriangle,
  Sun,
  Moon,
} from "lucide-react";
import { getSettings, updateSettings, resetSettings, factoryReset } from "../api/api";
import { useTheme } from "../context/ThemeContext";

// ─── Tabs ────────────────────────────────────────────────────────────────────
const TABS = [
  { id: "detection",     label: "Detection",    icon: SlidersHorizontal },
  { id: "system",        label: "System",        icon: SettingsIcon },
  { id: "notifications", label: "Notifications", icon: Bell },
  { id: "display",       label: "Display",       icon: Monitor },
];

// ─── Helpers ─────────────────────────────────────────────────────────────────
function Toggle({ checked, onChange, id }) {
  return (
    <label htmlFor={id} className="relative inline-flex items-center cursor-pointer">
      <input
        id={id}
        type="checkbox"
        checked={Boolean(checked)}
        onChange={(e) => onChange(e.target.checked)}
        className="sr-only peer"
      />
      <div className="w-11 h-6 bg-muted rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-primary transition-colors" />
    </label>
  );
}

function FieldRow({ label, hint, children }) {
  return (
    <div className="flex items-center justify-between gap-6 py-3.5 border-b border-border last:border-0">
      <div className="min-w-0">
        <p className="text-sm font-medium text-foreground leading-snug">{label}</p>
        {hint && <p className="text-xs text-muted-foreground mt-0.5">{hint}</p>}
      </div>
      <div className="shrink-0">{children}</div>
    </div>
  );
}

function SectionHeading({ children }) {
  return (
    <h3 className="text-xs font-bold font-mono uppercase tracking-widest text-primary mb-1 mt-6 first:mt-0 flex items-center gap-2">
      <ChevronRight className="w-3 h-3" />
      {children}
    </h3>
  );
}

function inputCls() {
  return "bg-background border border-border rounded-md px-3 py-2 text-sm text-foreground focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary/50 transition-all w-44";
}

function selectCls() {
  return "bg-background border border-border rounded-md px-3 py-2 text-sm text-foreground focus:border-primary focus:outline-none transition-all w-44 cursor-pointer";
}

// ─── Detection Tab ────────────────────────────────────────────────────────────
function DetectionTab({ s, set }) {
  const rawVal = s.confidence_threshold ?? 0.6;
  const pct = Math.round(rawVal * 100);

  const severityLabel = pct >= 80 ? "Very Strict" : pct >= 60 ? "Strict" : pct >= 40 ? "Moderate" : "Loose";
  const severityColor = pct >= 80 ? "text-red-400" : pct >= 60 ? "text-orange-400" : pct >= 40 ? "text-yellow-400" : "text-green-400";

  return (
    <div>
      <SectionHeading>AI Detection</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow
          label="Confidence Threshold"
          hint={`Only detections ≥ ${pct}% confidence are recorded · ${severityLabel}`}
        >
          <div className="flex flex-col gap-2 w-52">
            <div className="flex items-center gap-3">
              <input
                id="confidence-threshold"
                type="range"
                min="0.10"
                max="0.99"
                step="0.01"
                value={rawVal}
                onChange={(e) => set("confidence_threshold", parseFloat(e.target.value))}
                className="flex-1"
              />
              <span className={`text-sm font-bold font-mono w-12 text-right ${severityColor}`}>
                {pct}%
              </span>
            </div>
            {/* Visual track fill indicator */}
            <div className="flex justify-between text-[9px] font-mono text-muted-foreground">
              <span>10%</span>
              <span>Threshold</span>
              <span>99%</span>
            </div>
          </div>
        </FieldRow>

        <FieldRow
          label="Compute Mode"
          hint="Where to run the neural network inference"
        >
          <select
            id="compute-mode"
            value={s.compute_mode ?? "auto"}
            onChange={(e) => set("compute_mode", e.target.value)}
            className={selectCls()}
          >
            <option value="auto">Auto (recommended)</option>
            <option value="cuda">Force CUDA (GPU)</option>
            <option value="cpu">Force CPU</option>
          </select>
        </FieldRow>
      </div>

      <SectionHeading>Snapshots</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow
          label="Snapshot Capture"
          hint="Save a JPEG frame for every detection event"
        >
          <Toggle
            id="snapshot-enabled"
            checked={Boolean(s.snapshot_enabled)}
            onChange={(v) => set("snapshot_enabled", v)}
          />
        </FieldRow>

        <FieldRow
          label="Max Snapshot Storage"
          hint="Oldest snapshots are pruned when this limit is reached"
        >
          <div className="flex items-center gap-2 w-44">
            <input
              id="max-snapshot-storage"
              type="number"
              min="50"
              max="10000"
              step="50"
              value={s.max_snapshot_storage ?? 500}
              onChange={(e) => set("max_snapshot_storage", parseInt(e.target.value, 10))}
              className={inputCls()}
            />
            <span className="text-xs text-muted-foreground">MB</span>
          </div>
        </FieldRow>
      </div>

      <SectionHeading>Auto Cleanup</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow
          label="Enable Auto Cleanup"
          hint="Automatically delete snapshots older than the retention period"
        >
          <Toggle
            id="snapshot-cleanup-enabled"
            checked={s.snapshot_cleanup_enabled === "true" || s.snapshot_cleanup_enabled === true}
            onChange={(v) => set("snapshot_cleanup_enabled", v ? "true" : "false")}
          />
        </FieldRow>

        <FieldRow
          label="Snapshot Retention Period"
          hint="Snapshots older than this will be purged automatically"
        >
          <div className="flex gap-2 w-44">
            {[7, 30, 90].map((d) => (
              <button
                key={d}
                id={`retention-${d}d`}
                onClick={() => set("snapshot_cleanup_days", String(d))}
                className={`flex-1 px-2 py-2 rounded-lg text-xs font-mono uppercase tracking-wider border transition-all cursor-pointer ${
                  String(s.snapshot_cleanup_days ?? "90") === String(d)
                    ? "bg-primary text-primary-foreground border-primary shadow-[0_0_10px_rgba(229,9,20,0.3)]"
                    : "bg-background text-muted-foreground border-border hover:border-primary/50 hover:text-foreground"
                }`}
              >
                {d}d
              </button>
            ))}
          </div>
        </FieldRow>
      </div>
    </div>
  );
}

// ─── System Tab ───────────────────────────────────────────────────────────────
function SystemTab({ s, set }) {
  return (
    <div>
      <SectionHeading>Facility</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow label="Facility Name" hint="Displayed in headers and exports">
          <input
            id="facility-name"
            type="text"
            value={s.facility_name ?? ""}
            onChange={(e) => set("facility_name", e.target.value)}
            className={inputCls()}
            maxLength={64}
            placeholder="My Facility"
          />
        </FieldRow>

        <FieldRow
          label="Data Retention Period"
          hint="Detection events older than this are purged"
        >
          <div className="flex items-center gap-2 w-44">
            <input
              id="data-retention-days"
              type="number"
              min="1"
              max="3650"
              value={s.data_retention_days ?? 90}
              onChange={(e) => set("data_retention_days", parseInt(e.target.value, 10))}
              className={inputCls()}
            />
            <span className="text-xs text-muted-foreground">days</span>
          </div>
        </FieldRow>
      </div>

      <SectionHeading>Performance</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow
          label="Dashboard Auto-Refresh"
          hint="How often the dashboard polls the backend"
        >
          <div className="flex items-center gap-2 w-44">
            <input
              id="auto-refresh-interval"
              type="number"
              min="1"
              max="60"
              value={s.auto_refresh_interval ?? 5}
              onChange={(e) => set("auto_refresh_interval", parseInt(e.target.value, 10))}
              className={inputCls()}
            />
            <span className="text-xs text-muted-foreground">sec</span>
          </div>
        </FieldRow>

        <FieldRow
          label="Camera Reconnect Delay"
          hint="Seconds to wait before retrying a dropped stream"
        >
          <div className="flex items-center gap-2 w-44">
            <input
              id="camera-reconnect-delay"
              type="number"
              min="1"
              max="120"
              value={s.camera_reconnect_delay ?? 5}
              onChange={(e) => set("camera_reconnect_delay", parseInt(e.target.value, 10))}
              className={inputCls()}
            />
            <span className="text-xs text-muted-foreground">sec</span>
          </div>
        </FieldRow>

        <FieldRow
          label="Logging Level"
          hint="Verbosity of the backend log output"
        >
          <select
            id="logging-level"
            value={s.logging_level ?? "INFO"}
            onChange={(e) => set("logging_level", e.target.value)}
            className={selectCls()}
          >
            <option value="DEBUG">DEBUG</option>
            <option value="INFO">INFO</option>
            <option value="WARNING">WARNING</option>
            <option value="ERROR">ERROR</option>
          </select>
        </FieldRow>
      </div>
    </div>
  );
}

// ─── Notifications Tab ────────────────────────────────────────────────────────
function NotificationsTab({ s, set }) {
  return (
    <div>
      <SectionHeading>Alert Settings</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow
          label="Browser Notifications"
          hint="Show system notification popups for critical events"
        >
          <Toggle
            id="notifications-enabled"
            checked={Boolean(s.notifications_enabled)}
            onChange={(v) => set("notifications_enabled", v)}
          />
        </FieldRow>

        <FieldRow
          label="Critical Alert Audio"
          hint="Play an alert sound when threat level is CRITICAL"
        >
          <Toggle
            id="audio-alerts-enabled"
            checked={Boolean(s.audio_alerts_enabled ?? true)}
            onChange={(v) => set("audio_alerts_enabled", v)}
          />
        </FieldRow>

        <FieldRow
          label="Auto-Resolve Low Confidence Alerts"
          hint="Automatically close alerts with confidence < 40%"
        >
          <Toggle
            id="auto-resolve-low-confidence"
            checked={Boolean(s.auto_resolve_low_confidence ?? true)}
            onChange={(v) => set("auto_resolve_low_confidence", v)}
          />
        </FieldRow>

        <FieldRow
          label="Minimum Notification Severity"
          hint="Only send notifications for events at or above this level"
        >
          <select
            id="min-notification-severity"
            value={s.min_notification_severity ?? "medium"}
            onChange={(e) => set("min_notification_severity", e.target.value)}
            className={selectCls()}
          >
            <option value="low">Low & above</option>
            <option value="medium">Medium & above</option>
            <option value="high">High & above</option>
            <option value="critical">Critical only</option>
          </select>
        </FieldRow>
      </div>
    </div>
  );
}

// ─── Display Tab — with REAL theme toggle ──────────────────────────────────────
function DisplayTab({ s, set }) {
  const { theme, setTheme } = useTheme();

  return (
    <div>
      <SectionHeading>Appearance</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        {/* Live theme toggle — works immediately across the whole app */}
        <FieldRow
          label="UI Theme"
          hint="Switches instantly across the entire application"
        >
          <div className="flex gap-2">
            <button
              id="theme-dark"
              onClick={() => { setTheme("dark"); set("theme", "dark"); }}
              className={`flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-mono border transition-all cursor-pointer ${
                theme === "dark"
                  ? "bg-primary text-primary-foreground border-primary shadow-[0_0_12px_rgba(229,9,20,0.35)]"
                  : "bg-background text-muted-foreground border-border hover:border-primary/50 hover:text-foreground"
              }`}
            >
              <Moon className="w-4 h-4" />
              Dark
            </button>
            <button
              id="theme-light"
              onClick={() => { setTheme("light"); set("theme", "light"); }}
              className={`flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-mono border transition-all cursor-pointer ${
                theme === "light"
                  ? "bg-primary text-primary-foreground border-primary shadow-[0_0_12px_rgba(229,9,20,0.35)]"
                  : "bg-background text-muted-foreground border-border hover:border-primary/50 hover:text-foreground"
              }`}
            >
              <Sun className="w-4 h-4" />
              Light
            </button>
          </div>
        </FieldRow>

        <FieldRow
          label="Current Theme"
          hint="Active color scheme applied across the system"
        >
          <span className="inline-flex items-center gap-2 px-3 py-1.5 rounded-lg bg-muted text-sm font-mono text-muted-foreground border border-border">
            {theme === "dark" ? <Moon className="w-3.5 h-3.5" /> : <Sun className="w-3.5 h-3.5 text-yellow-400" />}
            {theme === "dark" ? "Dark Mode" : "Light Mode"}
          </span>
        </FieldRow>
      </div>

      <SectionHeading>Camera Display</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow
          label="Show Confidence on Feed"
          hint="Overlay detection confidence % on live camera cards"
        >
          <Toggle
            id="show-confidence-overlay"
            checked={Boolean(s.show_confidence_overlay ?? true)}
            onChange={(v) => set("show_confidence_overlay", v)}
          />
        </FieldRow>

        <FieldRow
          label="Show Bounding Boxes"
          hint="Display detection bounding boxes on snapshot images"
        >
          <Toggle
            id="show-bounding-boxes"
            checked={Boolean(s.show_bounding_boxes ?? true)}
            onChange={(v) => set("show_bounding_boxes", v)}
          />
        </FieldRow>

        <FieldRow
          label="Compact Card Layout"
          hint="Use a denser camera card layout to fit more cameras"
        >
          <Toggle
            id="compact-card-layout"
            checked={Boolean(s.compact_card_layout ?? false)}
            onChange={(v) => set("compact_card_layout", v)}
          />
        </FieldRow>
      </div>
    </div>
  );
}

// ─── Main Page ───────────────────────────────────────────────────────────────
export default function Settings() {
  const [activeTab,     setActiveTab]     = useState("detection");
  const [settings,      setSettingsState] = useState({});
  const [loading,       setLoading]       = useState(true);
  const [saving,        setSaving]        = useState(false);
  const [toast,         setToast]         = useState(null);
  const [confirmReset,  setConfirmReset]  = useState(false);
  const [resetting,     setResetting]     = useState(false);
  const { theme, setTheme } = useTheme();

  // ── Load settings on mount ──────────────────────────────────────────────
  const loadSettings = useCallback(async () => {
    try {
      setLoading(true);
      const data = await getSettings();
      // Merge backend settings but keep the ACTIVE theme from localStorage.
      // Never let the backend value override what the user just picked.
      setSettingsState((prev) => ({ ...data, theme }));
    } catch {
      showToast("err", "Failed to load settings from server.");
    } finally {
      setLoading(false);
    }
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => { loadSettings(); }, [loadSettings]);

  // ── Toast helper ────────────────────────────────────────────────────────
  function showToast(type, msg) {
    setToast({ type, msg });
    setTimeout(() => setToast(null), 3500);
  }

  // ── Update a single key in local state ─────────────────────────────────
  function set(key, value) {
    setSettingsState((prev) => ({ ...prev, [key]: value }));
  }

  // ── Save ────────────────────────────────────────────────────────────────
  async function handleSave() {
    try {
      setSaving(true);
      // Always persist the currently active theme
      const payload = { ...settings, theme };
      await updateSettings(payload);
      showToast("ok", "Configuration saved successfully.");
    } catch (err) {
      const msg = err?.response?.data?.error ?? "Save failed. Check the backend.";
      showToast("err", msg);
    } finally {
      setSaving(false);
    }
  }

  // ── Reset to defaults ───────────────────────────────────────────────────
  async function handleReset() {
    if (!confirm("Reset ALL settings to factory defaults?")) return;
    try {
      setSaving(true);
      const defaults = await resetSettings();
      // Keep the current active theme — don't reset it
      setSettingsState({ ...defaults, theme });
      showToast("ok", "Settings reset to defaults.");
    } catch {
      showToast("err", "Reset failed. Backend may be unavailable.");
    } finally {
      setSaving(false);
    }
  }

  // ── Factory Reset ───────────────────────────────────────────────────────
  async function handleFactoryReset() {
    try {
      setResetting(true);
      const result = await factoryReset();
      setConfirmReset(false);
      showToast(
        "ok",
        `Cleared: ${result.events_deleted} events, ${result.files_deleted} snapshot files.`
      );
    } catch {
      showToast("err", "Factory reset failed. Check backend logs.");
    } finally {
      setResetting(false);
    }
  }

  // ── Active Panel ─────────────────────────────────────────────────────────
  const ActivePanel =
    activeTab === "detection"     ? DetectionTab      :
    activeTab === "system"        ? SystemTab         :
    activeTab === "notifications" ? NotificationsTab  :
                                    DisplayTab;

  return (
    <>
      {/* ── Factory Reset Confirmation Modal ── */}
      {confirmReset && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
          <div
            className="absolute inset-0 bg-black/70 backdrop-blur-sm"
            onClick={() => !resetting && setConfirmReset(false)}
          />
          <div className="relative z-10 bg-card border border-red-500/40 rounded-2xl p-6 w-full max-w-md shadow-[0_0_40px_rgba(239,68,68,0.2)]">
            <div className="flex items-center gap-3 mb-4">
              <div className="w-10 h-10 rounded-full bg-red-500/15 border border-red-500/30 flex items-center justify-center shrink-0">
                <AlertTriangle className="w-5 h-5 text-red-400" />
              </div>
              <div>
                <h2 className="text-base font-bold font-mono uppercase tracking-widest text-foreground">
                  Factory Reset
                </h2>
                <p className="text-xs text-muted-foreground mt-0.5">This action cannot be undone</p>
              </div>
            </div>

            <div className="bg-red-950/30 border border-red-500/20 rounded-xl p-4 mb-6 space-y-2">
              <p className="text-sm text-red-300 font-medium">The following will be permanently deleted:</p>
              <ul className="text-xs text-red-200/80 space-y-1 list-none">
                <li className="flex items-center gap-2"><span className="w-1.5 h-1.5 rounded-full bg-red-400 shrink-0" />All detection events &amp; logs</li>
                <li className="flex items-center gap-2"><span className="w-1.5 h-1.5 rounded-full bg-red-400 shrink-0" />All snapshot image files on disk</li>
                <li className="flex items-center gap-2"><span className="w-1.5 h-1.5 rounded-full bg-red-400 shrink-0" />All notifications</li>
              </ul>
              <p className="text-xs text-muted-foreground pt-1">
                Cameras and settings are <span className="text-emerald-400 font-medium">kept</span>.
              </p>
            </div>

            <div className="flex gap-3">
              <button
                id="factory-reset-cancel"
                onClick={() => setConfirmReset(false)}
                disabled={resetting}
                className="flex-1 px-4 py-2.5 rounded-lg border border-border text-sm font-medium text-muted-foreground hover:text-foreground hover:border-foreground/30 transition-colors cursor-pointer disabled:opacity-40"
              >
                Cancel
              </button>
              <button
                id="factory-reset-confirm"
                onClick={handleFactoryReset}
                disabled={resetting}
                className="flex-1 inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-lg bg-red-600 hover:bg-red-500 text-white text-sm font-bold font-mono uppercase tracking-wider transition-colors shadow-[0_0_20px_rgba(239,68,68,0.3)] cursor-pointer disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {resetting ? (
                  <><Loader2 className="w-4 h-4 animate-spin" /> Clearing…</>
                ) : (
                  <><Trash2 className="w-4 h-4" /> Confirm Reset</>
                )}
              </button>
            </div>
          </div>
        </div>
      )}

      <div className="flex flex-col h-full max-w-5xl mx-auto">
        {/* Header */}
        <div className="shrink-0 mb-8">
          <h1 className="text-2xl font-bold font-mono tracking-widest uppercase flex items-center gap-3">
            <SettingsIcon className="w-7 h-7 text-primary" />
            System Configuration
          </h1>
          <p className="text-muted-foreground text-sm mt-1">
            Persistent settings — changes apply live without restarting the server.
          </p>
        </div>

        <div className="flex flex-1 gap-8 overflow-hidden">
          {/* Sidebar nav */}
          <div className="w-52 shrink-0 space-y-1.5">
            {TABS.map((tab) => {
              const Icon = tab.icon;
              const active = activeTab === tab.id;
              return (
                <button
                  key={tab.id}
                  id={`tab-${tab.id}`}
                  onClick={() => setActiveTab(tab.id)}
                  className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium transition-all cursor-pointer ${
                    active
                      ? "bg-primary text-primary-foreground shadow-[0_0_15px_rgba(229,9,20,0.3)]"
                      : "bg-card text-muted-foreground border border-border hover:bg-muted/50 hover:text-foreground"
                  }`}
                >
                  <Icon className="w-4 h-4 shrink-0" />
                  {tab.label}
                </button>
              );
            })}

            {/* Quick theme toggle in sidebar */}
            <div className="pt-4 border-t border-border mt-4">
              <p className="text-[10px] font-mono text-muted-foreground uppercase tracking-widest mb-2 px-1">
                Quick Toggle
              </p>
              <button
                id="sidebar-theme-toggle"
                onClick={() => {
                  const next = theme === "dark" ? "light" : "dark";
                  setTheme(next);
                  set("theme", next);
                }}
                className="w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium transition-all cursor-pointer bg-card border border-border hover:border-primary/40 hover:text-foreground text-muted-foreground"
              >
                {theme === "dark"
                  ? <><Sun className="w-4 h-4 shrink-0 text-yellow-400" />Switch to Light</>
                  : <><Moon className="w-4 h-4 shrink-0 text-blue-400" />Switch to Dark</>
                }
              </button>
            </div>

            {/* Reset button in sidebar */}
            <button
              id="reset-defaults-btn"
              onClick={handleReset}
              disabled={saving || loading}
              className="w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium transition-all cursor-pointer border border-border text-muted-foreground hover:border-destructive hover:text-destructive disabled:opacity-40"
            >
              <RotateCcw className="w-4 h-4 shrink-0" />
              Reset Defaults
            </button>

            {/* Factory Reset button in sidebar */}
            <button
              id="factory-reset-btn"
              onClick={() => setConfirmReset(true)}
              disabled={saving || loading || resetting}
              className="w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium transition-all cursor-pointer border border-red-500/30 text-red-400/80 hover:bg-red-500/10 hover:border-red-400 hover:text-red-300 disabled:opacity-40"
            >
              <Trash2 className="w-4 h-4 shrink-0" />
              Clear All Data
            </button>
          </div>

          {/* Panel */}
          <div className="flex-1 flex flex-col overflow-hidden">
            <div className="flex-1 bg-card border border-border rounded-xl p-6 overflow-y-auto">
              {loading ? (
                <div className="flex flex-col items-center justify-center h-40 gap-3 text-muted-foreground">
                  <Loader2 className="w-8 h-8 animate-spin text-primary" />
                  <span className="text-xs font-mono uppercase tracking-widest">
                    Loading configuration…
                  </span>
                </div>
              ) : (
                <ActivePanel s={settings} set={set} />
              )}
            </div>

            {/* Footer: toast + save button */}
            <div className="shrink-0 pt-4 flex items-center justify-between gap-4">
              {/* Toast */}
              <div className="flex-1">
                {toast?.type === "ok" && (
                  <span className="inline-flex items-center gap-2 text-xs font-mono text-emerald-400 uppercase tracking-widest">
                    <CheckCircle2 className="w-4 h-4" />
                    {toast.msg}
                  </span>
                )}
                {toast?.type === "err" && (
                  <span className="inline-flex items-center gap-2 text-xs font-mono text-destructive uppercase tracking-widest">
                    <XCircle className="w-4 h-4" />
                    {toast.msg}
                  </span>
                )}
              </div>

              {/* Save */}
              <button
                id="save-configuration-btn"
                onClick={handleSave}
                disabled={saving || loading}
                className="inline-flex items-center gap-2 bg-primary hover:bg-primary/90 text-primary-foreground px-6 py-2.5 rounded-lg text-sm font-bold font-mono uppercase tracking-wider transition-colors shadow-[0_0_15px_rgba(229,9,20,0.3)] cursor-pointer disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {saving ? (
                  <Loader2 className="w-4 h-4 animate-spin" />
                ) : (
                  <Save className="w-4 h-4" />
                )}
                {saving ? "Saving…" : "Save Configuration"}
              </button>
            </div>
          </div>
        </div>
      </div>
    </>
  );
}
