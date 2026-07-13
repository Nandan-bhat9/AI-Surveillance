import { useState, useEffect, useCallback, useMemo } from 'react';
import { motion } from 'framer-motion';
import {
  Clock3, ShieldAlert, Download, Activity, Search, RefreshCw, AlertCircle,
} from 'lucide-react';
import ThreatBadge from './ThreatBadge';
import { getEvents } from '../api/api';

const STATUS_DOT = {
  active:        'bg-red-500 animate-pulse shadow-[0_0_8px_rgba(255,59,48,0.8)]',
  investigating: 'bg-yellow-400 shadow-[0_0_8px_rgba(255,176,32,0.8)]',
  resolved:      'bg-green-500',
};

const SEVERITY_FILTERS = ['all', 'critical', 'high', 'medium', 'low'];

// -----------------------------------------------
// CSV export helper
// -----------------------------------------------
function exportToCSV(events) {
  const headers = ['ID', 'Time', 'Camera', 'Threat', 'Severity', 'Status', 'Confidence (%)'];
  const rows = events.map(e => [
    e.id,
    e.time,
    e.camera,
    e.threat,
    e.severity,
    e.status,
    e.confidence,
  ]);

  const csv = [headers, ...rows]
    .map(row => row.map(cell => `"${String(cell ?? '').replace(/"/g, '""')}"`).join(','))
    .join('\n');

  const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = `events_${new Date().toISOString().slice(0, 10)}.csv`;
  link.click();
  URL.revokeObjectURL(url);
}

// -----------------------------------------------
// Event detail modal
// -----------------------------------------------
function EventDetailModal({ event, onClose }) {
  if (!event) return null;
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center">
      <div className="absolute inset-0 bg-black/70 backdrop-blur-sm" onClick={onClose} />
      <motion.div
        initial={{ opacity: 0, scale: 0.92 }}
        animate={{ opacity: 1, scale: 1 }}
        className="relative bg-card border border-border rounded-xl p-6 w-full max-w-md shadow-2xl z-10"
      >
        <div className="flex justify-between items-start mb-4">
          <h2 className="text-sm font-bold font-mono uppercase tracking-widest text-foreground">
            Event Detail
          </h2>
          <button
            onClick={onClose}
            className="text-muted-foreground hover:text-foreground transition-colors text-lg leading-none"
          >
            ✕
          </button>
        </div>

        <div className="space-y-3 text-sm">
          <Row label="Event ID" value={`#${event.id}`} />
          <Row label="Time" value={event.time} />
          <Row label="Camera" value={event.camera} />
          <Row label="Threat Type" value={event.threat} />
          <Row label="Severity">
            <ThreatBadge level={event.severity} />
          </Row>
          <Row label="Status" value={event.status} />
          <Row label="Confidence" value={`${event.confidence}%`} />
          {event.image && (
            <div>
              <span className="text-xs font-mono uppercase text-muted-foreground">Snapshot</span>
              <img
                src={`http://127.0.0.1:5000/api/snapshots/${event.image.split(/[/\\]/).pop()}`}
                alt="Event snapshot"
                className="mt-2 w-full rounded-lg border border-border object-cover max-h-48"
                onError={e => { e.currentTarget.style.display = 'none'; }}
              />
            </div>
          )}
        </div>
      </motion.div>
    </div>
  );
}

function Row({ label, value, children }) {
  return (
    <div className="flex justify-between items-center">
      <span className="text-xs font-mono uppercase text-muted-foreground">{label}</span>
      {children ?? <span className="font-medium text-foreground">{value}</span>}
    </div>
  );
}

