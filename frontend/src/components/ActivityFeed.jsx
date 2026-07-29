import { useState, useEffect, useCallback, memo } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { ShieldAlert, Camera, Wifi, Image, AlertTriangle } from "lucide-react";
import { getEvents } from "../api/api";

const ACTIVITY_ICONS = {
  critical: <ShieldAlert className="w-3.5 h-3.5 text-red-400" />,
  high:     <AlertTriangle className="w-3.5 h-3.5 text-orange-400" />,
  medium:   <AlertTriangle className="w-3.5 h-3.5 text-yellow-400" />,
  low:      <ShieldAlert className="w-3.5 h-3.5 text-green-400" />,
  camera:   <Camera className="w-3.5 h-3.5 text-red-400" />,
};

const DOT_COLOR = {
  critical: "bg-red-500 animate-pulse",
  high:     "bg-orange-400",
  medium:   "bg-yellow-400",
  low:      "bg-green-500",
};

export default memo(function ActivityFeed({ maxItems = 12 }) {
  const [activities, setActivities] = useState([]);

  const load = useCallback(async () => {
    try {
      const events = await getEvents();
      setActivities(events.slice(0, maxItems));
    } catch {
      // silent
    }
  }, [maxItems]);

  useEffect(() => {
    load();
    const id = setInterval(load, 3000);
    return () => clearInterval(id);
  }, [load]);

  return (
    <div className="bg-card border border-border rounded-xl flex flex-col overflow-hidden flex-1">
      <div className="px-4 py-3 border-b border-border bg-muted/20 flex items-center justify-between shrink-0">
        <h3 className="text-[11px] font-mono tracking-widest uppercase text-foreground">
          Activity Feed
        </h3>
        <div className="flex items-center gap-1.5">
          <span className="w-1.5 h-1.5 rounded-full bg-green-500 animate-pulse" />
          <span className="text-[10px] font-mono text-muted-foreground uppercase">Live</span>
        </div>
      </div>

      <div className="flex-1 overflow-y-auto">
        <AnimatePresence initial={false}>
          {activities.length === 0 && (
            <div className="flex items-center justify-center h-20 text-muted-foreground text-xs font-mono uppercase tracking-widest">
              No recent activity
            </div>
          )}
          {activities.map((evt, i) => (
            <motion.div
              key={evt.id}
              initial={{ opacity: 0, x: -10 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: i * 0.02 }}
              className="flex items-center px-4 py-2.5 border-b border-border/60 hover:bg-muted/20 transition-colors gap-3"
            >
              {/* Status dot */}
              <div className={`w-1.5 h-1.5 rounded-full shrink-0 ${DOT_COLOR[evt.severity] ?? "bg-zinc-500"}`} />

              {/* Icon */}
              <div className="shrink-0">
                {ACTIVITY_ICONS[evt.severity] ?? ACTIVITY_ICONS.low}
              </div>

              {/* Content */}
              <div className="flex-1 min-w-0">
                <div className="text-xs font-medium text-foreground truncate">{evt.threat}</div>
                <div className="flex items-center gap-1.5 mt-0.5">
                  <Camera className="w-2.5 h-2.5 text-muted-foreground" />
                  <span className="text-[10px] text-muted-foreground font-mono truncate">{evt.camera}</span>
                </div>
              </div>

              {/* Time + confidence */}
              <div className="shrink-0 text-right">
                <div className="text-[10px] font-mono text-muted-foreground">{evt.time}</div>
                <div className="text-[10px] font-mono text-muted-foreground/60">
                  {evt.confidence}%
                </div>
              </div>
            </motion.div>
          ))}
        </AnimatePresence>
      </div>
    </div>
  );
});
