import { useState, useEffect, useCallback, useMemo } from "react";
import { motion } from "framer-motion";
import { useLocation } from "wouter";
import { Camera, RefreshCw, AlertCircle, LayoutDashboard, Zap, Image, ShieldAlert } from "lucide-react";

import CameraCard from "../components/CameraCard";
import ThreatBadge from "../components/ThreatBadge";
import SystemStatusPanel from "../components/SystemStatusPanel";
import AIPerformancePanel from "../components/AIPerformancePanel";
import ActivityFeed from "../components/ActivityFeed";

import { getEvents, getFilteredEvents, getLatestThreat, getCameras, getStorage } from "../api/api";

const CIRCUMFERENCE = 2 * Math.PI * 52;
const POLL_INTERVAL_MS = 2000;

const SEVERITY_SCORE = {
  critical: 100, high: 75, medium: 45, low: 20, safe: 0,
};
const SEVERITY_RING_COLOR = {
  critical: "hsl(356 89% 47%)",
  high:     "hsl(25 95% 53%)",
  medium:   "hsl(45 96% 51%)",
  low:      "hsl(145 80% 42%)",
  safe:     "hsl(145 80% 42%)",
};
const THREAT_COLOR = {
  critical: "text-red-400", high: "text-orange-400", medium: "text-yellow-400",
  safe: "text-green-400", low: "text-green-400",
};

function ClickableStatCard({ value, label, sublabel, onClick, accentClass = "text-primary", icon: Icon }) {
  return (
    <motion.button
      whileHover={{ scale: 1.03 }}
      whileTap={{ scale: 0.98 }}
      onClick={onClick}
      className="bg-card border border-border rounded-xl p-4 flex flex-col items-start gap-1 cursor-pointer hover:border-primary/40 transition-colors text-left w-full"
    >
      <div className="flex items-center justify-between w-full">
        <span className={`text-2xl font-bold font-mono ${accentClass}`}>{value}</span>
        {Icon && <Icon className={`w-5 h-5 ${accentClass} opacity-60`} />}
      </div>
      <span className="text-xs font-mono uppercase tracking-wider text-foreground">{label}</span>
      {sublabel && <span className="text-[10px] text-muted-foreground font-mono">{sublabel}</span>}
    </motion.button>
  );
}

