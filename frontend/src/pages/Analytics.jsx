import { useState, useEffect, useCallback, useMemo } from "react";
import { motion } from "framer-motion";
import {
  Activity, ShieldAlert, RefreshCw, AlertCircle,
  Camera, Swords, Flame, Wind,
} from "lucide-react";
import { getStatistics, getCameras } from "../api/api";
import { useLocation } from "wouter";

const CLASS_META = {
  violence:        { label: "Violence",     bg: "bg-red-500",    text: "text-red-400"    },
  Handgun:         { label: "Handgun",      bg: "bg-orange-500", text: "text-orange-400" },
  "heavy-weapon":  { label: "Heavy Weapon", bg: "bg-amber-500",  text: "text-amber-400"  },
  fire:            { label: "Fire",         bg: "bg-orange-600", text: "text-orange-500" },
  smoke:           { label: "Smoke",        bg: "bg-yellow-500", text: "text-yellow-400" },
};
function getClassMeta(cls) {
  return CLASS_META[cls] ?? { label: cls, bg: "bg-blue-500", text: "text-blue-400" };
}

function StatCard({ label, value, sublabel, icon: Icon, accentColor, delay = 0, onClick }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 16 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.4, delay }}
      whileHover={{ scale: 1.02 }}
      onClick={onClick}
      className={`bg-card border border-border rounded-xl p-5 flex flex-col gap-2 ${onClick ? "cursor-pointer hover:border-primary/40" : ""} transition-colors`}
    >
      <div className="flex items-start justify-between">
        <div>
          <p className="text-[10px] font-mono uppercase tracking-widest text-muted-foreground">{label}</p>
          <p className={`text-3xl font-bold font-mono mt-1 ${accentColor}`}>{value}</p>
          {sublabel && <p className="text-[10px] font-mono text-muted-foreground mt-0.5">{sublabel}</p>}
        </div>
        {Icon && (
          <div className="p-2 rounded-lg bg-muted/30">
            <Icon className={`w-5 h-5 ${accentColor}`} />
          </div>
        )}
      </div>
    </motion.div>
  );
}

