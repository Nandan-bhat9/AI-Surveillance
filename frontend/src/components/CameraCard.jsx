import { useState, useRef } from 'react';
import { motion } from 'framer-motion';
import { Maximize, X, AlertTriangle, Info } from 'lucide-react';
import ThreatBadge from './ThreatBadge';

// -----------------------------------------------
// Full-screen camera modal
// -----------------------------------------------
function FullscreenModal({ camera, onClose }) {
  return (
    <div
      className="fixed inset-0 z-50 bg-black flex flex-col"
      onClick={onClose}
    >
      {/* Top bar */}
      <div
        className="flex items-center justify-between px-6 py-3 bg-black/80 backdrop-blur shrink-0"
        onClick={e => e.stopPropagation()}
      >
        <div>
          <span className="font-bold text-sm text-white font-mono">{camera.name}</span>
          {camera.location && (
            <span className="text-xs text-white/50 ml-2 font-mono">{camera.location}</span>
          )}
        </div>
        <div className="flex items-center gap-4">
          {camera.status === 'online' && (
            <div className="flex items-center gap-1.5 text-[10px] font-mono text-white/70">
              <div className="w-1.5 h-1.5 bg-primary rounded-full animate-pulse" />
              LIVE
            </div>
          )}
          <ThreatBadge level={camera.threatLevel} />
          <button
            onClick={onClose}
            className="p-2 rounded-lg bg-white/10 hover:bg-white/20 text-white transition-colors"
          >
            <X className="w-5 h-5" />
          </button>
        </div>
      </div>

      {/* Feed */}
      <div className="flex-1 flex items-center justify-center bg-black" onClick={e => e.stopPropagation()}>
        {camera.status === 'offline' ? (
          <div className="flex flex-col items-center text-zinc-500">
            <AlertTriangle className="w-12 h-12 mb-3 opacity-50" />
            <span className="font-mono text-sm uppercase tracking-widest">Signal Lost</span>
          </div>
        ) : (
          <img
            src="http://127.0.0.1:5000/api/video-feed"
            alt={`${camera.name} fullscreen`}
            className="max-w-full max-h-full object-contain"
          />
        )}
      </div>
    </div>
  );
}

// -----------------------------------------------
// Camera info popover
// -----------------------------------------------
function CameraInfoPopover({ camera, onClose }) {
  return (
    <>
      {/* Click-outside overlay */}
      <div className="fixed inset-0 z-40" onClick={onClose} />
      <div
        className="absolute top-9 right-0 z-50 w-48 bg-card border border-border rounded-xl shadow-xl p-3 text-xs font-mono space-y-2"
        style={{ minWidth: '180px' }}
        onClick={e => e.stopPropagation()}
      >
        <div className="font-bold text-foreground uppercase tracking-widest mb-1 text-[10px]">Camera Info</div>
        <Row label="ID" value={camera.id} />
        <Row label="Name" value={camera.name} />
        <Row label="Type" value={camera.type ?? 'Webcam'} />
        <Row label="Status" value={camera.status} />
        <Row label="Signal" value={`${camera.signal ?? 85}%`} />
      </div>
    </>
  );
}

function Row({ label, value }) {
  return (
    <div className="flex justify-between text-[10px]">
      <span className="text-muted-foreground">{label}</span>
      <span className="text-foreground capitalize">{value}</span>
    </div>
  );
}

// -----------------------------------------------
// CameraCard
// -----------------------------------------------
export default function CameraCard({ camera }) {
  const { name, location, status, signal, threatLevel, id } = camera;
  const isAlert = threatLevel === 'critical' || threatLevel === 'high';
  const [fullscreen, setFullscreen] = useState(false);
  const [showInfo, setShowInfo] = useState(false);
  const settingsBtnRef = useRef(null);

  return (
    <>
      {fullscreen && (
        <FullscreenModal camera={camera} onClose={() => setFullscreen(false)} />
      )}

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
            <img
              src="http://127.0.0.1:5000/api/video-feed"
              alt={`${name} live feed`}
              className="absolute inset-0 w-full h-full object-cover z-0"
            />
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

          {/* Hover action buttons — now functional */}
          <div className="absolute top-2 right-2 z-20 flex gap-1 opacity-0 group-hover:opacity-100 transition-opacity">
            {/* Info / Settings */}
            <div className="relative" ref={settingsBtnRef}>
              <button
                onClick={e => { e.stopPropagation(); setShowInfo(v => !v); }}
                title="Camera info"
                className="p-1.5 bg-black/60 backdrop-blur rounded border border-white/10 text-white hover:text-primary transition-colors"
              >
                <Info className="w-4 h-4" />
              </button>
              {showInfo && (
                <CameraInfoPopover
                  camera={camera}
                  anchorRef={settingsBtnRef}
                  onClose={() => setShowInfo(false)}
                />
              )}
            </div>

            {/* Fullscreen */}
            <button
              onClick={e => { e.stopPropagation(); setFullscreen(true); }}
              title="Fullscreen view"
              className="p-1.5 bg-black/60 backdrop-blur rounded border border-white/10 text-white hover:text-primary transition-colors"
            >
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
    </>
  );
}