// -----------------------------------------------
// EventTable component
// -----------------------------------------------
export default function EventTable() {
  const [severityFilter, setSeverityFilter] = useState('all');
  const [searchQuery, setSearchQuery] = useState('');
  const [events, setEvents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [selectedEvent, setSelectedEvent] = useState(null);

  const loadEvents = useCallback(async () => {
    try {
      const data = await getEvents();
      setEvents(data);
      setError(null);
    } catch {
      setError('Failed to load events from backend.');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadEvents();
    // Auto-refresh every 5 seconds so live detections appear without manual refresh
    const id = setInterval(loadEvents, 5000);
    return () => clearInterval(id);
  }, [loadEvents]);

  // Memoised filtering: apply both severity filter and search query
  const filtered = useMemo(() => {
    const q = searchQuery.toLowerCase().trim();
    return events.filter(e => {
      const matchesSeverity = severityFilter === 'all' || e.severity === severityFilter;
      const matchesSearch = !q || (
        e.threat.toLowerCase().includes(q) ||
        e.camera.toLowerCase().includes(q) ||
        e.status.toLowerCase().includes(q) ||
        String(e.id).includes(q)
      );
      return matchesSeverity && matchesSearch;
    });
  }, [events, severityFilter, searchQuery]);

  const handleExportCSV = useCallback(() => exportToCSV(filtered), [filtered]);

  return (
    <>
      {selectedEvent && (
        <EventDetailModal event={selectedEvent} onClose={() => setSelectedEvent(null)} />
      )}

      <div className="flex flex-col h-full gap-6">
        {/* Header */}
        <div className="flex items-center justify-between shrink-0 flex-wrap gap-4">
          <div>
            <h1 className="text-2xl font-bold font-mono tracking-widest uppercase flex items-center gap-3">
              <Activity className="w-7 h-7 text-primary" />
              Event Log
            </h1>
            <p className="text-muted-foreground text-sm mt-1">
              {events.length} recorded system event{events.length !== 1 ? 's' : ''}.
              {filtered.length !== events.length && ` Showing ${filtered.length} filtered.`}
            </p>
          </div>

          <div className="flex items-center gap-3 flex-wrap">
            {/* Search input */}
            <div className="relative group">
              <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground group-focus-within:text-primary transition-colors" />
              <input
                type="search"
                placeholder="Search events…"
                value={searchQuery}
                onChange={e => setSearchQuery(e.target.value)}
                className="bg-card border border-border rounded-lg pl-9 pr-4 py-2 text-xs w-44 focus:w-56 transition-all outline-none focus:border-primary text-foreground placeholder:text-muted-foreground"
              />
            </div>

            {/* Severity filters */}
            <div className="flex bg-card border border-border rounded-lg p-1">
              {SEVERITY_FILTERS.map(f => (
                <button
                  key={f}
                  onClick={() => setSeverityFilter(f)}
                  className={`px-3 py-1.5 text-xs font-mono uppercase rounded-md transition-colors ${
                    severityFilter === f
                      ? 'bg-primary text-primary-foreground'
                      : 'text-muted-foreground hover:text-foreground hover:bg-muted/50'
                  }`}
                >
                  {f}
                </button>
              ))}
            </div>

            {/* Refresh */}
            <button
              onClick={loadEvents}
              title="Refresh events"
              className="p-2 bg-card border border-border rounded-lg hover:text-primary transition-colors text-muted-foreground"
            >
              <RefreshCw className={`w-5 h-5 ${loading ? 'animate-spin' : ''}`} />
            </button>

            {/* Export CSV */}
            <button
              onClick={handleExportCSV}
              title="Export filtered events as CSV"
              className="p-2 bg-card border border-border rounded-lg hover:text-primary transition-colors text-muted-foreground"
            >
              <Download className="w-5 h-5" />
            </button>
          </div>
        </div>

        {/* Error banner */}
        {error && (
          <div className="flex items-center gap-3 bg-red-950/60 border border-red-500/40 text-red-300 px-4 py-3 rounded-xl text-sm font-mono shrink-0">
            <AlertCircle className="w-4 h-4 shrink-0" />
            <span className="flex-1">{error}</span>
            <button
              onClick={loadEvents}
              className="flex items-center gap-1 text-red-200 hover:text-white transition-colors text-xs"
            >
              <RefreshCw className="w-3 h-3" /> Retry
            </button>
          </div>
        )}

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
            {loading && (
              <div className="flex items-center justify-center h-32 text-muted-foreground gap-2">
                <RefreshCw className="w-4 h-4 animate-spin" />
                <span className="font-mono text-xs uppercase tracking-widest">Loading events…</span>
              </div>
            )}

            {!loading && filtered.map((evt, i) => (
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
                  <button
                    onClick={() => setSelectedEvent(evt)}
                    className="text-xs font-mono bg-background hover:bg-primary/20 text-foreground hover:text-primary border border-border px-3 py-1.5 rounded transition-colors"
                  >
                    VIEW
                  </button>
                </div>
              </motion.div>
            ))}

            {!loading && filtered.length === 0 && (
              <div className="flex flex-col items-center justify-center h-48 text-muted-foreground">
                <ShieldAlert className="w-12 h-12 mb-4 opacity-20" />
                <p className="font-mono text-sm uppercase tracking-widest">No matching events</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </>
  );
}
