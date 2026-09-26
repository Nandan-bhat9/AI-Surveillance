import { useState, useEffect, useCallback, useMemo } from "react";
import { motion } from "framer-motion";
import { useLocation } from "wouter";
import {
  Camera, RefreshCw, AlertCircle, Zap, Image, ShieldAlert,
  Maximize2,
} from "lucide-react";

import CameraCard from "../components/CameraCard";
import ThreatBadge from "../components/ThreatBadge";
import SystemStatusPanel from "../components/SystemStatusPanel";
import AIPerformancePanel from "../components/AIPerformancePanel";

import { getFilteredEvents, getLatestThreat, getCameras, getStorage } from "../api/api";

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

// Grid layout options
const GRID_OPTIONS = [
  { label: "2×2", cols: "grid-cols-2" },
  { label: "3×2", cols: "grid-cols-3" },
  { label: "4×3", cols: "grid-cols-4" },
];

export default function Dashboard() {
  const [cameras,      setCameras]      = useState([]);
  const [events,       setEvents]       = useState([]);
  const [latestThreat, setLatestThreat] = useState(null);
  const [storage,      setStorage]      = useState(null);
  const [loading,      setLoading]      = useState(true);
  const [error,        setError]        = useState(null);
  const [retryCount,   setRetryCount]   = useState(0);
  const [lastUpdated,  setLastUpdated]  = useState(null);
  const [gridOption,   setGridOption]   = useState(1); // index into GRID_OPTIONS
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

  const score    = useMemo(() => SEVERITY_SCORE[derivedThreatLevel] ?? 0, [derivedThreatLevel]);
  const offset   = useMemo(() => CIRCUMFERENCE - (score / 100) * CIRCUMFERENCE, [score]);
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

  const maxCams = gridOption === 0 ? 4 : gridOption === 1 ? 6 : 12;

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

      {/* ── LEFT COLUMN — Camera grid ── */}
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
          <div className="flex items-center gap-4">
            {/* Status legend */}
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
            {/* Grid layout switcher */}
            <div className="flex items-center gap-1 bg-muted/30 rounded-lg p-1 border border-border">
              <Maximize2 className="w-3.5 h-3.5 text-muted-foreground mr-1" />
              {GRID_OPTIONS.map((opt, i) => (
                <button
                  key={opt.label}
                  onClick={() => setGridOption(i)}
                  className={`px-2 py-1 rounded text-[10px] font-mono uppercase tracking-wider transition-all cursor-pointer ${
                    gridOption === i
                      ? "bg-primary text-primary-foreground shadow-sm"
                      : "text-muted-foreground hover:text-foreground"
                  }`}
                >
                  {opt.label}
                </button>
              ))}
            </div>
          </div>
        </div>

        {/* Camera grid — takes all available height */}
        <div className={`grid ${GRID_OPTIONS[gridOption].cols} gap-4 flex-1 overflow-y-auto`}>
          {cameras.slice(0, maxCams).map((cam) => (
            <CameraCard key={cam.id} camera={cam} />
          ))}
          {cameras.length === 0 && !loading && (
            <div className="col-span-3 flex items-center justify-center h-40 text-muted-foreground font-mono text-xs uppercase tracking-widest">
              No cameras available
            </div>
          )}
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

        {/* Live event count summary — replaces ActivityFeed */}
        <div className="bg-card border border-border rounded-xl p-4 shrink-0">
          <h3 className="text-[11px] font-mono tracking-widest text-muted-foreground uppercase mb-3">
            Today's Summary
          </h3>
          <div className="grid grid-cols-2 gap-2">
            {[
              { label: "Critical", count: events.filter(e => e.severity === "critical").length, color: "text-red-400 bg-red-500/10 border-red-500/20" },
              { label: "High",     count: events.filter(e => e.severity === "high").length,     color: "text-orange-400 bg-orange-500/10 border-orange-500/20" },
              { label: "Medium",   count: events.filter(e => e.severity === "medium").length,   color: "text-yellow-400 bg-yellow-500/10 border-yellow-500/20" },
              { label: "Low",      count: events.filter(e => e.severity === "low").length,      color: "text-green-400 bg-green-500/10 border-green-500/20" },
            ].map(({ label, count, color }) => (
              <div key={label} className={`rounded-lg border p-2.5 flex flex-col gap-0.5 ${color}`}>
                <span className="text-lg font-bold font-mono">{count}</span>
                <span className="text-[10px] font-mono uppercase tracking-wider opacity-80">{label}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </motion.div>
  );
}
