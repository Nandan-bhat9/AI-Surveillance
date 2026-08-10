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
} from "lucide-react";
import { getSettings, updateSettings, resetSettings, factoryReset } from "../api/api";

// ─── Tabs ────────────────────────────────────────────────────────────────────
const TABS = [
  { id: "detection",     label: "Detection",      icon: SlidersHorizontal },
  { id: "system",        label: "System",          icon: SettingsIcon },
  { id: "notifications", label: "Notifications",   icon: Bell },
  { id: "display",       label: "Display",          icon: Monitor },
];

// ─── Helpers ─────────────────────────────────────────────────────────────────
function Toggle({ checked, onChange }) {
  return (
    <label className="relative inline-flex items-center cursor-pointer">
      <input
        type="checkbox"
        checked={checked}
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
  return "bg-background border border-border rounded-md px-3 py-2 text-sm text-foreground focus:border-primary focus:outline-none transition-all w-44";
}

// ─── Tab panels ──────────────────────────────────────────────────────────────
function DetectionTab({ s, set }) {
  const pct = Math.round((s.confidence_threshold ?? 0.6) * 100);
  return (
    <div>
      <SectionHeading>AI Detection</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow
          label="Confidence Threshold"
          hint={`Only detections ≥ ${pct}% confidence are recorded`}
        >
          <div className="flex items-center gap-3 w-44">
            <input
              type="range"
              min="0.10"
              max="0.99"
              step="0.01"
              value={s.confidence_threshold ?? 0.6}
              onChange={(e) => set("confidence_threshold", parseFloat(e.target.value))}
              className="flex-1 accent-primary h-1.5"
            />
            <span className="text-sm font-mono text-primary w-10 text-right">
              {pct}%
            </span>
          </div>
        </FieldRow>

        <FieldRow
          label="Compute Mode"
          hint="Where to run the neural network inference"
        >
          <select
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
                onClick={() => set("snapshot_cleanup_days", String(d))}
                className={`flex-1 px-2 py-2 rounded-lg text-xs font-mono uppercase tracking-wider border transition-all cursor-pointer ${
                  String(s.snapshot_cleanup_days ?? "90") === String(d)
                    ? "bg-primary text-primary-foreground border-primary"
                    : "bg-background text-muted-foreground border-border hover:border-primary/50"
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

function SystemTab({ s, set }) {
  return (
    <div>
      <SectionHeading>Facility</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow label="Facility Name" hint="Displayed in headers and exports">
          <input
            type="text"
            value={s.facility_name ?? ""}
            onChange={(e) => set("facility_name", e.target.value)}
            className={inputCls()}
            maxLength={64}
          />
        </FieldRow>

        <FieldRow
          label="Data Retention Period"
          hint="Detection events older than this are purged"
        >
          <div className="flex items-center gap-2 w-44">
            <input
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
            checked={Boolean(s.notifications_enabled)}
            onChange={(v) => set("notifications_enabled", v)}
          />
        </FieldRow>

        <FieldRow
          label="Critical Alert Audio"
          hint="Play an alert sound when threat level is CRITICAL"
        >
          <Toggle
            checked={Boolean(s.audio_alerts_enabled ?? true)}
            onChange={(v) => set("audio_alerts_enabled", v)}
          />
        </FieldRow>

        <FieldRow
          label="Auto-Resolve Low Confidence Alerts"
          hint="Automatically close alerts with confidence < 40%"
        >
          <Toggle
            checked={Boolean(s.auto_resolve_low_confidence ?? true)}
            onChange={(v) => set("auto_resolve_low_confidence", v)}
          />
        </FieldRow>
      </div>
    </div>
  );
}

function DisplayTab({ s, set }) {
  return (
    <div>
      <SectionHeading>Appearance</SectionHeading>
      <div className="bg-background border border-border rounded-xl p-4 space-y-0">
        <FieldRow label="Theme" hint="UI color scheme preference">
          <div className="flex gap-2 w-44">
            {["dark", "light"].map((t) => (
              <button
                key={t}
                onClick={() => set("theme", t)}
                className={`flex-1 px-3 py-2 rounded-lg text-xs font-mono uppercase tracking-wider border transition-all cursor-pointer ${
                  s.theme === t
                    ? "bg-primary text-primary-foreground border-primary shadow-[0_0_12px_rgba(229,9,20,0.35)]"
                    : "bg-background text-muted-foreground border-border hover:border-primary/50"
                }`}
              >
                {t}
              </button>
            ))}
          </div>
        </FieldRow>
      </div>
    </div>
  );
}

// ─── Main Page ───────────────────────────────────────────────────────────────
export default function Settings() {
  const [activeTab, setActiveTab] = useState("detection");
  const [settings,  setSettingsState] = useState({});
  const [loading,   setLoading]   = useState(true);
  const [saving,    setSaving]    = useState(false);
  const [toast,     setToast]     = useState(null); // {type: 'ok'|'err', msg}

  // ── Load settings on mount ──────────────────────────────────────────────
  const loadSettings = useCallback(async () => {
    try {
      setLoading(true);
      const data = await getSettings();
      setSettingsState(data);
    } catch {
      showToast("err", "Failed to load settings from server.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { loadSettings(); }, [loadSettings]);

  // ── Toast helper ────────────────────────────────────────────────────────
  function showToast(type, msg) {
    setToast({ type, msg });
    setTimeout(() => setToast(null), 3000);
  }

  // ── Update a single key in local state ─────────────────────────────────
  function set(key, value) {
    setSettingsState((prev) => ({ ...prev, [key]: value }));
  }

  // ── Save ────────────────────────────────────────────────────────────────
  async function handleSave() {
    try {
      setSaving(true);
      await updateSettings(settings);
      showToast("ok", "Configuration saved successfully.");
    } catch (err) {
      const msg = err?.response?.data?.error ?? "Save failed. Check the backend.";
      showToast("err", msg);
    } finally {
      setSaving(false);
    }
  }

  // ── Reset ───────────────────────────────────────────────────────────────
  async function handleReset() {
    if (!confirm("Reset ALL settings to factory defaults?")) return;
    try {
      setSaving(true);
      const defaults = await resetSettings();
      setSettingsState(defaults);
      showToast("ok", "Settings reset to defaults.");
    } catch {
      showToast("err", "Reset failed.");
    } finally {
      setSaving(false);
    }
  }

  // ── Factory Reset ───────────────────────────────────────────────────────────
  const [confirmReset, setConfirmReset] = useState(false);
  const [resetting, setResetting] = useState(false);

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
      showToast("err", "Factory reset failed.");
    } finally {
      setResetting(false);
    }
  }

  // ── Render ───────────────────────────────────────────────────────────────
  const ActivePanel =
    activeTab === "detection"     ? DetectionTab :
    activeTab === "system"        ? SystemTab     :
    activeTab === "notifications" ? NotificationsTab :
                                    DisplayTab;

  return (
    <>
      {/* ── Factory Reset Confirmation Modal ── */}
      {confirmReset && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
          {/* Backdrop */}
          <div
            className="absolute inset-0 bg-black/70 backdrop-blur-sm"
            onClick={() => !resetting && setConfirmReset(false)}
          />
          {/* Dialog */}
          <div className="relative z-10 bg-card border border-red-500/40 rounded-2xl p-6 w-full max-w-md shadow-[0_0_40px_rgba(239,68,68,0.2)]">
            {/* Icon + title */}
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

            {/* Warning body */}
            <div className="bg-red-950/30 border border-red-500/20 rounded-xl p-4 mb-6 space-y-2">
              <p className="text-sm text-red-300 font-medium">The following will be permanently deleted:</p>
              <ul className="text-xs text-red-200/80 space-y-1 list-none">
                <li className="flex items-center gap-2"><span className="w-1.5 h-1.5 rounded-full bg-red-400 shrink-0" />All detection events &amp; logs</li>
                <li className="flex items-center gap-2"><span className="w-1.5 h-1.5 rounded-full bg-red-400 shrink-0" />All snapshot image files on disk</li>
                <li className="flex items-center gap-2"><span className="w-1.5 h-1.5 rounded-full bg-red-400 shrink-0" />All notifications</li>
              </ul>
              <p className="text-xs text-muted-foreground pt-1">Cameras and settings are <span className="text-emerald-400 font-medium">kept</span>.</p>
            </div>

            {/* Actions */}
            <div className="flex gap-3">
              <button
                onClick={() => setConfirmReset(false)}
                disabled={resetting}
                className="flex-1 px-4 py-2.5 rounded-lg border border-border text-sm font-medium text-muted-foreground hover:text-foreground hover:border-foreground/30 transition-colors cursor-pointer disabled:opacity-40"
              >
                Cancel
              </button>
              <button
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

          {/* Reset button in sidebar */}
          <button
            onClick={handleReset}
            disabled={saving || loading}
            className="w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium transition-all cursor-pointer mt-4 border border-border text-muted-foreground hover:border-destructive hover:text-destructive disabled:opacity-40"
          >
            <RotateCcw className="w-4 h-4 shrink-0" />
            Reset Defaults
          </button>

          {/* Factory Reset button in sidebar */}
          <button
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
                <span className="inline-flex items-center gap-2 text-xs font-mono text-emerald-400 uppercase tracking-widest animate-pulse">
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
