import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Clock3, ShieldAlert, Calendar, Download, Activity } from 'lucide-react';
import ThreatBadge from './ThreatBadge';
import { getEvents } from '../api/api';

const STATUS_DOT = {
  active:        'bg-red-500 animate-pulse shadow-[0_0_8px_rgba(255,59,48,0.8)]',
  investigating: 'bg-yellow-400 shadow-[0_0_8px_rgba(255,176,32,0.8)]',
  resolved:      'bg-green-500',
};

const FILTERS = ['all', 'critical', 'high', 'medium', 'low'];

export default function EventTable() {
  const [filter, setFilter] = useState('all');
  const [events, setEvents] = useState([]);

  useEffect(() => {
    async function loadEvents() {
      try {
        const data = await getEvents();
        setEvents(data);
      } catch (error) {
        console.error('Failed to load events:', error);
      }
    }

    loadEvents();
  }, []);

  const filtered = events.filter(e => filter === 'all' || e.severity === filter);

  return (
    <div className="flex flex-col h-full gap-6">
      {/* Header */}
      <div className="flex items-center justify-between shrink-0">
        <div>
          <h1 className="text-2xl font-bold font-mono tracking-widest uppercase flex items-center gap-3">
            <Activity className="w-7 h-7 text-primary" />
            Event Log
          </h1>
          <p className="text-muted-foreground text-sm mt-1">{events.length} recorded system events today.</p>
        </div>

        <div className="flex items-center gap-3">
          <div className="flex bg-card border border-border rounded-lg p-1">
            {FILTERS.map(f => (
              <button
                key={f}
                onClick={() => setFilter(f)}
                className={`px-3 py-1.5 text-xs font-mono uppercase rounded-md transition-colors ${
                  filter === f
                    ? 'bg-primary text-primary-foreground'
                    : 'text-muted-foreground hover:text-foreground hover:bg-muted/50'
                }`}
              >
                {f}
              </button>
            ))}
          </div>
          <button className="p-2 bg-card border border-border rounded-lg hover:text-primary transition-colors text-muted-foreground">
            <Calendar className="w-5 h-5" />
          </button>
          <button className="p-2 bg-card border border-border rounded-lg hover:text-primary transition-colors text-muted-foreground">
            <Download className="w-5 h-5" />
          </button>
        </div>
      </div>

      {/* Table */}
      <div className="flex-1 bg-card border border-border rounded-xl flex flex-col overflow-hidden">
        {/* Table header */}
        <div className="grid grid-cols-12 gap-4 p-4 border-b border-border bg-muted/20 text-xs font-mono uppercase text-muted-foreground font-bold tracking-wider shrink-0">
          <div className="col-span-2">Time</div>
          <div className="col-span-2">Camera</div>
          <div className="col-span-3">Event Type</div>
          <div className="col-span-2 text-center">Severity</div>
          <div className="col-span-2 text-center">Status</div>
          <div className="col-span-1 text-right">Action</div>
        </div>

        {/* Rows */}
        <div className="flex-1 overflow-y-auto">
          {filtered.map((evt, i) => (
            <motion.div
              key={evt.id}
              initial={{ opacity: 0, x: -10 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: i * 0.03 }}
              className="grid grid-cols-12 gap-4 p-4 border-b border-border hover:bg-muted/30 transition-colors items-center text-sm"
            >
              <div className="col-span-2 flex items-center gap-2 text-muted-foreground font-mono text-xs">
                <Clock3 className="w-3.5 h-3.5 shrink-0" />
                {evt.time}
              </div>
              <div className="col-span-2 text-muted-foreground truncate pr-2 text-xs">{evt.camera}</div>
              <div className="col-span-3 font-medium text-foreground truncate pr-2">{evt.threat}</div>
              <div className="col-span-2 flex justify-center">
                <ThreatBadge level={evt.severity} />
              </div>
              <div className="col-span-2 flex justify-center items-center gap-2">
                <div className={`w-2.5 h-2.5 rounded-full shrink-0 ${STATUS_DOT[evt.status] ?? 'bg-zinc-500'}`} />
                <span className="text-xs uppercase font-mono tracking-wider text-muted-foreground">{evt.status}</span>
              </div>
              <div className="col-span-1 flex justify-end">
                <button className="text-xs font-mono bg-background hover:bg-primary/20 text-foreground hover:text-primary border border-border px-3 py-1.5 rounded transition-colors">
                  VIEW
                </button>
              </div>
            </motion.div>
          ))}

          {filtered.length === 0 && (
            <div className="flex flex-col items-center justify-center h-48 text-muted-foreground">
              <ShieldAlert className="w-12 h-12 mb-4 opacity-20" />
              <p className="font-mono text-sm uppercase tracking-widest">No matching events</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
