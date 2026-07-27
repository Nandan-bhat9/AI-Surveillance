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
import { getStatistics, getEvents, getCameras } from "../api/api";

export default function Analytics() {
  const [statsData, setStatsData] = useState(null);
  const [eventsData, setEventsData] = useState([]);
  const [camerasData, setCamerasData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const loadAnalytics = useCallback(async () => {
    setLoading(true);
    try {
      const [stats, events, cameras] = await Promise.all([
        getStatistics(),
        getEvents(),
        getCameras(),
      ]);
      setStatsData(stats);
      setEventsData(events);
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

  const stats = useMemo(() => {
    if (!statsData) return [];
    const totalEvents = statsData.total_events ?? 0;
    const onlineCount = camerasData.filter(
      (c) => c.status === "online"
    ).length;
    const totalCameras = camerasData.length;
    const threatsDetected =
      (statsData.critical ?? 0) + (statsData.high ?? 0);
    const resolved =
      totalEvents > 0
        ? Math.round(
            ((totalEvents - threatsDetected) / totalEvents) * 100 * 10
          ) / 10
        : 100;

    return [
      {
        label: "Total Events Today",
        value: totalEvents.toLocaleString(),
        icon: Activity,
        color: "text-primary",
        delay: 0,
      },
      {
        label: "Active Cameras",
        value: `${onlineCount} / ${totalCameras}`,
        icon: BarChart3,
        color: "text-green-400",
        delay: 0.1,
      },
      {
        label: "Threats Detected",
        value: String(threatsDetected),
        icon: ShieldAlert,
        color: "text-red-400",
        delay: 0.2,
      },
      {
        label: "Resolution Rate",
        value: `${resolved}%`,
        icon: Target,
        color: "text-yellow-400",
        delay: 0.3,
      },
    ];
  }, [statsData, camerasData]);

  const { hourly, maxVal } = useMemo(() => {
    const buckets = {};
    for (let h = 0; h < 24; h += 4) buckets[h] = 0;

    eventsData.forEach((evt) => {
      const parts = (evt.time ?? "").split(":").map(Number);
      const hour = parts[0] ?? 0;
      const bucket = Math.floor(hour / 4) * 4;
      if (buckets[bucket] !== undefined) buckets[bucket]++;
    });

    const hourlyList = Object.entries(buckets).map(([h, val]) => ({
      hour: `${String(h).padStart(2, "0")}:00`,
      val,
    }));
    const maxValComputed = Math.max(...hourlyList.map((d) => d.val), 1);
    return { hourly: hourlyList, maxVal: maxValComputed };
  }, [eventsData]);

  const camActivity = useMemo(() => {
    const camEventCount = {};
    eventsData.forEach((evt) => {
      camEventCount[evt.camera] = (camEventCount[evt.camera] ?? 0) + 1;
    });
    const total = eventsData.length || 1;
    const result = Object.entries(camEventCount)
      .map(([name, count]) => ({
        name,
        act: Math.min(Math.round((count / total) * 100), 100),
      }))
      .sort((a, b) => b.act - a.act)
      .slice(0, 5);

    camerasData.forEach((cam) => {
      if (!result.find((c) => c.name === cam.name) && result.length < 5) {
        result.push({ name: cam.name, act: 0 });
      }
    });

    return result;
  }, [eventsData, camerasData]);

  const classBreakdown = useMemo(() => {
    if (!statsData?.classes) return [];
    return Object.entries(statsData.classes)
      .sort((a, b) => b[1] - a[1])
      .slice(0, 6);
  }, [statsData]);

  return (
    <div className="flex flex-col h-full gap-6">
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

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 flex-1 min-h-[360px]">
            <div className="lg:col-span-2 bg-card border border-border rounded-xl p-6 flex flex-col">
              <h3 className="text-sm font-mono uppercase tracking-widest text-foreground mb-6">
                Threats by Hour
              </h3>
              <div className="flex-1 flex items-end gap-4 relative">
                <div className="absolute left-0 top-0 bottom-6 w-8 flex flex-col justify-between text-[10px] text-muted-foreground font-mono">
                  <span>{maxVal}</span>
                  <span>{Math.round(maxVal / 2)}</span>
                  <span>0</span>
                </div>

                <div className="absolute left-10 right-0 top-0 bottom-6 flex flex-col justify-between pointer-events-none">
                  <div className="w-full h-[1px] bg-border opacity-60" />
                  <div className="w-full h-[1px] bg-border opacity-40" />
                  <div className="w-full h-[1px] bg-border" />
                </div>

                <div className="flex-1 flex items-end justify-around pl-10 pb-6 h-full z-10">
                  {hourly.map((d, i) => (
                    <div
                      key={i}
                      className="flex flex-col items-center gap-2 group w-12 relative"
                    >
                      <motion.div
                        initial={{ height: 0 }}
                        animate={{ height: `${(d.val / maxVal) * 100}%` }}
                        transition={{
                          duration: 1,
                          delay: i * 0.1,
                          ease: "easeOut",
                        }}
                        className="w-full bg-primary/20 border border-primary/40 rounded-t-sm group-hover:bg-primary transition-colors cursor-pointer relative"
                      >
                        <div className="absolute -top-7 left-1/2 -translate-x-1/2 bg-foreground text-background text-[10px] font-bold px-2 py-0.5 rounded opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap">
                          {d.val}
                        </div>
                      </motion.div>
                      <span className="text-[10px] font-mono text-muted-foreground absolute bottom-0 whitespace-nowrap">
                        {d.hour}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            </div>

            <div className="flex flex-col gap-6">
              <div className="bg-card border border-border rounded-xl p-6 flex flex-col flex-1">
                <h3 className="text-sm font-mono uppercase tracking-widest text-foreground mb-6">
                  Camera Activity Score
                </h3>
                <div className="flex-1 flex flex-col justify-between gap-4">
                  {camActivity.length === 0 && (
                    <p className="text-xs text-muted-foreground font-mono uppercase tracking-widest text-center py-4">
                      No data
                    </p>
                  )}
                  {camActivity.map((cam, i) => (
                    <div key={i} className="space-y-1.5">
                      <div className="flex justify-between text-xs">
                        <span className="font-medium text-foreground">
                          {cam.name}
                        </span>
                        <span className="font-mono text-muted-foreground">
                          {cam.act}%
                        </span>
                      </div>
                      <div className="h-2 w-full bg-background rounded-full overflow-hidden border border-border">
                        <motion.div
                          initial={{ width: 0 }}
                          animate={{ width: `${cam.act}%` }}
                          transition={{
                            duration: 1,
                            delay: i * 0.1,
                            ease: "easeOut",
                          }}
                          className={`h-full rounded-full ${
                            cam.act > 70
                              ? "bg-primary"
                              : cam.act > 40
                              ? "bg-yellow-400"
                              : "bg-muted-foreground"
                          }`}
                        />
                      </div>
                    </div>
                  ))}
                </div>
              </div>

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
