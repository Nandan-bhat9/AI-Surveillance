import { motion } from 'framer-motion';
import { Maximize, Settings, Video, AlertTriangle } from 'lucide-react';
import ThreatBadge from './ThreatBadge';

export default function CameraCard({ camera }) {
  const { name, location, status, signal, threatLevel, id } = camera;
  const isAlert = threatLevel === 'critical' || threatLevel === 'high';

  return (
    <motion.div
      whileHover={{ scale: 1.02 }}
      className={`bg-card border rounded-xl overflow-hidden flex flex-col transition-shadow ${
        isAlert
          ? 'border-red-500/50 shadow-[0_0_18px_rgba(255,59,48,0.18)]'
          : 'border-border'
      }`}
    >
      {/* Feed area */}
      <div className="relative flex-1 bg-black min-h-[150px] flex items-center justify-center group overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-t from-black/85 via-transparent to-black/40 pointer-events-none z-10" />

        {status === 'offline' ? (
          <div className="flex flex-col items-center text-zinc-500 z-10">
            <AlertTriangle className="w-8 h-8 mb-2 opacity-50" />
            <span className="font-mono text-xs uppercase tracking-widest">Signal Lost</span>
          </div>
        ) : (
          <>
            {/* Live MJPEG feed */}
            <img
              src={`http://127.0.0.1:5000/api/video-feed`}
              alt={`${name} live feed`}
              className="absolute inset-0 w-full h-full object-cover z-0"
            />
          </>
        )}

        {/* Top badges */}
        <div className="absolute top-2 left-2 z-20 flex gap-1.5">
          {status === 'online' && (
            <div className="bg-black/60 backdrop-blur text-[10px] px-2 py-0.5 rounded border border-white/10 flex items-center gap-1.5 font-mono">
              <div className="w-1.5 h-1.5 bg-primary rounded-full animate-pulse" />
              LIVE
            </div>
          )}
          {threatLevel !== 'safe' && <ThreatBadge level={threatLevel} />}
        </div>

        {/* Hover actions */}
        <div className="absolute top-2 right-2 z-20 flex gap-1 opacity-0 group-hover:opacity-100 transition-opacity">
          <button className="p-1.5 bg-black/60 backdrop-blur rounded border border-white/10 text-white hover:text-primary transition-colors">
            <Settings className="w-4 h-4" />
          </button>
          <button className="p-1.5 bg-black/60 backdrop-blur rounded border border-white/10 text-white hover:text-primary transition-colors">
            <Maximize className="w-4 h-4" />
          </button>
        </div>

        {/* Bottom info overlay */}
        <div className="absolute bottom-2 left-2 right-2 z-20 flex justify-between items-end">
          <div>
            <h3 className="font-bold text-sm text-white drop-shadow-md leading-tight">{name}</h3>
            <p className="text-[11px] text-white/60 font-mono drop-shadow-md">
              {location}{id ? ` · ${id}` : ''}
            </p>
          </div>
          <div className="flex flex-col items-end gap-1">
            <div className="text-[10px] font-mono text-white/60">SIG: {signal}%</div>
            <div className="flex gap-0.5">
              {[...Array(5)].map((_, i) => (
                <div
                  key={i}
                  className={`w-1.5 h-3 rounded-sm ${
                    i < Math.ceil(signal / 20)
                      ? signal > 50 ? 'bg-green-500' : 'bg-yellow-400'
                      : 'bg-white/15'
                  }`}
                />
              ))}
            </div>
          </div>
        </div>
      </div>
    </motion.div>
  );
}
