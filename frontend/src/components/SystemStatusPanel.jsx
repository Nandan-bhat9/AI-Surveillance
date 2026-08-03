import { useState, useEffect, useCallback, memo } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Cpu, HardDrive, MemoryStick, Activity, Database, Server, Zap, Wifi } from "lucide-react";
import { getSystemStatus } from "../api/api";

function ProgressBar({ value, color = "bg-primary" }) {
  const clamped = Math.min(100, Math.max(0, value ?? 0));
  return (
    <div className="w-full h-1.5 bg-muted rounded-full overflow-hidden">
      <motion.div
        className={`h-full rounded-full ${color}`}
        initial={{ width: 0 }}
        animate={{ width: `${clamped}%` }}
        transition={{ duration: 0.6, ease: "easeOut" }}
      />
    </div>
  );
}

function colorForPct(pct) {
  if (pct >= 90) return "bg-red-500";
  if (pct >= 70) return "bg-yellow-400";
  return "bg-green-500";
}

function StatusDot({ value }) {
  const ok = value === "Online" || value === "Connected" || (typeof value === "string" && value.startsWith("Loaded"));
  return (
    <span className={`inline-block w-2 h-2 rounded-full shrink-0 ${ok ? "bg-green-500" : "bg-red-500"}`} />
  );
}

function MetricRow({ icon: Icon, label, pct, value, color }) {
  return (
    <div className="space-y-1">
      <div className="flex items-center justify-between text-xs">
        <div className="flex items-center gap-1.5 text-muted-foreground">
          <Icon className="w-3.5 h-3.5" />
          <span className="font-mono uppercase tracking-wider">{label}</span>
        </div>
        <span className="font-mono text-foreground font-medium">{value}</span>
      </div>
      <ProgressBar value={pct} color={color || colorForPct(pct)} />
    </div>
  );
}

function StatusRow({ icon: Icon, label, value }) {
  return (
    <div className="flex items-center justify-between">
      <div className="flex items-center gap-1.5 text-xs text-muted-foreground font-mono uppercase tracking-wider">
        <Icon className="w-3.5 h-3.5" />
        {label}
      </div>
      <div className="flex items-center gap-1.5">
        <StatusDot value={value} />
        <span className="text-xs font-mono text-foreground truncate max-w-[120px]">{value}</span>
      </div>
    </div>
  );
}

export default memo(function SystemStatusPanel() {
  const [status, setStatus] = useState(null);

  const load = useCallback(async () => {
    try {
      const data = await getSystemStatus();
      setStatus(data);
    } catch {
      // silent
    }
  }, []);

  useEffect(() => {
    load();
    const id = setInterval(load, 2000);
    return () => clearInterval(id);
  }, [load]);

  if (!status) {
    return (
      <div className="bg-card border border-border rounded-xl p-4 space-y-3 animate-pulse">
        {Array.from({ length: 4 }).map((_, i) => (
          <div key={i} className="h-6 bg-muted rounded" />
        ))}
      </div>
    );
  }

  const uptimeMins = Math.floor((status.uptime_seconds ?? 0) / 60);
  const uptimeStr = uptimeMins < 60
    ? `${uptimeMins}m`
    : `${Math.floor(uptimeMins / 60)}h ${uptimeMins % 60}m`;

  return (
    <div className="bg-card border border-border rounded-xl p-4 space-y-4">
      <div className="flex items-center justify-between">
        <h3 className="text-[11px] font-mono uppercase tracking-widest text-muted-foreground">System Status</h3>
        <span className="text-[10px] font-mono text-muted-foreground">Up {uptimeStr}</span>
      </div>

      {/* Metrics */}
      <div className="space-y-3">
        <MetricRow
          icon={Cpu}
          label="CPU"
          pct={status.cpu_pct}
          value={`${status.cpu_pct}%`}
        />
        <MetricRow
          icon={MemoryStick}
          label="RAM"
          pct={status.ram_pct}
          value={`${status.ram_used_gb}/${status.ram_total_gb} GB`}
        />
        <MetricRow
          icon={HardDrive}
          label="Disk"
          pct={status.disk_pct}
          value={`${status.disk_used_gb}/${status.disk_total_gb} GB`}
        />
        {status.gpu_vram_total > 0 && (
          <>
            <MetricRow
              icon={Zap}
              label="VRAM"
              pct={status.gpu_pct}
              value={`${status.gpu_vram_used}/${status.gpu_vram_total} MB`}
              color="bg-purple-500"
            />
            <MetricRow
              icon={Activity}
              label="GPU"
              pct={status.gpu_util_pct ?? 0}
              value={`${status.gpu_util_pct ?? 0}%`}
              color="bg-violet-400"
            />
          </>
        )}
      </div>

      {/* Divider */}
      <div className="border-t border-border" />

      {/* Service statuses */}
      <div className="space-y-2.5">
        <StatusRow icon={Zap}     label="AI Model"  value={status.ai_model} />
        <StatusRow icon={Database} label="Database" value={status.database} />
        <StatusRow icon={Server}  label="Backend"   value={status.backend} />
        <StatusRow icon={Wifi}    label="API"       value={status.api} />
      </div>

      {status.gpu_name && status.gpu_name !== "CPU (no GPU)" && (
        <div className="text-[10px] font-mono text-muted-foreground truncate border-t border-border pt-2">
          GPU: {status.gpu_name}
        </div>
      )}
    </div>
  );
});
