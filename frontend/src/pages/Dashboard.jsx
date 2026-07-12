import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Camera } from 'lucide-react';
import CameraCard from '../components/CameraCard';
import ThreatBadge from '../components/ThreatBadge';
import {
    getStatus,
    getEvents,
    getStatistics,
    getLatestThreat,
    getCameras
} from "../api/api";

const CIRCUMFERENCE = 2 * Math.PI * 52;

const THREAT_COLOR = {
  critical: 'text-red-400',
  high:     'text-orange-400',
  medium:   'text-yellow-400',
  safe:     'text-green-400',
};

const STATUS_DOT = {
  active:        'bg-red-500 animate-pulse',
  investigating: 'bg-yellow-400',
  resolved:      'bg-green-500',
};

export default function Dashboard() {
  const [score, setScore] = useState(0);
  const [cameras, setCameras] = useState([]);
  const [events, setEvents] = useState([]);
  const [statistics, setStatistics] = useState({});
  const [latestThreat, setLatestThreat] = useState(null);
  const offset = CIRCUMFERENCE - (score / 100) * CIRCUMFERENCE;

  // Derive threat level from latest threat API response
  const derivedThreatLevel = latestThreat && latestThreat.level
    ? latestThreat.level.toLowerCase()
    : 'safe';

  // Build active threats from high/critical events
  const activeThreats = events
    .filter(evt => evt.severity === 'critical' || evt.severity === 'high')
    .slice(0, 3)
    .map(evt => ({
      id: evt.id,
      type: evt.threat,
      camera: evt.camera,
      time: evt.time,
      threatLevel: evt.severity,
      confidence: evt.confidence || 0,
    }));

  useEffect(() => {

    async function loadDashboard() {

        try {

            const [
                camerasData,
                eventsData,
                statsData,
                threatData,
                statusData
            ] = await Promise.all([

                getCameras(),
                getEvents(),
                getStatistics(),
                getLatestThreat(),
                getStatus()

            ]);

            setCameras(camerasData);

            setEvents(eventsData);

            setStatistics(statsData);

            setLatestThreat(threatData);

            // Threat score: use latest threat confidence, or 0 if no active threat
            if (threatData && threatData.confidence) {
              setScore(Math.round(threatData.confidence));
            } else {
              setScore(0);
            }

        } catch (error) {

            console.error("Dashboard API Error:", error);

        }

    }

    loadDashboard();

}, []);

  return (
    <motion.div
      initial={{ opacity: 0, y: 16 }}
      animate={{ opacity: 1, y: 0 }}
      className="flex h-full gap-6"
    >
      {/* LEFT — Camera grid + timeline (70%) */}
      <div className="flex-[7] flex flex-col gap-6 min-w-0">
        {/* Header */}
        <div className="flex items-center justify-between shrink-0">
          <h2 className="text-xl font-bold font-mono tracking-widest uppercase">Live Surveillance</h2>
          <div className="flex gap-4 text-xs font-mono">
            <span className="flex items-center gap-1.5">
              <div className="w-2 h-2 rounded-full bg-green-500" />
              Online ({cameras.filter(c => c.status === 'online').length})
            </span>
            <span className="flex items-center gap-1.5">
              <div className="w-2 h-2 rounded-full bg-yellow-400" />
              Warning ({cameras.filter(c => c.status === 'warning').length})
            </span>
            <span className="flex items-center gap-1.5">
              <div className="w-2 h-2 rounded-full bg-red-500" />
              Offline ({cameras.filter(c => c.status === 'offline').length})
            </span>
          </div>
        </div>

        {/* 3×2 camera grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 flex-1">
          {cameras.slice(0, 6).map(cam => (
            <CameraCard key={cam.id} camera={cam} />
          ))}
        </div>

        {/* Timeline */}
        <div className="bg-card border border-border rounded-xl p-4 h-28 flex flex-col shrink-0">
          <h3 className="text-[11px] font-mono uppercase text-muted-foreground mb-3 tracking-widest">
            Event Timeline (Today)
          </h3>
          <div className="relative flex-1 flex items-center">
            <div className="absolute left-0 right-0 h-[1px] bg-border" />
            {[0, 4, 8, 12, 16, 20, 24].map(h => (
              <div
                key={h}
                className="absolute flex flex-col items-center"
                style={{ left: `${(h / 24) * 100}%`, transform: 'translateX(-50%)' }}
              >
                <div className="w-[1px] h-2 bg-muted-foreground/40 mb-1" />
                <span className="text-[9px] font-mono text-muted-foreground">
                  {String(h).padStart(2, '0')}:00
                </span>
              </div>
            ))}
            {events.map(evt => {
              const timeParts = (evt.time || '').split(':').map(Number);
              const h = timeParts[0] || 0;
              const m = timeParts[1] || 0;
              const pos = ((h + m / 60) / 24) * 100;
              const color =
                evt.severity === 'critical' ? 'bg-red-500 shadow-[0_0_8px_rgba(255,59,48,0.9)]' :
                evt.severity === 'high'     ? 'bg-orange-400' :
                evt.severity === 'medium'   ? 'bg-yellow-400' :
                                              'bg-green-500';
              return (
                <div
                  key={evt.id}
                  title={`${evt.time} — ${evt.threat}`}
                  className={`absolute w-1.5 h-4 rounded-full cursor-pointer hover:scale-150 transition-transform ${color}`}
                  style={{ left: `${pos}%`, transform: 'translateX(-50%)' }}
                />
              );
            })}
          </div>
        </div>
      </div>

      {/* RIGHT — Panels (30%) */}
      <div className="flex-[3] flex flex-col gap-5 min-w-0">

        {/* Threat Score */}
        <div className="bg-card border border-border rounded-xl p-6 flex flex-col items-center justify-center relative overflow-hidden shrink-0">
          <div className="absolute inset-0 bg-gradient-to-b from-red-950/20 to-transparent pointer-events-none" />
          <h3 className="text-[11px] font-mono tracking-widest text-muted-foreground uppercase mb-5 z-10">
            System Threat Level
          </h3>
          <div className="relative w-32 h-32 flex items-center justify-center z-10">
            <svg className="absolute inset-0 w-full h-full -rotate-90">
              <circle cx="64" cy="64" r="52" className="stroke-muted/30" strokeWidth="8" fill="none" />
              <motion.circle
                cx="64" cy="64" r="52"
                stroke="hsl(356 89% 47%)"
                strokeWidth="8"
                fill="none"
                strokeLinecap="round"
                strokeDasharray={CIRCUMFERENCE}
                initial={{ strokeDashoffset: CIRCUMFERENCE }}
                animate={{ strokeDashoffset: offset }}
                transition={{ duration: 1.5, ease: 'easeOut' }}
              />
            </svg>
            <div className="flex flex-col items-center">
              <span className="text-4xl font-bold font-mono text-foreground">{score}</span>
              <span className={`text-[11px] uppercase tracking-wider font-bold ${THREAT_COLOR[derivedThreatLevel] ?? 'text-muted-foreground'}`}>
                {derivedThreatLevel}
              </span>
            </div>
          </div>
        </div>

        {/* Active Threats */}
        <div className="bg-card border border-border rounded-xl flex flex-col overflow-hidden" style={{ maxHeight: '260px' }}>
          <div className="p-3 border-b border-border bg-muted/20 shrink-0">
            <h3 className="text-[11px] font-mono tracking-widest uppercase text-foreground">Active Threats</h3>
          </div>
          <div className="overflow-y-auto p-3 space-y-2">
            {activeThreats.length > 0 ? activeThreats.map(threat => (
              <div key={threat.id} className="p-3 bg-background border border-border rounded-lg relative overflow-hidden">
                {threat.threatLevel === 'critical' && <div className="absolute left-0 top-0 bottom-0 w-1 bg-red-500" />}
                {threat.threatLevel === 'high' && <div className="absolute left-0 top-0 bottom-0 w-1 bg-orange-400" />}
                <div className="flex justify-between items-start mb-1 pl-1">
                  <span className="font-bold text-sm truncate pr-2">{threat.type}</span>
                  <span className="text-[10px] font-mono text-muted-foreground shrink-0">{threat.time}</span>
                </div>
                <div className="flex items-center gap-2 mb-2 pl-1">
                  <Camera className="w-3 h-3 text-muted-foreground" />
                  <span className="text-xs text-muted-foreground">{threat.camera}</span>
                </div>
                <div className="flex justify-between items-center pl-1">
                  <ThreatBadge level={threat.threatLevel} />
                  <span className="text-[10px] font-mono text-muted-foreground">
                    CONF: <span className="text-foreground">{threat.confidence}%</span>
                  </span>
                </div>
              </div>
            )) : (
              <div className="text-center text-muted-foreground text-xs font-mono py-4 uppercase tracking-widest">
                No active threats
              </div>
            )}
          </div>
        </div>

        {/* Event Log */}
        <div className="bg-card border border-border rounded-xl flex flex-col flex-1 overflow-hidden">
          <div className="p-3 border-b border-border bg-muted/20 flex justify-between items-center shrink-0">
            <h3 className="text-[11px] font-mono tracking-widest uppercase text-foreground">Recent Events</h3>
            <span className="text-[11px] text-muted-foreground cursor-pointer hover:text-primary transition-colors">
              View All
            </span>
          </div>
          <div className="flex-1 overflow-y-auto">
            {events.slice(0, 10).map((evt, i) => (
              <motion.div
                key={evt.id}
                initial={{ opacity: 0, x: 16 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: i * 0.04 }}
                className="flex items-center px-3 py-2.5 border-b border-border hover:bg-muted/30 transition-colors cursor-pointer"
              >
                <span className="font-mono text-[11px] text-muted-foreground w-14 shrink-0">{evt.time}</span>
                <div className="flex-1 px-2 min-w-0">
                  <div className="font-medium text-sm text-foreground truncate">{evt.threat}</div>
                  <div className="text-[11px] text-muted-foreground truncate">{evt.camera}</div>
                </div>
                <div className={`w-2 h-2 rounded-full shrink-0 ${STATUS_DOT[evt.status] ?? 'bg-zinc-500'}`} />
              </motion.div>
            ))}
          </div>
        </div>

      </div>
    </motion.div>
  );
}
