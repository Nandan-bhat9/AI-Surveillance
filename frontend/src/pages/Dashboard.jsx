import { useState, useEffect, useCallback, useMemo } from "react";
import { motion } from "framer-motion";
import { useLocation } from "wouter";
import { Camera, RefreshCw, AlertCircle } from "lucide-react";

import CameraCard from "../components/CameraCard";
import ThreatBadge from "../components/ThreatBadge";
import { getEvents, getLatestThreat, getCameras } from "../api/api";

const CIRCUMFERENCE = 2 * Math.PI * 52;
const POLL_INTERVAL_MS = 2000;

// Severity → score (0-100)
const SEVERITY_SCORE = {
  critical: 100,
  high: 75,
  medium: 45,
  low: 20,
  safe: 0,
};

// Severity → ring stroke color
const SEVERITY_RING_COLOR = {
  critical: "hsl(356 89% 47%)", // red
  high: "hsl(25 95% 53%)", // orange
  medium: "hsl(45 96% 51%)", // yellow
  low: "hsl(145 80% 42%)", // green
  safe: "hsl(145 80% 42%)", // green
};

const THREAT_COLOR = {
  critical: "text-red-400",
  high: "text-orange-400",
  medium: "text-yellow-400",
  safe: "text-green-400",
  low: "text-green-400",
};

const STATUS_DOT = {
  active: "bg-red-500 animate-pulse",
  investigating: "bg-yellow-400",
  resolved: "bg-green-500",
};

