import { useState, useEffect, useCallback, useMemo } from "react";
import { motion } from "framer-motion";
import {
  BarChart3,
  Activity,
  Target,
  ShieldAlert,
  RefreshCw,
  AlertCircle,
} from "lucide-react";
import StatCard from "../components/StatCard";
import { getStatistics, getCameras } from "../api/api";

export default function Analytics() {
  const [statsData, setStatsData]   = useState(null);
  const [camerasData, setCamerasData] = useState([]);
  const [loading, setLoading]       = useState(true);
  const [error, setError]           = useState(null);

  const loadAnalytics = useCallback(async () => {
    setLoading(true);
    try {
      const [stats, cameras] = await Promise.all([
        getStatistics(),
        getCameras(),
      ]);
      setStatsData(stats);
      setCamerasData(cameras);
      setError(null);
    } catch {
      setError("Failed to load analytics data from backend.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadAnalytics();
  }, [loadAnalytics]);

  // ── Top stat cards ──────────────────────────────────────────────────────────
  const stats = useMemo(() => {
    if (!statsData) return [];
    const totalEvents     = statsData.total_events ?? 0;
    const onlineCount     = camerasData.filter((c) => c.status === "online").length;
    const totalCameras    = camerasData.length;
    const threatsDetected = (statsData.critical ?? 0) + (statsData.high ?? 0);
    const resolved =
      totalEvents > 0
        ? Math.round(((totalEvents - threatsDetected) / totalEvents) * 100 * 10) / 10
        : 100;

    return [
      { label: "Total Events", value: totalEvents.toLocaleString(), icon: Activity, color: "text-primary", delay: 0 },
      { label: "Active Cameras", value: `${onlineCount} / ${totalCameras}`, icon: BarChart3, color: "text-green-400", delay: 0.1 },
      { label: "Threats Detected", value: String(threatsDetected), icon: ShieldAlert, color: "text-red-400", delay: 0.2 },
      { label: "Resolution Rate", value: `${resolved}%`, icon: Target, color: "text-yellow-400", delay: 0.3 },
    ];
  }, [statsData, camerasData]);

  // ── Threats by Hour ─────────────────────────────────────────────────────────
  // Uses the hourly array from statistics (today's events, full 24h breakdown)
  const { hourly, maxVal } = useMemo(() => {
    // statsData.hourly = [{ hour: 0, count: N }, ...]
    const raw = statsData?.hourly ?? [];

    // Group into 4-hour buckets for a cleaner bar chart (6 bars)
    const buckets = [0, 4, 8, 12, 16, 20].map((start) => ({
      hour: `${String(start).padStart(2, "0")}:00`,
      val: raw
        .filter((d) => d.hour >= start && d.hour < start + 4)
        .reduce((sum, d) => sum + d.count, 0),
    }));

    const maxValComputed = Math.max(...buckets.map((d) => d.val), 1);
    return { hourly: buckets, maxVal: maxValComputed };
  }, [statsData]);

  // ── Camera Activity Score ───────────────────────────────────────────────────
  // Uses camera_activity from statistics (already computed from ALL events)
  // Merges with current camera list so every registered camera appears
  const camActivity = useMemo(() => {
    // Build a count map from all events (keyed by camera name)
    const countMap = {};
    (statsData?.camera_activity ?? []).forEach(({ name, count }) => {
      countMap[name] = count ?? 0;
    });

    // Only include currently registered cameras — ignore stale historic names
    const result = camerasData.map((cam) => ({
      name: cam.name,
      count: countMap[cam.name] ?? 0,
    }));

    // Normalize relative to the most active camera so bars are meaningful
    const maxCount = Math.max(...result.map((c) => c.count), 1);
    return result
      .map((c) => ({ ...c, act: Math.round((c.count / maxCount) * 100) }))
      .sort((a, b) => b.act - a.act)
      .slice(0, 5);
  }, [statsData, camerasData]);

  // ── Detected Classes breakdown ──────────────────────────────────────────────
  const classBreakdown = useMemo(() => {
    if (!statsData?.classes) return [];
    return Object.entries(statsData.classes)
      .sort((a, b) => b[1] - a[1])
      .slice(0, 6);
  }, [statsData]);

  return (
    <div className="flex flex-col h-full gap-6">
      {/* Header */}
      <div className="shrink-0 flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold font-mono tracking-widest uppercase">
            System Analytics
          </h1>
          <p className="text-muted-foreground text-sm mt-1">
            Real-time metrics and historical threat analysis.
          </p>
        </div>
        <button
          onClick={loadAnalytics}
          className="p-2 bg-card border border-border rounded-lg hover:text-primary transition-colors text-muted-foreground cursor-pointer"
          title="Refresh analytics"
        >
          <RefreshCw className={`w-5 h-5 ${loading ? "animate-spin" : ""}`} />
        </button>
      </div>

      {/* Error banner */}
      {error && (
        <div className="flex items-center gap-3 bg-red-950/60 border border-red-500/40 text-red-300 px-4 py-3 rounded-xl text-sm font-mono shrink-0">
          <AlertCircle className="w-4 h-4 shrink-0" />
          <span className="flex-1">{error}</span>
          <button
            onClick={loadAnalytics}
            className="flex items-center gap-1 text-red-200 hover:text-white transition-colors text-xs cursor-pointer"
          >
            <RefreshCw className="w-3 h-3" /> Retry
          </button>
        </div>
      )}

      {/* Loading */}
      {loading && (
        <div className="flex items-center justify-center h-40 text-muted-foreground gap-3">
          <RefreshCw className="w-6 h-6 animate-spin text-primary" />
          <span className="font-mono text-xs uppercase tracking-widest">
            Loading analytics…
          </span>
        </div>
      )}

      {!loading && (
        <>
          {/* Stat cards */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5 shrink-0">
            {stats.map((s) => (
              <StatCard
                key={s.label}
                label={s.label}
                value={s.value}
                icon={s.icon}
                color={s.color}
                delay={s.delay}
              />
            ))}
          </div>

          {/* Charts row */}
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 flex-1 min-h-[360px]">

            {/* ── Threats by Hour bar chart ── */}
            <div className="lg:col-span-2 bg-card border border-border rounded-xl p-6 flex flex-col">
              <div className="flex items-center justify-between mb-6">
                <h3 className="text-sm font-mono uppercase tracking-widest text-foreground">
                  Threats by Hour
                </h3>
                <span className="text-[10px] font-mono text-muted-foreground">
                  Today's detections
                </span>
              </div>

              {/* Chart area — fixed height so bar % resolves correctly */}
              {(() => {
                const CHART_H = 192; // px — matches h-48
                return (
                  <div className="relative h-48 mt-2">
                    {/* Y-axis labels */}
                    <div className="absolute left-0 top-0 bottom-6 w-8 flex flex-col justify-between text-[10px] text-muted-foreground font-mono pointer-events-none">
                      <span>{maxVal}</span>
                      <span>{Math.round(maxVal / 2)}</span>
                      <span>0</span>
                    </div>

                    {/* Horizontal grid lines */}
                    <div className="absolute left-10 right-0 top-0 bottom-6 flex flex-col justify-between pointer-events-none">
                      <div className="w-full h-[1px] bg-border opacity-60" />
                      <div className="w-full h-[1px] bg-border opacity-40" />
                      <div className="w-full h-[1px] bg-border" />
                    </div>

                    {/* Bars */}
                    <div className="absolute left-10 right-0 top-0 bottom-6 flex items-end justify-around">
                      {hourly.map((d, i) => {
                        const barH = Math.max(
                          Math.round((d.val / maxVal) * (CHART_H - 24)),
                          d.val > 0 ? 6 : 0
                        );
                        return (
                          <div key={i} className="flex flex-col items-center group relative" style={{ width: "13%" }}>
                            <motion.div
                              initial={{ height: 0 }}
                              animate={{ height: barH }}
                              transition={{ duration: 0.8, delay: i * 0.08, ease: "easeOut" }}
                              className="w-full bg-primary/30 border border-primary/50 rounded-t-sm group-hover:bg-primary transition-colors cursor-pointer relative"
                            >
                              {/* Tooltip */}
                              <div className="absolute -top-7 left-1/2 -translate-x-1/2 bg-foreground text-background text-[10px] font-bold px-2 py-0.5 rounded opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap z-20 pointer-events-none">
                                {d.val} event{d.val !== 1 ? "s" : ""}
                              </div>
                            </motion.div>
                          </div>
                        );
                      })}
                    </div>

                    {/* X-axis labels */}
                    <div className="absolute left-10 right-0 bottom-0 flex justify-around">
                      {hourly.map((d, i) => (
                        <div key={i} className="flex flex-col items-center" style={{ width: "13%" }}>
                          <span className="text-[10px] font-mono text-muted-foreground whitespace-nowrap">{d.hour}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                );
              })()}
            </div>

            {/* Right column */}
            <div className="flex flex-col gap-6">

              {/* ── Camera Activity Score ── */}
              <div className="bg-card border border-border rounded-xl p-6 flex flex-col flex-1">
                <div className="flex items-center justify-between mb-6">
                  <h3 className="text-sm font-mono uppercase tracking-widest text-foreground">
                    Camera Activity Score
                  </h3>
                  <span className="text-[10px] font-mono text-muted-foreground">
                    Relative activity
                  </span>
                </div>
                <div className="flex-1 flex flex-col justify-between gap-4">
                  {camActivity.length === 0 && (
                    <p className="text-xs text-muted-foreground font-mono uppercase tracking-widest text-center py-4">
                      No data
                    </p>
                  )}
                  {camActivity.map((cam, i) => (
                    <div key={i} className="space-y-1.5">
                      <div className="flex justify-between text-xs">
                        <span className="font-medium text-foreground truncate pr-2">
                          {cam.name}
                        </span>
                        <span className="font-mono text-muted-foreground shrink-0">
                          {cam.count} event{cam.count !== 1 ? "s" : ""}
                        </span>
                      </div>
                      <div className="h-2 w-full bg-background rounded-full overflow-hidden border border-border">
                        <motion.div
                          initial={{ width: 0 }}
                          animate={{ width: `${cam.act}%` }}
                          transition={{ duration: 1, delay: i * 0.1, ease: "easeOut" }}
                          className={`h-full rounded-full ${
                            cam.act > 60
                              ? "bg-primary"
                              : cam.act > 30
                              ? "bg-yellow-400"
                              : cam.act > 0
                              ? "bg-muted-foreground"
                              : "bg-muted/30"
                          }`}
                        />
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* ── Detected Classes ── */}
              {classBreakdown.length > 0 && (
                <div className="bg-card border border-border rounded-xl p-6 flex flex-col">
                  <h3 className="text-sm font-mono uppercase tracking-widest text-foreground mb-4">
                    Detected Classes
                  </h3>
                  <div className="space-y-2">
                    {classBreakdown.map(([cls, count]) => (
                      <div
                        key={cls}
                        className="flex justify-between items-center text-xs"
                      >
                        <span className="font-medium text-foreground truncate pr-2">
                          {cls}
                        </span>
                        <span className="font-mono text-muted-foreground shrink-0">
                          {count} event{count !== 1 ? "s" : ""}
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>

        </>
      )}
    </div>
  );
}
