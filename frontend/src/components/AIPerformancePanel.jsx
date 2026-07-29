import { useState, useEffect, useCallback, memo } from "react";
import { motion } from "framer-motion";
import { Activity, Zap, Clock, TrendingUp, AlertTriangle, Target } from "lucide-react";
import { getPerformance } from "../api/api";

function Metric({ icon: Icon, label, value, sub, accent }) {
  return (
    <div className="flex items-center gap-3 p-3 bg-background rounded-lg border border-border">
      <div className={`p-2 rounded-lg ${accent ?? "bg-primary/10"}`}>
        <Icon className={`w-3.5 h-3.5 ${accent ? "text-inherit" : "text-primary"}`} />
      </div>
      <div className="flex-1 min-w-0">
        <div className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground">{label}</div>
        <div className="text-sm font-bold font-mono text-foreground mt-0.5">{value}</div>
      </div>
      {sub && (
        <div className="text-[10px] font-mono text-muted-foreground text-right">{sub}</div>
      )}
    </div>
  );
}

export default memo(function AIPerformancePanel() {
  const [perf, setPerf] = useState(null);

  const load = useCallback(async () => {
    try {
      const data = await getPerformance();
      setPerf(data);
    } catch {
      // silent
    }
  }, []);

  useEffect(() => {
    load();
    const id = setInterval(load, 3000);
    return () => clearInterval(id);
  }, [load]);

  if (!perf) {
    return (
      <div className="bg-card border border-border rounded-xl p-4 space-y-2 animate-pulse">
        <div className="h-4 bg-muted rounded w-1/2" />
        {Array.from({ length: 4 }).map((_, i) => (
          <div key={i} className="h-12 bg-muted rounded" />
        ))}
      </div>
    );
  }

  return (
    <div className="bg-card border border-border rounded-xl p-4 space-y-3">
      <h3 className="text-[11px] font-mono uppercase tracking-widest text-muted-foreground">
        AI Performance
      </h3>

      <div className="grid grid-cols-2 gap-2">
        <Metric
          icon={Clock}
          label="Inference"
          value={perf.avg_inference_time_ms ? `${perf.avg_inference_time_ms.toFixed(1)} ms` : "—"}
          accent="bg-blue-500/10 text-blue-400"
        />
        <Metric
          icon={Activity}
          label="Current FPS"
          value={perf.current_fps ?? "—"}
          accent="bg-green-500/10 text-green-400"
        />
        <Metric
          icon={TrendingUp}
          label="Avg FPS"
          value={perf.avg_fps ?? "—"}
          accent="bg-purple-500/10 text-purple-400"
        />
        <Metric
          icon={Target}
          label="Today"
          value={perf.detections_today ?? 0}
          sub="detections"
          accent="bg-primary/10 text-primary"
        />
        <Metric
          icon={Zap}
          label="Frames"
          value={perf.frames_processed ?? 0}
          sub="total"
          accent="bg-yellow-500/10 text-yellow-400"
        />
        <Metric
          icon={AlertTriangle}
          label="Dropped"
          value={perf.dropped_frames ?? 0}
          sub="frames"
          accent="bg-red-500/10 text-red-400"
        />
      </div>
    </div>
  );
});