export default function Dashboard() {
  const [cameras, setCameras] = useState([]);
  const [events, setEvents] = useState([]);
  const [latestThreat, setLatestThreat] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [retryCount, setRetryCount] = useState(0);
  const [, navigate] = useLocation();

  const derivedThreatLevel = useMemo(() => {
    if (!latestThreat || !latestThreat.rawTimestamp) return "safe";
    const threatTime = new Date(
      latestThreat.rawTimestamp.includes("T")
        ? latestThreat.rawTimestamp
        : latestThreat.rawTimestamp.replace(" ", "T")
    ).getTime();
    const diff = Math.abs(Date.now() - threatTime) / 1000;
    if (diff <= 10) {
      return latestThreat.level ?? "safe";
    }
    return "safe";
  }, [latestThreat]);

  const score = useMemo(
    () => SEVERITY_SCORE[derivedThreatLevel] ?? 0,
    [derivedThreatLevel]
  );
  const offset = useMemo(
    () => CIRCUMFERENCE - (score / 100) * CIRCUMFERENCE,
    [score]
  );
  const ringColor = useMemo(
    () => SEVERITY_RING_COLOR[derivedThreatLevel] ?? SEVERITY_RING_COLOR.safe,
    [derivedThreatLevel]
  );

  const activeThreats = useMemo(() => {
    const nowMs = Date.now();

    const activeEvents = events
      .filter((evt) => {
        if (!evt.rawTimestamp) return false;
        const evtTime = new Date(
          evt.rawTimestamp.includes("T")
            ? evt.rawTimestamp
            : evt.rawTimestamp.replace(" ", "T")
        ).getTime();
        const diff = Math.abs(nowMs - evtTime) / 1000;
        return (
          diff <= 10 &&
          (evt.severity === "critical" || evt.severity === "high")
        );
      })
      .slice(0, 3)
      .map((evt) => ({
        id: evt.id,
        type: evt.threat,
        camera: evt.camera,
        time: evt.time,
        threatLevel: evt.severity,
        confidence: evt.confidence ?? 0,
      }));

    if (latestThreat && latestThreat.rawTimestamp) {
      const threatTime = new Date(
        latestThreat.rawTimestamp.includes("T")
          ? latestThreat.rawTimestamp
          : latestThreat.rawTimestamp.replace(" ", "T")
      ).getTime();
      const diff = Math.abs(nowMs - threatTime) / 1000;
      const isActive =
        diff <= 10 &&
        (latestThreat.level === "critical" || latestThreat.level === "high");

      if (
        isActive &&
        !activeEvents.find(
          (t) => String(t.time) === String(latestThreat.timestamp)
        )
      ) {
        activeEvents.unshift({
          id: "latest",
          type: latestThreat.object,
          camera: latestThreat.camera,
          time: latestThreat.timestamp,
          threatLevel: latestThreat.level,
          confidence: latestThreat.confidence ?? 0,
        });
      }
    }

    return activeEvents.slice(0, 3);
  }, [events, latestThreat]);

  const loadDashboard = useCallback(async () => {
    try {
      const [camerasData, eventsData, threatData] = await Promise.all([
        getCameras(),
        getEvents(),
        getLatestThreat(),
      ]);

      setCameras(camerasData);
      setEvents(eventsData);
      setLatestThreat(threatData);
      setError(null);
      setLoading(false);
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

  const onlineCount = useMemo(
    () => cameras.filter((c) => c.status === "online").length,
    [cameras]
  );
  const warningCount = useMemo(
    () => cameras.filter((c) => c.status === "warning").length,
    [cameras]
  );
  const offlineCount = useMemo(
    () => cameras.filter((c) => c.status === "offline").length,
    [cameras]
  );

  return (
    <motion.div
      initial={{ opacity: 0, y: 16 }}
      animate={{ opacity: 1, y: 0 }}
      className="flex h-full gap-6"
    >
      {error && (
        <div className="fixed top-20 right-6 z-50 flex items-center gap-3 bg-red-950/90 border border-red-500/50 text-red-300 px-4 py-3 rounded-xl text-sm font-mono shadow-lg">
          <AlertCircle className="w-4 h-4 shrink-0" />
          <span>{error}</span>
          <button
            onClick={handleRetry}
            className="ml-2 flex items-center gap-1 text-red-200 hover:text-white transition-colors cursor-pointer"
          >
            <RefreshCw className="w-3.5 h-3.5" />
            Retry
          </button>
        </div>
      )}

      {loading && (
        <div className="absolute inset-0 z-40 flex items-center justify-center bg-background/60 backdrop-blur-sm">
          <div className="flex flex-col items-center gap-3 text-muted-foreground">
            <RefreshCw className="w-8 h-8 animate-spin text-primary" />
            <span className="font-mono text-xs uppercase tracking-widest">
              Loading surveillance data…
            </span>
          </div>
        </div>
      )}

      {/* LEFT — Camera grid + timeline */}
      <div className="flex-[7] flex flex-col gap-6 min-w-0">
        <div className="flex items-center justify-between shrink-0">
          <h2 className="text-xl font-bold font-mono tracking-widest uppercase">
            Live Surveillance
          </h2>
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
        <div className="bg-card border border-border rounded-xl p-4 h-28 flex flex-col shrink-0">
          <h3 className="text-[11px] font-mono uppercase text-muted-foreground mb-3 tracking-widest">
            Event Timeline (Today)
          </h3>
          <div className="relative flex-1 flex items-center">
            <div className="absolute left-0 right-0 h-[1px] bg-border" />
            {[0, 4, 8, 12, 16, 20, 24].map((h) => (
              <div
                key={h}
                className="absolute flex flex-col items-center"
                style={{
                  left: `${(h / 24) * 100}%`,
                  transform: "translateX(-50%)",
                }}
              >
                <div className="w-[1px] h-2 bg-muted-foreground/40 mb-1" />
                <span className="text-[9px] font-mono text-muted-foreground">
                  {String(h).padStart(2, "0")}:00
                </span>
              </div>
            ))}
            {events.map((evt) => {
              const timeParts = (evt.time || "").split(":").map(Number);
              const h = timeParts[0] || 0;
              const m = timeParts[1] || 0;
              const pos = ((h + m / 60) / 24) * 100;
              const color =
                evt.severity === "critical"
                  ? "bg-red-500 shadow-[0_0_8px_rgba(255,59,48,0.9)]"
                  : evt.severity === "high"
                  ? "bg-orange-400"
                  : evt.severity === "medium"
                  ? "bg-yellow-400"
                  : "bg-green-500";
              return (
                <div
                  key={evt.id}
                  title={`${evt.time} — ${evt.threat}`}
                  className={`absolute w-1.5 h-4 rounded-full cursor-pointer hover:scale-150 transition-transform ${color}`}
                  style={{ left: `${pos}%`, transform: "translateX(-50%)" }}
                />
              );
            })}
          </div>
        </div>
      </div>

      {/* RIGHT — Threat Panels */}
      <div className="flex-[3] flex flex-col gap-5 min-w-0">
        <div className="bg-card border border-border rounded-xl p-6 flex flex-col items-center justify-center relative overflow-hidden shrink-0">
          <div
            className={`absolute inset-0 pointer-events-none ${
              derivedThreatLevel === "critical"
                ? "bg-gradient-to-b from-red-950/30 to-transparent"
                : derivedThreatLevel === "high"
                ? "bg-gradient-to-b from-orange-950/25 to-transparent"
                : derivedThreatLevel === "medium"
                ? "bg-gradient-to-b from-yellow-950/20 to-transparent"
                : "bg-gradient-to-b from-green-950/10 to-transparent"
            }`}
          />
          <h3 className="text-[11px] font-mono tracking-widest text-muted-foreground uppercase mb-5 z-10">
            System Threat Level
          </h3>
          <div className="relative w-32 h-32 flex items-center justify-center z-10">
            <svg className="absolute inset-0 w-full h-full -rotate-90">
              <circle
                cx="64"
                cy="64"
                r="52"
                className="stroke-muted/30"
                strokeWidth="8"
                fill="none"
              />
              <motion.circle
                cx="64"
                cy="64"
                r="52"
                stroke={ringColor}
                strokeWidth="8"
                fill="none"
                strokeLinecap="round"
                strokeDasharray={CIRCUMFERENCE}
                animate={{ strokeDashoffset: offset, stroke: ringColor }}
                transition={{ duration: 1.2, ease: "easeOut" }}
              />
            </svg>
            <div className="flex flex-col items-center">
              <span
                className={`text-2xl font-bold font-mono uppercase tracking-widest ${
                  THREAT_COLOR[derivedThreatLevel] ?? "text-muted-foreground"
                }`}
              >
                {derivedThreatLevel === "safe"
                  ? "SAFE"
                  : derivedThreatLevel.toUpperCase()}
              </span>
              {latestThreat && (
                <span className="text-[10px] font-mono text-muted-foreground mt-1">
                  CONF: {latestThreat.confidence}%
                </span>
              )}
            </div>
          </div>
        </div>

        {/* Active Threats */}
        <div
          className="bg-card border border-border rounded-xl flex flex-col overflow-hidden"
          style={{ maxHeight: "260px" }}
        >
          <div className="p-3 border-b border-border bg-muted/20 shrink-0">
            <h3 className="text-[11px] font-mono tracking-widest uppercase text-foreground">
              Active Threats
            </h3>
          </div>
          <div className="overflow-y-auto p-3 space-y-2">
            {activeThreats.length > 0 ? (
              activeThreats.map((threat) => (
                <div
                  key={threat.id}
                  className="p-3 bg-background border border-border rounded-lg relative overflow-hidden"
                >
                  {threat.threatLevel === "critical" && (
                    <div className="absolute left-0 top-0 bottom-0 w-1 bg-red-500" />
                  )}
                  {threat.threatLevel === "high" && (
                    <div className="absolute left-0 top-0 bottom-0 w-1 bg-orange-400" />
                  )}
                  <div className="flex justify-between items-start mb-1 pl-1">
                    <span className="font-bold text-sm truncate pr-2">
                      {threat.type}
                    </span>
                    <span className="text-[10px] font-mono text-muted-foreground shrink-0">
                      {threat.time}
                    </span>
                  </div>
                  <div className="flex items-center gap-2 mb-2 pl-1">
                    <Camera className="w-3 h-3 text-muted-foreground" />
                    <span className="text-xs text-muted-foreground">
                      {threat.camera}
                    </span>
                  </div>
                  <div className="flex justify-between items-center pl-1">
                    <ThreatBadge level={threat.threatLevel} />
                    <span className="text-[10px] font-mono text-muted-foreground">
                      CONF:{" "}
                      <span className="text-foreground">
                        {threat.confidence}%
                      </span>
                    </span>
                  </div>
                </div>
              ))
            ) : (
              <div className="text-center text-muted-foreground text-xs font-mono py-4 uppercase tracking-widest">
                No active threats
              </div>
            )}
          </div>
        </div>

        {/* Event Log */}
        <div className="bg-card border border-border rounded-xl flex flex-col flex-1 overflow-hidden">
          <div className="p-3 border-b border-border bg-muted/20 flex justify-between items-center shrink-0">
            <h3 className="text-[11px] font-mono tracking-widest uppercase text-foreground">
              Recent Events
            </h3>
            <button
              onClick={() => navigate("/events")}
              className="text-[11px] text-muted-foreground cursor-pointer hover:text-primary transition-colors bg-transparent border-none font-mono uppercase"
            >
              View All
            </button>
          </div>
          <div className="flex-1 overflow-y-auto">
            {events.slice(0, 10).map((evt) => (
              <div
                key={evt.id}
                className="flex items-center px-3 py-2.5 border-b border-border hover:bg-muted/30 transition-colors cursor-pointer"
              >
                <span className="font-mono text-[11px] text-muted-foreground w-14 shrink-0">
                  {evt.time}
                </span>
                <div className="flex-1 px-2 min-w-0">
                  <div className="font-medium text-sm text-foreground truncate">
                    {evt.threat}
                  </div>
                  <div className="text-[11px] text-muted-foreground truncate">
                    {evt.camera}
                  </div>
                </div>
                <div
                  className={`w-2 h-2 rounded-full shrink-0 ${
                    STATUS_DOT[evt.status] ?? "bg-zinc-500"
                  }`}
                />
              </div>
            ))}
            {events.length === 0 && !loading && (
              <div className="flex items-center justify-center h-20 text-muted-foreground text-xs font-mono uppercase tracking-widest">
                No events recorded
              </div>
            )}
          </div>
        </div>
      </div>
    </motion.div>
  );
}
