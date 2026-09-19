import { useState, useRef } from "react";
import { motion } from "framer-motion";
import {
  Maximize, X, AlertTriangle, Info, MoreVertical,
  Edit2, Trash2, Power, PowerOff, RefreshCw, Clock, MapPin, ExternalLink,
} from "lucide-react";
import ThreatBadge from "./ThreatBadge";
import { videoFeedUrl } from "../api/api";

// -----------------------------------------------
// Health dot indicator
// -----------------------------------------------
function HealthDot({ status }) {
  if (status === "online") {
    return (
      <span className="inline-flex items-center gap-1.5 text-[10px] font-mono text-green-400">
        <span className="w-1.5 h-1.5 rounded-full bg-green-400 animate-pulse" />
        ONLINE
      </span>
    );
  }
  if (status === "warning") {
    return (
      <span className="inline-flex items-center gap-1.5 text-[10px] font-mono text-yellow-400">
        <span className="w-1.5 h-1.5 rounded-full bg-yellow-400 animate-pulse" />
        WARNING
      </span>
    );
  }
  return (
    <span className="inline-flex items-center gap-1.5 text-[10px] font-mono text-zinc-500">
      <span className="w-1.5 h-1.5 rounded-full bg-zinc-600" />
      OFFLINE
    </span>
  );
}

// -----------------------------------------------
// Full-screen camera modal
// -----------------------------------------------
function FullscreenModal({ camera, onClose }) {
  const feedUrl = videoFeedUrl(camera.id);
  return (
    <div className="fixed inset-0 z-50 bg-black flex flex-col" onClick={onClose}>
      {/* Top bar */}
      <div
        className="flex items-center justify-between px-6 py-3 bg-black/80 backdrop-blur shrink-0"
        onClick={(e) => e.stopPropagation()}
      >
        <div>
          <span className="font-bold text-sm text-white font-mono">{camera.name}</span>
          {camera.resolution && camera.resolution !== "Unknown" && (
            <span className="text-xs text-white/50 ml-2 font-mono">{camera.resolution}</span>
          )}
        </div>
        <div className="flex items-center gap-4">
          <HealthDot status={camera.status} />
          {camera.fps > 0 && (
            <span className="text-[10px] font-mono text-white/50">{camera.fps} fps</span>
          )}
          {camera.threatLevel && camera.threatLevel !== "safe" && (
            <ThreatBadge level={camera.threatLevel} />
          )}
          <button
            onClick={onClose}
            className="p-2 rounded-lg bg-white/10 hover:bg-white/20 text-white transition-colors cursor-pointer"
          >
            <X className="w-5 h-5" />
          </button>
        </div>
      </div>

      {/* Feed */}
      <div
        className="flex-1 flex items-center justify-center bg-black"
        onClick={(e) => e.stopPropagation()}
      >
        {camera.status === "offline" || !camera.enabled ? (
          <OfflinePlaceholder />
        ) : (
          <img
            src={feedUrl}
            alt={`${camera.name} fullscreen`}
            className="max-w-full max-h-full object-contain"
          />
        )}
      </div>
    </div>
  );
}

// -----------------------------------------------
// Offline / disabled placeholder
// -----------------------------------------------
function OfflinePlaceholder({ disabled }) {
  return (
    <div className="flex flex-col items-center text-zinc-500 z-10 gap-2">
      <AlertTriangle className="w-8 h-8 opacity-40" />
      <span className="font-mono text-xs uppercase tracking-widest">
        {disabled ? "Camera Disabled" : "Signal Lost"}
      </span>
    </div>
  );
}