export default function Dashboard() {
  const [cameras,      setCameras]      = useState([]);
  const [events,       setEvents]       = useState([]);
  const [latestThreat, setLatestThreat] = useState(null);
  const [storage,      setStorage]      = useState(null);
  const [loading,      setLoading]      = useState(true);
  const [error,        setError]        = useState(null);
  const [retryCount,   setRetryCount]   = useState(0);
  const [lastUpdated,  setLastUpdated]  = useState(null);
  const [, navigate] = useLocation();

  const derivedThreatLevel = useMemo(() => {
    if (!latestThreat || !latestThreat.rawTimestamp) return "safe";
    const threatTime = new Date(
      latestThreat.rawTimestamp.includes("T")
        ? latestThreat.rawTimestamp
        : latestThreat.rawTimestamp.replace(" ", "T")
    ).getTime();
    const diff = Math.abs(Date.now() - threatTime) / 1000;
    return diff <= 10 ? (latestThreat.level ?? "safe") : "safe";
  }, [latestThreat]);

  const score  = useMemo(() => SEVERITY_SCORE[derivedThreatLevel] ?? 0, [derivedThreatLevel]);
  const offset = useMemo(() => CIRCUMFERENCE - (score / 100) * CIRCUMFERENCE, [score]);
  const ringColor = useMemo(
    () => SEVERITY_RING_COLOR[derivedThreatLevel] ?? SEVERITY_RING_COLOR.safe,
    [derivedThreatLevel]
  );

  const criticalCount = useMemo(() => events.filter((e) => e.severity === "critical").length, [events]);
  const highCount     = useMemo(() => events.filter((e) => e.severity === "high").length, [events]);

  const loadDashboard = useCallback(async () => {
    try {
      const today = new Date().toISOString().slice(0, 10);
      const [camerasData, eventsRes, threatData, storageData] = await Promise.all([
        getCameras(),
        getFilteredEvents({ date_from: today, date_to: today, per_page: 500 }),
        getLatestThreat(),
        getStorage(),
      ]);
      setCameras(camerasData);
      setEvents(eventsRes.events ?? []);
      setLatestThreat(threatData);
      setStorage(storageData);
      setError(null);
      setLoading(false);
      setLastUpdated(new Date());
    } catch {
      setError("Failed to connect to backend. Retrying…");
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadDashboard();
    const id = setInterval(loadDashboard, POLL_INTERVAL_MS);
    return () => clearInterval(id);
  }, [loadDashboard, retryCount]);

  const handleRetry = useCallback(() => {
    setLoading(true);
    setError(null);
    setRetryCount((c) => c + 1);
  }, []);

  const onlineCount  = useMemo(() => cameras.filter((c) => c.status === "online").length, [cameras]);
  const warningCount = useMemo(() => cameras.filter((c) => c.status === "warning").length, [cameras]);
  const offlineCount = useMemo(() => cameras.filter((c) => c.status === "offline").length, [cameras]);

  const lastUpdatedStr = lastUpdated
    ? lastUpdated.toLocaleTimeString("en-US", { hour12: false })
    : null;

  return (
    <motion.div
      initial={{ opacity: 0, y: 16 }}
      animate={{ opacity: 1, y: 0 }}
      className="flex h-full gap-5"
    >
      {/* Error banner */}
      {error && (
        <div className="fixed top-20 right-6 z-50 flex items-center gap-3 bg-red-950/90 border border-red-500/50 text-red-300 px-4 py-3 rounded-xl text-sm font-mono shadow-lg">
          <AlertCircle className="w-4 h-4 shrink-0" />
          <span>{error}</span>
          <button
            onClick={handleRetry}
            className="ml-2 flex items-center gap-1 text-red-200 hover:text-white transition-colors cursor-pointer"
          >
            <RefreshCw className="w-3.5 h-3.5" /> Retry
          </button>
        </div>
      )}

      {/* Loading overlay */}
      {loading && (
        <div className="absolute inset-0 z-40 flex items-center justify-center bg-background/60 backdrop-blur-sm">
          <div className="flex flex-col items-center gap-3 text-muted-foreground">
            <RefreshCw className="w-8 h-8 animate-spin text-primary" />
            <span className="font-mono text-xs uppercase tracking-widest">Loading surveillance data…</span>
          </div>
        </div>
      )}

      {/* ── LEFT COLUMN — Camera grid + Timeline ── */}
      <div className="flex-[7] flex flex-col gap-5 min-w-0">
        {/* Stat cards row */}
        <div className="grid grid-cols-4 gap-3 shrink-0">
          <ClickableStatCard
            value={criticalCount}
            label="Critical Alerts"
            sublabel="Click to view"
            accentClass="text-red-400"
            icon={ShieldAlert}
            onClick={() => navigate("/events")}
          />
          <ClickableStatCard
            value={cameras.length}
            label="Total Cameras"
            sublabel={`${onlineCount} online`}
            accentClass="text-blue-400"
            icon={Camera}
            onClick={() => navigate("/cameras")}
          />
          <ClickableStatCard
            value={events.length}
            label="Events Today"
            sublabel={`${highCount} high severity`}
            accentClass="text-primary"
            icon={Zap}
            onClick={() => navigate("/events")}
          />
          <ClickableStatCard
            value={storage?.snapshot_count ?? "—"}
            label="Snapshots"
            sublabel={storage ? `${storage.used_mb} MB used` : ""}
            accentClass="text-green-400"
            icon={Image}
            onClick={() => navigate("/snapshots")}
          />
        </div>

        {/* Camera header */}
        <div className="flex items-center justify-between shrink-0">
          <div className="flex items-center gap-3">
            <h2 className="text-xl font-bold font-mono tracking-widest uppercase">Live Surveillance</h2>
            {lastUpdatedStr && (
              <span className="text-[10px] font-mono text-muted-foreground/60">· {lastUpdatedStr}</span>
            )}
          </div>
          <div className="flex gap-4 text-xs font-mono">
            <span className="flex items-center gap-1.5">
              <div className="w-2 h-2 rounded-full bg-green-500" />
              Online ({onlineCount})
            </span>
            <span className="flex items-center gap-1.5">
              <div className="w-2 h-2 rounded-full bg-yellow-400" />
              Warning ({warningCount})
            </span>
            <span className="flex items-center gap-1.5">
              <div className="w-2 h-2 rounded-full bg-red-500" />
              Offline ({offlineCount})
            </span>
          </div>
        </div>

        {/* Camera grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 flex-1">
          {cameras.slice(0, 6).map((cam) => (
            <CameraCard key={cam.id} camera={cam} />
          ))}
          {cameras.length === 0 && !loading && (
            <div className="col-span-3 flex items-center justify-center h-40 text-muted-foreground font-mono text-xs uppercase tracking-widest">
              No cameras available
            </div>
          )}
        </div>

        {/* Timeline */}
        <div className="bg-card border border-border rounded-xl p-4 shrink-0" style={{ height: '7rem' }}>
          <div className="flex items-center justify-between mb-2">
            <h3 className="text-[11px] font-mono uppercase text-muted-foreground tracking-widest">
              Event Timeline (Today)
            </h3>
            <span className="text-[10px] font-mono text-primary">{events.length} events</span>
          </div>
          <div className="relative" style={{ height: '3.5rem' }}>
            {/* Baseline */}
            <div className="absolute left-0 right-0 h-[1px] bg-border" style={{ top: '40%' }} />
            {/* Hour ticks */}
            {[0, 4, 8, 12, 16, 20, 24].map((h) => (
              <div
                key={h}
                className="absolute flex flex-col items-center"
                style={{ left: `${(h / 24) * 100}%`, transform: "translateX(-50%)", top: '40%' }}
              >
                <div className="w-[1px] h-2 bg-muted-foreground/40" />
                <span className="text-[9px] font-mono text-muted-foreground mt-0.5">
                  {String(h === 24 ? 0 : h).padStart(2, "0")}
                </span>
              </div>
            ))}
            {/* Event markers */}
            {events.map((evt) => {
              const parts = (evt.time || "").split(":").map(Number);
              const h = isNaN(parts[0]) ? 0 : parts[0];
              const m = isNaN(parts[1]) ? 0 : parts[1];
              const pos = Math.min(((h + m / 60) / 24) * 100, 99.5);
              const color =
                evt.severity === "critical"
                  ? "bg-red-500 shadow-[0_0_6px_rgba(255,59,48,0.9)]"
                  : evt.severity === "high"
                  ? "bg-orange-400"
                  : evt.severity === "medium"
                  ? "bg-yellow-400"
                  : "bg-green-500";
              return (
                <div
                  key={evt.id}
                  title={`${evt.time} — ${evt.threat} [${evt.camera}]`}
                  className={`absolute rounded-full cursor-pointer hover:scale-150 transition-transform ${color}`}
                  style={{
                    left: `${pos}%`,
                    top: 'calc(40% - 6px)',
                    width: '7px',
                    height: '14px',
                    transform: 'translateX(-50%)',
                  }}
                />
              );
            })}
          </div>
        </div>
      </div>

      {/* ── RIGHT COLUMN — Threat + Panels ── */}
      <div className="flex-[3] flex flex-col gap-4 min-w-0 overflow-y-auto">
        {/* Threat Ring */}
        <div className="bg-card border border-border rounded-xl p-5 flex flex-col items-center justify-center relative overflow-hidden shrink-0">
          <div
            className={`absolute inset-0 pointer-events-none ${
              derivedThreatLevel === "critical"
                ? "bg-gradient-to-b from-red-950/30 to-transparent"
                : derivedThreatLevel === "high"
                ? "bg-gradient-to-b from-orange-950/25 to-transparent"
                : "bg-gradient-to-b from-green-950/10 to-transparent"
            }`}
          />
          <h3 className="text-[11px] font-mono tracking-widest text-muted-foreground uppercase mb-4 z-10">
            System Threat Level
          </h3>
          <div className="relative w-28 h-28 flex items-center justify-center z-10">
            <svg className="absolute inset-0 w-full h-full -rotate-90">
              <circle cx="56" cy="56" r="52" className="stroke-muted/30" strokeWidth="8" fill="none" />
              <motion.circle
                cx="56" cy="56" r="52"
                stroke={ringColor} strokeWidth="8" fill="none"
                strokeLinecap="round"
                strokeDasharray={CIRCUMFERENCE}
                animate={{ strokeDashoffset: offset, stroke: ringColor }}
                transition={{ duration: 1.2, ease: "easeOut" }}
              />
            </svg>
            <div className="flex flex-col items-center">
              <span className={`text-xl font-bold font-mono uppercase tracking-widest ${THREAT_COLOR[derivedThreatLevel] ?? "text-muted-foreground"}`}>
                {derivedThreatLevel === "safe" ? "SAFE" : derivedThreatLevel.toUpperCase()}
              </span>
              {latestThreat && (
                <span className="text-[10px] font-mono text-muted-foreground mt-0.5">
                  {latestThreat.confidence}%
                </span>
              )}
            </div>
          </div>
        </div>

        {/* System Status Panel */}
        <SystemStatusPanel />

        {/* AI Performance Panel */}
        <AIPerformancePanel />

        {/* Activity Feed */}
        <div className="flex-1 min-h-[200px]">
          <ActivityFeed maxItems={10} />
        </div>
      </div>
    </motion.div>
  );
}