function ThreatsByHourChart({ hourly, hourlyViolence }) {
  const buckets = useMemo(() => {
    return [0, 4, 8, 12, 16, 20].map((start) => ({
      hour: String(start).padStart(2, "0") + ":00",
      total: (hourly ?? []).filter((d) => d.hour >= start && d.hour < start + 4).reduce((s, d) => s + d.count, 0),
      violence: (hourlyViolence ?? []).filter((d) => d.hour >= start && d.hour < start + 4).reduce((s, d) => s + d.count, 0),
    }));
  }, [hourly, hourlyViolence]);

  const maxVal = Math.max(...buckets.map((d) => d.total), 1);
  const CHART_H = 168;

  return (
    <div className="lg:col-span-2 bg-card border border-border rounded-xl p-6 flex flex-col">
      <div className="flex items-center justify-between mb-1">
        <h3 className="text-sm font-mono uppercase tracking-widest text-foreground">Threats by Time Block</h3>
        <div className="flex items-center gap-4 text-[10px] font-mono text-muted-foreground">
          <span className="flex items-center gap-1.5"><span className="inline-block w-2.5 h-2.5 rounded-sm bg-primary/50" /> All</span>
          <span className="flex items-center gap-1.5"><span className="inline-block w-2.5 h-2.5 rounded-sm bg-red-500/70" /> Violence</span>
        </div>
      </div>
      <p className="text-[10px] font-mono text-muted-foreground mb-5">Today&apos;s detections in 4-hour blocks</p>
      <div className="relative h-48">
        <div className="absolute left-0 top-0 bottom-6 w-8 flex flex-col justify-between text-[10px] text-muted-foreground font-mono pointer-events-none">
          <span>{maxVal}</span><span>{Math.round(maxVal / 2)}</span><span>0</span>
        </div>
        <div className="absolute left-10 right-0 top-0 bottom-6 flex flex-col justify-between pointer-events-none">
          <div className="w-full h-px bg-border opacity-50" />
          <div className="w-full h-px bg-border opacity-30" />
          <div className="w-full h-px bg-border" />
        </div>
        <div className="absolute left-10 right-0 top-0 bottom-6 flex items-end justify-around">
          {buckets.map((d, i) => {
            const totalH    = Math.max(Math.round((d.total / maxVal) * (CHART_H - 24)), d.total > 0 ? 6 : 0);
            const violenceH = Math.max(Math.round((d.violence / maxVal) * (CHART_H - 24)), d.violence > 0 ? 4 : 0);
            return (
              <div key={i} className="relative flex items-end group" style={{ width: "13%", height: CHART_H - 24 }}>
                <motion.div
                  initial={{ height: 0 }}
                  animate={{ height: totalH }}
                  transition={{ duration: 0.75, delay: i * 0.08, ease: "easeOut" }}
                  className="absolute bottom-0 inset-x-0 bg-primary/25 border border-primary/40 rounded-t-sm group-hover:bg-primary/45 transition-colors"
                >
                  <div className="absolute -top-7 left-1/2 -translate-x-1/2 bg-foreground text-background text-[10px] font-bold px-2 py-0.5 rounded opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap z-20 pointer-events-none">
                    {d.total} total
                  </div>
                </motion.div>
                {d.violence > 0 && (
                  <motion.div
                    initial={{ height: 0 }}
                    animate={{ height: violenceH }}
                    transition={{ duration: 0.75, delay: i * 0.08 + 0.18, ease: "easeOut" }}
                    className="absolute bottom-0 right-0 w-1/2 bg-red-500/65 border border-red-400/60 rounded-t-sm"
                  >
                    <div className="absolute -top-7 right-0 bg-red-950 border border-red-500/40 text-red-200 text-[10px] font-bold px-2 py-0.5 rounded opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap z-20 pointer-events-none">
                      {d.violence} violence
                    </div>
                  </motion.div>
                )}
              </div>
            );
          })}
        </div>
        <div className="absolute left-10 right-0 bottom-0 flex justify-around">
          {buckets.map((d, i) => (
            <div key={i} style={{ width: "13%" }} className="flex justify-center">
              <span className="text-[10px] font-mono text-muted-foreground">{d.hour}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

function ViolenceTimeline({ hourlyViolence, violenceToday }) {
  const buckets = useMemo(() => {
    return [0, 4, 8, 12, 16, 20].map((start) => ({
      hour: String(start).padStart(2, "0"),
      val: (hourlyViolence ?? []).filter((d) => d.hour >= start && d.hour < start + 4).reduce((s, d) => s + d.count, 0),
    }));
  }, [hourlyViolence]);
  const maxVal = Math.max(...buckets.map((d) => d.val), 1);
  const hasData = buckets.some((d) => d.val > 0);
  return (
    <div className="bg-card border border-red-500/25 rounded-xl p-5 flex flex-col relative overflow-hidden">
      <div className="absolute inset-0 bg-gradient-to-br from-red-950/25 to-transparent pointer-events-none rounded-xl" />
      <div className="flex items-center justify-between mb-1 relative">
        <div className="flex items-center gap-2">
          <Swords className="w-4 h-4 text-red-400" />
          <h3 className="text-sm font-mono uppercase tracking-widest text-red-300">Violence Today</h3>
        </div>
        <span className="text-2xl font-bold font-mono text-red-400">{violenceToday}</span>
      </div>
      <p className="text-[10px] font-mono text-muted-foreground mb-3 relative">Fight/assault detections by block</p>
      {!hasData ? (
        <div className="flex items-center justify-center py-5 text-[10px] font-mono text-muted-foreground/40 uppercase tracking-widest">No violence detected today</div>
      ) : (
        <div className="flex items-end gap-1.5 relative" style={{ height: 52 }}>
          {buckets.map((d, i) => {
            const h = Math.max(Math.round((d.val / maxVal) * 52), d.val > 0 ? 5 : 0);
            return (
              <div key={i} className="flex flex-col items-center flex-1 group" style={{ height: 52, justifyContent: "flex-end" }}>
                <motion.div
                  initial={{ height: 0 }}
                  animate={{ height: h }}
                  transition={{ duration: 0.6, delay: i * 0.08, ease: "easeOut" }}
                  className="w-full bg-red-500/60 border border-red-400/50 rounded-t-sm relative group-hover:bg-red-400/80 transition-colors"
                >
                  {d.val > 0 && (
                    <div className="absolute -top-6 left-1/2 -translate-x-1/2 bg-red-950 border border-red-500/40 text-red-200 text-[9px] font-bold px-1.5 py-0.5 rounded opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap z-20 pointer-events-none">
                      {d.val}
                    </div>
                  )}
                </motion.div>
              </div>
            );
          })}
        </div>
      )}
      {hasData && (
        <div className="flex justify-around mt-1 relative">
          {buckets.map((d, i) => (<span key={i} className="text-[9px] font-mono text-muted-foreground/50 flex-1 text-center">{d.hour}</span>))}
        </div>
      )}
    </div>
  );
}

function ClassBreakdown({ classes }) {
  const total  = useMemo(() => Object.values(classes).reduce((s, v) => s + v, 0) || 1, [classes]);
  const sorted = useMemo(() => Object.entries(classes).sort((a, b) => b[1] - a[1]).slice(0, 8), [classes]);
  const maxCount = sorted[0]?.[1] ?? 1;
  return (
    <div className="bg-card border border-border rounded-xl p-5 flex flex-col">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-sm font-mono uppercase tracking-widest text-foreground">Detection Breakdown</h3>
        <span className="text-[10px] font-mono text-muted-foreground">{total} total events</span>
      </div>
      <div className="space-y-2.5">
        {sorted.map(([cls, count], i) => {
          const meta       = getClassMeta(cls);
          const pct        = Math.round((count / total) * 100);
          const barW       = Math.round((count / maxCount) * 100);
          const isViolence = cls === "violence";
          return (
            <motion.div
              key={cls}
              initial={{ opacity: 0, x: -8 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: i * 0.05 }}
              className={`rounded-lg px-3 py-2 ${isViolence ? "bg-red-950/30 border border-red-500/20" : "bg-muted/10"}`}
            >
              <div className="flex items-center justify-between mb-1.5">
                <div className="flex items-center gap-2">
                  {isViolence && (
                    <span className="text-[9px] font-mono font-bold text-red-400 bg-red-950 border border-red-500/30 px-1.5 py-0.5 rounded uppercase tracking-wider">AI</span>
                  )}
                  <span className={`text-xs font-mono font-medium ${isViolence ? "text-red-300" : "text-foreground"}`}>{meta.label}</span>
                </div>
                <div className="flex items-center gap-3">
                  <span className="text-[10px] font-mono text-muted-foreground">{pct}%</span>
                  <span className={`text-xs font-mono font-bold ${meta.text}`}>{count}</span>
                </div>
              </div>
              <div className="h-1.5 bg-muted/40 rounded-full overflow-hidden">
                <motion.div
                  initial={{ width: 0 }}
                  animate={{ width: `${barW}%` }}
                  transition={{ duration: 0.7, delay: i * 0.05 + 0.1, ease: "easeOut" }}
                  className={`h-full rounded-full ${meta.bg} ${isViolence ? "shadow-[0_0_8px_rgba(239,68,68,0.45)]" : ""}`}
                />
              </div>
            </motion.div>
          );
        })}
      </div>
    </div>
  );
}

function CameraActivity({ cameraActivity }) {
  if (!cameraActivity?.length) return null;
  const maxPct = Math.max(...cameraActivity.map((c) => c.pct), 1);
  return (
    <div className="bg-card border border-border rounded-xl p-5 flex flex-col">
      <div className="flex items-center gap-2 mb-4">
        <Camera className="w-4 h-4 text-muted-foreground" />
        <h3 className="text-sm font-mono uppercase tracking-widest text-foreground">Camera Activity</h3>
      </div>
      <div className="space-y-2.5">
        {cameraActivity.slice(0, 6).map((cam, i) => (
          <motion.div key={cam.name} initial={{ opacity: 0, x: -8 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: i * 0.06 }}>
            <div className="flex justify-between items-center mb-1">
              <span className="text-xs font-mono text-foreground truncate pr-2 max-w-[60%]">{cam.name}</span>
              <span className="text-[10px] font-mono text-muted-foreground shrink-0">{cam.count} · {cam.pct}%</span>
            </div>
            <div className="h-1.5 bg-muted/40 rounded-full overflow-hidden">
              <motion.div
                initial={{ width: 0 }}
                animate={{ width: `${(cam.pct / maxPct) * 100}%` }}
                transition={{ duration: 0.6, delay: i * 0.06 + 0.1, ease: "easeOut" }}
                className="h-full bg-primary/60 rounded-full"
              />
            </div>
          </motion.div>
        ))}
      </div>
    </div>
  );
}

export default function Analytics() {
  const [statsData,   setStatsData]   = useState(null);
  const [camerasData, setCamerasData] = useState([]);
  const [loading,     setLoading]     = useState(true);
  const [error,       setError]       = useState(null);
  const [lastUpdated, setLastUpdated] = useState(null);
  const [, navigate]                  = useLocation();

  const loadAnalytics = useCallback(async () => {
    setLoading(true);
    try {
      const [stats, cameras] = await Promise.all([getStatistics(), getCameras()]);
      setStatsData(stats);
      setCamerasData(cameras);
      setError(null);
      setLastUpdated(new Date());
    } catch {
      setError("Failed to load analytics data from backend.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { loadAnalytics(); }, [loadAnalytics]);
  useEffect(() => {
    const id = setInterval(loadAnalytics, 30_000);
    return () => clearInterval(id);
  }, [loadAnalytics]);

  const statCards = useMemo(() => {
    if (!statsData) return [];
    const onlineCount = camerasData.filter((c) => c.status === "online").length;
    return [
      { label: "Total Events",    value: (statsData.total_events ?? 0).toLocaleString(), sublabel: "All-time detections",   icon: Activity,    accentColor: "text-primary",      delay: 0    },
      { label: "Active Cameras",  value: `${onlineCount} / ${camerasData.length}`,        sublabel: onlineCount === camerasData.length ? "All cameras online" : `${camerasData.length - onlineCount} offline`, icon: Camera, accentColor: onlineCount === camerasData.length ? "text-green-400" : "text-yellow-400", delay: 0.08 },
      { label: "Critical Threats",value: String(statsData.critical ?? 0),                sublabel: "Weapons & fire",        icon: ShieldAlert, accentColor: "text-orange-400",   delay: 0.16 },
      { label: "Violence Alerts", value: String(statsData.violence ?? 0),                sublabel: `${statsData.violence_today ?? 0} today`, icon: Swords, accentColor: "text-red-400", delay: 0.24, onClick: () => navigate("/events?filter=high") },
    ];
  }, [statsData, camerasData, navigate]);

  const lastUpdatedStr = lastUpdated
    ? lastUpdated.toLocaleTimeString("en-US", { hour12: false, hour: "2-digit", minute: "2-digit" })
    : null;

  return (
    <div className="flex flex-col h-full gap-6">
      <div className="shrink-0 flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold font-mono tracking-widest uppercase">System Analytics</h1>
          <p className="text-muted-foreground text-xs mt-1 font-mono">
            Real-time metrics and historical threat analysis
            {lastUpdatedStr && <span className="ml-2 text-muted-foreground/50">· Updated {lastUpdatedStr}</span>}
          </p>
        </div>
        <button onClick={loadAnalytics} className="p-2 bg-card border border-border rounded-lg hover:text-primary transition-colors text-muted-foreground cursor-pointer" title="Refresh analytics">
          <RefreshCw className={`w-5 h-5 ${loading ? "animate-spin" : ""}`} />
        </button>
      </div>

      {error && (
        <div className="flex items-center gap-3 bg-red-950/60 border border-red-500/40 text-red-300 px-4 py-3 rounded-xl text-sm font-mono shrink-0">
          <AlertCircle className="w-4 h-4 shrink-0" />
          <span className="flex-1">{error}</span>
          <button onClick={loadAnalytics} className="flex items-center gap-1 text-red-200 hover:text-white text-xs cursor-pointer"><RefreshCw className="w-3 h-3" /> Retry</button>
        </div>
      )}

      {loading && !statsData && (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5 shrink-0 animate-pulse">
          {[...Array(4)].map((_, i) => <div key={i} className="bg-card border border-border rounded-xl h-28" />)}
        </div>
      )}

      {statsData && (
        <>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5 shrink-0">
            {statCards.map((s) => <StatCard key={s.label} {...s} />)}
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            <ThreatsByHourChart hourly={statsData.hourly} hourlyViolence={statsData.hourly_violence} />
            <div className="flex flex-col gap-5">
              <ViolenceTimeline hourlyViolence={statsData.hourly_violence} violenceToday={statsData.violence_today ?? 0} />
              {statsData.camera_activity?.length > 0 && <CameraActivity cameraActivity={statsData.camera_activity} />}
            </div>
          </div>

          {statsData.classes && Object.keys(statsData.classes).length > 0 && (
            <ClassBreakdown classes={statsData.classes} />
          )}
        </>
      )}
    </div>
  );
}