// -----------------------------------------------
// Camera info popover
// -----------------------------------------------
function CameraInfoPopover({ camera, onClose }) {
  const lastSeen = camera.last_seen
    ? new Date(camera.last_seen.replace(" ", "T")).toLocaleTimeString("en-US", {
        hour12: false, hour: "2-digit", minute: "2-digit",
      })
    : "—";

  return (
    <>
      <div className="fixed inset-0 z-40" onClick={onClose} />
      <div
        className="absolute top-9 right-0 z-50 w-52 bg-card border border-border rounded-xl shadow-xl p-3 text-xs font-mono space-y-2"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="font-bold text-foreground uppercase tracking-widest mb-1 text-[10px]">
          Camera Info
        </div>
        <Row label="ID" value={`#${camera.id}`} />
        <Row label="Name" value={camera.name} />
        {camera.location && (
          (() => {
            const hasGps = camera.latitude != null && camera.longitude != null;
            const mapsUrl = hasGps
              ? `https://www.google.com/maps?q=${camera.latitude},${camera.longitude}`
              : null;
            return hasGps ? (
              <a
                href={mapsUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="flex items-start gap-1.5 text-[10px] hover:text-primary transition-colors group/loc"
              >
                <MapPin className="w-2.5 h-2.5 text-muted-foreground mt-px shrink-0 group-hover/loc:text-primary" />
                <span className="text-foreground leading-snug group-hover/loc:text-primary">{camera.location}</span>
                <ExternalLink className="w-2 h-2 text-muted-foreground/50 mt-px shrink-0" />
              </a>
            ) : (
              <div className="flex items-start gap-1.5 text-[10px]">
                <MapPin className="w-2.5 h-2.5 text-muted-foreground mt-px shrink-0" />
                <span className="text-foreground leading-snug">{camera.location}</span>
              </div>
            );
          })()
        )}
        <Row label="Type" value={camera.type ?? "Webcam"} />
        <Row label="Source" value={camera.source || "—"} mono />
        <Row label="Resolution" value={camera.resolution ?? "Unknown"} />
        <Row label="FPS" value={camera.fps ? `${camera.fps} fps` : "—"} />
        <Row label="Status" value={camera.status} />
        <div className="flex justify-between text-[10px]">
          <span className="text-muted-foreground flex items-center gap-1">
            <Clock className="w-2.5 h-2.5" />Last seen
          </span>
          <span className="text-foreground">{lastSeen}</span>
        </div>
      </div>
    </>
  );
}

function Row({ label, value, mono }) {
  return (
    <div className="flex justify-between text-[10px] gap-2">
      <span className="text-muted-foreground shrink-0">{label}</span>
      <span className={`text-foreground truncate capitalize ${mono ? "font-mono text-[9px]" : ""}`}>{value}</span>
    </div>
  );
}

// -----------------------------------------------
// Action menu (Edit / Delete / Toggle)
// -----------------------------------------------
function ActionMenu({ camera, onEdit, onDelete, onToggle, onClose }) {
  return (
    <>
      <div className="fixed inset-0 z-40" onClick={onClose} />
      <div
        className="absolute top-9 right-0 z-50 w-44 bg-card border border-border rounded-xl shadow-xl py-1 text-xs font-mono"
        onClick={(e) => e.stopPropagation()}
      >
        <button
          onClick={() => { onEdit(); onClose(); }}
          className="w-full flex items-center gap-2.5 px-3 py-2 hover:bg-muted/50 text-foreground transition-colors cursor-pointer"
        >
          <Edit2 className="w-3.5 h-3.5 text-muted-foreground" />
          Edit Camera
        </button>
        <button
          onClick={() => { onToggle(); onClose(); }}
          className="w-full flex items-center gap-2.5 px-3 py-2 hover:bg-muted/50 transition-colors cursor-pointer"
        >
          {camera.enabled ? (
            <>
              <PowerOff className="w-3.5 h-3.5 text-yellow-500" />
              <span className="text-yellow-400">Disable</span>
            </>
          ) : (
            <>
              <Power className="w-3.5 h-3.5 text-green-500" />
              <span className="text-green-400">Enable</span>
            </>
          )}
        </button>
        <div className="border-t border-border my-1" />
        <button
          onClick={() => { onDelete(); onClose(); }}
          className="w-full flex items-center gap-2.5 px-3 py-2 hover:bg-red-950/40 text-red-400 transition-colors cursor-pointer"
        >
          <Trash2 className="w-3.5 h-3.5" />
          Delete Camera
        </button>
      </div>
    </>
  );
}

// -----------------------------------------------
// CameraCard Component
// -----------------------------------------------
export default function CameraCard({ camera, onEdit, onDelete, onToggle }) {
  const { name, status, fps, resolution, threatLevel, id, enabled, lastViolence } = camera;
  const isAlert = threatLevel === "critical" || threatLevel === "high";
  const isOnline = status === "online" && enabled;

  const [fullscreen, setFullscreen] = useState(false);
  const [showInfo, setShowInfo] = useState(false);
  const [showMenu, setShowMenu] = useState(false);
  const [imgError, setImgError] = useState(false);

  const feedUrl = videoFeedUrl(id);

  return (
    <>
      {fullscreen && (
        <FullscreenModal camera={camera} onClose={() => setFullscreen(false)} />
      )}

      <motion.div
        whileHover={{ scale: 1.02 }}
        className={`bg-card border rounded-xl overflow-visible flex flex-col transition-shadow h-full ${
          isAlert
            ? "border-red-500/50 shadow-[0_0_18px_rgba(255,59,48,0.18)]"
            : !enabled
            ? "border-border opacity-60"
            : "border-border"
        }`}
      >
        {/* Feed area */}
        <div className="relative flex-1 bg-black min-h-[150px] flex items-center justify-center group rounded-xl">
          <div className="absolute inset-0 bg-gradient-to-t from-black/85 via-transparent to-black/40 pointer-events-none z-10 rounded-xl" />
          {/* Overflow clip wrapper for the feed image — keeps rounded corners without clipping the action menu */}
          <div className="absolute inset-0 overflow-hidden rounded-xl z-0">
            {!isOnline || imgError ? (
              <OfflinePlaceholder disabled={!enabled} />
            ) : (
              <img
                src={feedUrl}
                alt={`${name} live feed`}
                className="absolute inset-0 w-full h-full object-cover"
                onError={() => setImgError(true)}
                onLoad={() => setImgError(false)}
              />
            )}
          </div>

          {/* Top-left badges */}
          <div className="absolute top-2 left-2 z-20 flex gap-1.5">
            {isOnline && (
              <div className="bg-black/60 backdrop-blur text-[10px] px-2 py-0.5 rounded border border-white/10 flex items-center gap-1.5 font-mono text-white">
                <div className="w-1.5 h-1.5 bg-green-400 rounded-full animate-pulse" />
                LIVE
              </div>
            )}
            {fps > 0 && isOnline && (
              <div className="bg-black/60 backdrop-blur text-[10px] px-2 py-0.5 rounded border border-white/10 font-mono text-white/70">
                {fps} fps
              </div>
            )}
            {threatLevel && threatLevel !== "safe" && (
              <ThreatBadge level={threatLevel} />
            )}
          </div>

          {/* Resolution badge top-center */}
          {resolution && resolution !== "Unknown" && isOnline && (
            <div className="absolute top-2 left-1/2 -translate-x-1/2 z-20 bg-black/50 backdrop-blur text-[9px] px-2 py-0.5 rounded border border-white/10 font-mono text-white/50">
              {resolution}
            </div>
          )}

          {/* Hover action buttons — stay visible when a popover / menu is open */}
          <div className={`absolute top-2 right-2 flex gap-1 transition-opacity ${showMenu || showInfo ? "opacity-100 z-50" : "opacity-0 group-hover:opacity-100 z-20"}`}>
            {/* Info popover */}
            <div className="relative">
              <button
                onClick={(e) => { e.stopPropagation(); setShowInfo((v) => !v); }}
                title="Camera info"
                className="p-1.5 bg-black/60 backdrop-blur rounded border border-white/10 text-white hover:text-primary transition-colors cursor-pointer"
              >
                <Info className="w-4 h-4" />
              </button>
              {showInfo && (
                <CameraInfoPopover camera={camera} onClose={() => setShowInfo(false)} />
              )}
            </div>

            {/* Action menu */}
            {(onEdit || onDelete || onToggle) && (
              <div className="relative">
                <button
                  onClick={(e) => { e.stopPropagation(); setShowMenu((v) => !v); }}
                  title="Camera options"
                  className="p-1.5 bg-black/60 backdrop-blur rounded border border-white/10 text-white hover:text-primary transition-colors cursor-pointer"
                >
                  <MoreVertical className="w-4 h-4" />
                </button>
                {showMenu && (
                  <ActionMenu
                    camera={camera}
                    onEdit={() => onEdit?.(camera)}
                    onDelete={() => onDelete?.(camera)}
                    onToggle={() => onToggle?.(camera)}
                    onClose={() => setShowMenu(false)}
                  />
                )}
              </div>
            )}

            {/* Fullscreen */}
            <button
              onClick={(e) => { e.stopPropagation(); setFullscreen(true); }}
              title="Fullscreen view"
              className="p-1.5 bg-black/60 backdrop-blur rounded border border-white/10 text-white hover:text-primary transition-colors cursor-pointer"
            >
              <Maximize className="w-4 h-4" />
            </button>
          </div>

          {/* Bottom info overlay */}
          <div className="absolute bottom-2 left-2 right-2 z-20 flex justify-between items-end">
            <div>
              <h3 className="font-bold text-sm text-white drop-shadow-md leading-tight">{name}</h3>
              <div className="flex items-center gap-2 mt-0.5">
                <HealthDot status={enabled ? status : "offline"} />
                <span className="text-[10px] font-mono text-white/40">#{id}</span>
              </div>
              {camera.location && (
                (() => {
                  const hasGps = camera.latitude != null && camera.longitude != null;
                  const mapsUrl = hasGps
                    ? `https://www.google.com/maps?q=${camera.latitude},${camera.longitude}`
                    : null;
                  return hasGps ? (
                    <a
                      href={mapsUrl}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="flex items-center gap-1 mt-1 bg-black/50 backdrop-blur px-1.5 py-0.5 rounded border border-white/10 w-fit hover:border-primary/50 transition-colors group/loc"
                      onClick={(e) => e.stopPropagation()}
                    >
                      <MapPin className="w-2.5 h-2.5 text-primary shrink-0" />
                      <span className="text-[9px] font-mono text-white/80 truncate max-w-[150px] group-hover/loc:text-primary">{camera.location}</span>
                      <ExternalLink className="w-2 h-2 text-white/30 shrink-0" />
                    </a>
                  ) : (
                    <div className="flex items-center gap-1 mt-1 bg-black/50 backdrop-blur px-1.5 py-0.5 rounded border border-white/10 w-fit">
                      <MapPin className="w-2.5 h-2.5 text-primary shrink-0" />
                      <span className="text-[9px] font-mono text-white/80 truncate max-w-[150px]">{camera.location}</span>
                    </div>
                  );
                })()
              )}
            </div>
            <div className="flex flex-col items-end gap-1">
              {/* Violence confidence badge — shown when a violence event occurred in the last 5 min */}
              {lastViolence && (
                <div className="flex items-center gap-1 bg-red-900/80 backdrop-blur px-2 py-0.5 rounded border border-red-500/60 animate-pulse">
                  <span className="w-1.5 h-1.5 rounded-full bg-red-400 shrink-0" />
                  <span className="text-[9px] font-mono font-bold text-red-200 uppercase tracking-wider">
                    Violence {lastViolence.confidence}%
                  </span>
                </div>
              )}
              {/* Type badge */}
              <div className="text-[9px] font-mono text-white/40 bg-black/40 px-1.5 py-0.5 rounded border border-white/10">
                {camera.type ?? "CAM"}
              </div>
            </div>
          </div>
        </div>
      </motion.div>
    </>
  );
}
