import { useState, useEffect, useCallback, useMemo, useRef } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  Clock3, ShieldAlert, Download, Activity, Search, RefreshCw,
  AlertCircle, X, Check, Lock, Trash2, ChevronLeft, ChevronRight,
  FileText, Filter, SortAsc, SlidersHorizontal, Save, CheckSquare,
} from "lucide-react";
import ThreatBadge from "./ThreatBadge";
import {
  getFilteredEvents,
  acknowledgeEvent,
  closeEvent,
  deleteEvent,
  bulkDeleteEvents,
  updateEventNotes,
  exportToCSV,
  exportToJSON,
  getCameras,
} from "../api/api";

const SNAP_BASE = "http://127.0.0.1:5000/api/snapshot-image";

const STATUS_INFO = {
  new:          { dot: "bg-red-500 animate-pulse shadow-[0_0_6px_rgba(255,59,48,0.8)]", label: "New" },
  acknowledged: { dot: "bg-yellow-400",  label: "Acknowledged" },
  closed:       { dot: "bg-green-500",   label: "Closed" },
};

const SEVERITY_FILTERS = ["all", "critical", "high", "medium", "low"];
const STATUS_FILTERS   = ["all", "new", "acknowledged", "closed"];
const CLASS_FILTERS    = [
  { value: "all",         label: "All Types" },
  { value: "violence",    label: "🗣️ Violence" },
  { value: "Handgun",     label: "🔫 Weapon" },
  { value: "fire",        label: "🔥 Fire" },
  { value: "smoke",       label: "⛅ Smoke" },
];
const SORT_OPTIONS = [
  { value: "newest",    label: "Newest First" },
  { value: "oldest",   label: "Oldest First" },
  { value: "conf_high",label: "Highest Confidence" },
  { value: "conf_low", label: "Lowest Confidence" },
  { value: "threat",   label: "Threat Level" },
];
const PER_PAGE_OPTIONS = [10, 25, 50, 100];

// ─── Confirmation Dialog ──────────────────────────────────────────────────────
function ConfirmDialog({ title, message, onConfirm, onCancel }) {
  return (
    <div className="fixed inset-0 z-[80] flex items-center justify-center">
      <div className="absolute inset-0 bg-black/60 backdrop-blur-sm" onClick={onCancel} />
      <motion.div
        initial={{ opacity: 0, scale: 0.92 }}
        animate={{ opacity: 1, scale: 1 }}
        className="relative bg-card border border-border rounded-xl p-6 w-80 shadow-2xl z-10"
      >
        <h3 className="text-sm font-bold font-mono uppercase tracking-widest text-foreground mb-2">{title}</h3>
        <p className="text-sm text-muted-foreground mb-5">{message}</p>
        <div className="flex gap-3">
          <button
            onClick={onCancel}
            className="flex-1 py-2 text-xs font-mono uppercase border border-border rounded-lg hover:bg-muted/40 transition-colors text-muted-foreground"
          >
            Cancel
          </button>
          <button
            onClick={onConfirm}
            className="flex-1 py-2 text-xs font-mono uppercase bg-destructive text-destructive-foreground rounded-lg hover:opacity-90 transition-opacity"
          >
            Confirm
          </button>
        </div>
      </motion.div>
    </div>
  );
}

// ─── Event Detail Modal ───────────────────────────────────────────────────────
function EventDetailModal({ event, onClose, onAcknowledge, onClose2, onDelete, onNotesSaved }) {
  const [notes, setNotes]   = useState(event?.notes ?? "");
  const [saving, setSaving] = useState(false);
  const [saved,  setSaved]  = useState(false);

  useEffect(() => {
    setNotes(event?.notes ?? "");
    setSaved(false);
  }, [event?.id]);

  if (!event) return null;

  const snapUrl = event.image
    ? `${SNAP_BASE}/${encodeURIComponent(event.image.split(/[/\\]/).pop())}`
    : null;

  const handleSaveNotes = async () => {
    setSaving(true);
    await updateEventNotes(event.id, notes);
    setSaving(false);
    setSaved(true);
    onNotesSaved?.(event.id, notes);
    setTimeout(() => setSaved(false), 2000);
  };

  return (
    <div className="fixed inset-0 z-[70] flex items-center justify-center">
      <div className="absolute inset-0 bg-black/70 backdrop-blur-sm" onClick={onClose} />
      <motion.div
        initial={{ opacity: 0, scale: 0.92 }}
        animate={{ opacity: 1, scale: 1 }}
        className="relative bg-card border border-border rounded-xl w-full max-w-lg shadow-2xl z-10 overflow-hidden max-h-[90vh] flex flex-col"
      >
        {/* Header */}
        <div className="flex items-center justify-between px-5 py-4 border-b border-border bg-muted/20 shrink-0">
          <h2 className="text-sm font-bold font-mono uppercase tracking-widest text-foreground">
            Event #{event.id}
          </h2>
          <button onClick={onClose} className="text-muted-foreground hover:text-foreground p-1 transition-colors">
            <X className="w-4 h-4" />
          </button>
        </div>

        <div className="overflow-y-auto flex-1">
          {/* Snapshot */}
          {snapUrl && (
            <div className="relative bg-black">
              <img
                src={snapUrl}
                alt={`Event ${event.id}`}
                className="w-full max-h-52 object-contain"
                onError={(e) => { e.currentTarget.style.display = "none"; }}
              />
              {/* Bounding box overlay indicator */}
              <div className="absolute bottom-2 right-2 text-[10px] font-mono text-white/60 bg-black/50 px-2 py-0.5 rounded">
                {event.bbox?.x1 != null ? `BBox: ${event.bbox.x1},${event.bbox.y1} → ${event.bbox.x2},${event.bbox.y2}` : ""}
              </div>
            </div>
          )}

          <div className="p-5 space-y-3">
            {/* Details grid */}
            <div className="grid grid-cols-2 gap-3">
              {[
                { label: "Time",       value: event.time },
                { label: "Camera",     value: event.camera },
                { label: "Threat",     value: event.threat },
                { label: "Confidence", value: `${event.confidence}%` },
                { label: "Latency",    value: event.processingTimeMs ? `${event.processingTimeMs.toFixed(1)} ms` : "—" },
                { label: "Reviewed By",value: event.reviewedBy || "—" },
              ].map(({ label, value }) => (
                <div key={label} className="bg-background border border-border rounded-lg p-3">
                  <div className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground">{label}</div>
                  <div className="text-sm font-medium text-foreground mt-0.5 truncate">{value}</div>
                </div>
              ))}
            </div>

            {/* Severity + Status */}
            <div className="flex items-center gap-3">
              <ThreatBadge level={event.severity} />
              <div className="flex items-center gap-1.5">
                <div className={`w-2 h-2 rounded-full ${STATUS_INFO[event.status]?.dot ?? "bg-zinc-500"}`} />
                <span className="text-xs font-mono uppercase text-muted-foreground">
                  {STATUS_INFO[event.status]?.label ?? event.status}
                </span>
              </div>
            </div>

            {/* Notes */}
            <div>
              <label className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground mb-1 block">
                Operator Notes
              </label>
              <textarea
                value={notes}
                onChange={(e) => setNotes(e.target.value)}
                rows={3}
                placeholder="Add investigation notes…"
                className="w-full bg-background border border-border rounded-lg px-3 py-2 text-sm text-foreground placeholder:text-muted-foreground outline-none focus:border-primary resize-none transition-colors"
              />
              <button
                onClick={handleSaveNotes}
                disabled={saving}
                className={`mt-2 flex items-center gap-1.5 text-xs font-mono uppercase px-3 py-1.5 rounded-lg transition-colors ${
                  saved
                    ? "bg-green-500/20 text-green-400 border border-green-500/30"
                    : "bg-primary/10 text-primary border border-primary/30 hover:bg-primary/20"
                }`}
              >
                {saved ? <Check className="w-3 h-3" /> : <Save className="w-3 h-3" />}
                {saving ? "Saving…" : saved ? "Saved" : "Save Notes"}
              </button>
            </div>
          </div>
        </div>

        {/* Actions */}
        <div className="flex items-center gap-2 px-5 py-4 border-t border-border bg-muted/10 shrink-0 flex-wrap">
          {event.status === "new" && (
            <button
              onClick={() => onAcknowledge(event.id)}
              className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-mono uppercase border border-yellow-500/50 text-yellow-400 rounded-lg hover:bg-yellow-500/10 transition-colors"
            >
              <Check className="w-3.5 h-3.5" /> Acknowledge
            </button>
          )}
          {event.status !== "closed" && (
            <button
              onClick={() => onClose2(event.id)}
              className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-mono uppercase border border-green-500/50 text-green-400 rounded-lg hover:bg-green-500/10 transition-colors"
            >
              <Lock className="w-3.5 h-3.5" /> Close
            </button>
          )}
          <button
            onClick={() => onDelete(event.id)}
            className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-mono uppercase border border-red-500/50 text-red-400 rounded-lg hover:bg-red-500/10 transition-colors ml-auto"
          >
            <Trash2 className="w-3.5 h-3.5" /> Delete
          </button>
        </div>
      </motion.div>
    </div>
  );
}

// ─── Main EventTable ──────────────────────────────────────────────────────────
export default function EventTable({ initialFilter = "all", initialStatus = "all" }) {
  // Filter state
  const [severityFilter, setSeverityFilter] = useState(initialFilter);
  const [statusFilter,   setStatusFilter]   = useState(initialStatus);
  const [classFilter,    setClassFilter]    = useState("all");   // detection type
  const [searchQuery,    setSearchQuery]     = useState("");
  const [dateFrom,       setDateFrom]        = useState("");
  const [dateTo,         setDateTo]          = useState("");
  const [sortBy,         setSortBy]          = useState("newest");
  const [perPage,        setPerPage]         = useState(25);
  const [page,           setPage]            = useState(1);
  const [showFilters,    setShowFilters]     = useState(false);

  // Data state
  const [events,       setEvents]       = useState([]);
  const [total,        setTotal]        = useState(0);
  const [loading,      setLoading]      = useState(true);
  const [error,        setError]        = useState(null);
  const [lastUpdated,  setLastUpdated]  = useState(null);

  // UI state
  const [selectedEvent,  setSelectedEvent]  = useState(null);
  const [selected,       setSelected]       = useState(new Set());
  const [confirmDelete,  setConfirmDelete]  = useState(null);   // {ids, isBulk}
  const [cameras,        setCameras]        = useState([]);

  const totalPages = Math.max(1, Math.ceil(total / perPage));

  const loadEvents = useCallback(async () => {
    try {
      const params = {
        sort: sortBy,
        page,
        per_page: perPage,
      };
      if (severityFilter !== "all") params.threat = severityFilter;
      if (statusFilter   !== "all") params.status = statusFilter;
      if (classFilter    !== "all") params.class  = classFilter;
      if (dateFrom) params.date_from = dateFrom;
      if (dateTo)   params.date_to   = dateTo;

      const { events: data, total: t } = await getFilteredEvents(params);
      // Client-side search filter
      const q = searchQuery.toLowerCase().trim();
      const filtered = q
        ? data.filter((e) =>
            e.threat?.toLowerCase().includes(q) ||
            e.camera?.toLowerCase().includes(q) ||
            String(e.id).includes(q)
          )
        : data;
      setEvents(filtered);
      setTotal(q ? filtered.length : t);
      setError(null);
      setLastUpdated(new Date());
    } catch {
      setError("Failed to load events from backend.");
    } finally {
      setLoading(false);
    }
  }, [severityFilter, statusFilter, searchQuery, dateFrom, dateTo, sortBy, page, perPage]);

  useEffect(() => {
    setLoading(true);
    setPage(1);
  }, [severityFilter, statusFilter, classFilter, dateFrom, dateTo, sortBy, perPage, searchQuery]);

  useEffect(() => {
    loadEvents();
    const id = setInterval(loadEvents, 5000);
    return () => clearInterval(id);
  }, [loadEvents]);

  useEffect(() => {
    getCameras().then(setCameras).catch(() => {});
  }, []);

  // Selection
  const allSelected = events.length > 0 && events.every((e) => selected.has(e.id));
  const toggleSelectAll = () => {
    if (allSelected) setSelected(new Set());
    else setSelected(new Set(events.map((e) => e.id)));
  };
  const toggleSelect = (id) => {
    setSelected((prev) => {
      const next = new Set(prev);
      next.has(id) ? next.delete(id) : next.add(id);
      return next;
    });
  };

  // Actions
  const handleAcknowledge = async (id) => {
    await acknowledgeEvent(id);
    setSelectedEvent((e) => e?.id === id ? { ...e, status: "acknowledged" } : e);
    loadEvents();
  };

  const handleClose = async (id) => {
    await closeEvent(id);
    setSelectedEvent((e) => e?.id === id ? { ...e, status: "closed" } : e);
    loadEvents();
  };

  const handleDelete = (id) => {
    setConfirmDelete({ ids: [id], isBulk: false });
  };

  const handleBulkDelete = () => {
    if (selected.size === 0) return;
    setConfirmDelete({ ids: [...selected], isBulk: true });
  };

  const confirmDeleteAction = async () => {
    const { ids, isBulk } = confirmDelete;
    if (ids.length === 1 && !isBulk) {
      await deleteEvent(ids[0]);
      if (selectedEvent?.id === ids[0]) setSelectedEvent(null);
    } else {
      await bulkDeleteEvents(ids);
      setSelected(new Set());
      if (selectedEvent && ids.includes(selectedEvent.id)) setSelectedEvent(null);
    }
    setConfirmDelete(null);
    loadEvents();
  };

  const handleNotesSaved = (id, notes) => {
    setEvents((prev) => prev.map((e) => e.id === id ? { ...e, notes } : e));
    if (selectedEvent?.id === id) setSelectedEvent((e) => ({ ...e, notes }));
  };

  const handleExportCSV  = () => exportToCSV(events);
  const handleExportJSON = () => exportToJSON(events);

  const lastUpdatedStr = lastUpdated
    ? lastUpdated.toLocaleTimeString("en-US", { hour12: false })
    : null;

  return (
    <>
      {/* Modals */}
      {selectedEvent && (
        <EventDetailModal
          event={selectedEvent}
          onClose={() => setSelectedEvent(null)}
          onAcknowledge={handleAcknowledge}
          onClose2={handleClose}
          onDelete={handleDelete}
          onNotesSaved={handleNotesSaved}
        />
      )}
      {confirmDelete && (
        <ConfirmDialog
          title={confirmDelete.isBulk ? "Bulk Delete Events" : "Delete Event"}
          message={
            confirmDelete.isBulk
              ? `Permanently delete ${confirmDelete.ids.length} selected event(s)?`
              : `Delete event #${confirmDelete.ids[0]}?`
          }
          onConfirm={confirmDeleteAction}
          onCancel={() => setConfirmDelete(null)}
        />
      )}

      <div className="flex flex-col h-full gap-4">
        {/* ── Header ── */}
        <div className="flex items-center justify-between shrink-0 flex-wrap gap-4">
          <div>
            <h1 className="text-2xl font-bold font-mono tracking-widest uppercase flex items-center gap-3">
              <Activity className="w-7 h-7 text-primary" />
              Event Log
            </h1>
            <p className="text-muted-foreground text-xs mt-1 font-mono">
              {total} event{total !== 1 ? "s" : ""}
              {lastUpdatedStr && <span className="ml-2 text-muted-foreground/60">· Updated {lastUpdatedStr}</span>}
            </p>
          </div>

          <div className="flex items-center gap-2 flex-wrap">
            {/* Search */}
            <div className="relative group">
              <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground group-focus-within:text-primary transition-colors" />
              <input
                type="search"
                placeholder="Search…"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="bg-card border border-border rounded-lg pl-9 pr-4 py-2 text-xs w-36 focus:w-48 transition-all outline-none focus:border-primary text-foreground placeholder:text-muted-foreground"
              />
            </div>

            {/* Filter toggle */}
            <button
              onClick={() => setShowFilters((v) => !v)}
              className={`flex items-center gap-1.5 px-3 py-2 text-xs font-mono uppercase border rounded-lg transition-colors ${
                showFilters
                  ? "border-primary text-primary bg-primary/10"
                  : "border-border text-muted-foreground hover:text-foreground bg-card"
              }`}
            >
              <SlidersHorizontal className="w-3.5 h-3.5" />
              Filters
            </button>

            {/* Sort */}
            <select
              value={sortBy}
              onChange={(e) => setSortBy(e.target.value)}
              className="bg-card border border-border rounded-lg px-3 py-2 text-xs font-mono text-foreground outline-none focus:border-primary cursor-pointer"
            >
              {SORT_OPTIONS.map((o) => (
                <option key={o.value} value={o.value}>{o.label}</option>
              ))}
            </select>

            {/* Refresh */}
            <button
              onClick={loadEvents}
              className="p-2 bg-card border border-border rounded-lg hover:text-primary transition-colors text-muted-foreground cursor-pointer"
            >
              <RefreshCw className={`w-4 h-4 ${loading ? "animate-spin" : ""}`} />
            </button>

            {/* Export */}
            <div className="flex border border-border rounded-lg overflow-hidden">
              <button
                onClick={handleExportCSV}
                className="px-3 py-2 text-xs font-mono uppercase bg-card text-muted-foreground hover:text-primary hover:bg-muted/40 transition-colors border-r border-border"
                title="Export CSV"
              >
                CSV
              </button>
              <button
                onClick={handleExportJSON}
                className="px-3 py-2 text-xs font-mono uppercase bg-card text-muted-foreground hover:text-primary hover:bg-muted/40 transition-colors"
                title="Export JSON"
              >
                JSON
              </button>
            </div>

            {/* Bulk delete */}
            {selected.size > 0 && (
              <button
                onClick={handleBulkDelete}
                className="flex items-center gap-1.5 px-3 py-2 text-xs font-mono uppercase bg-red-950/40 border border-red-500/40 text-red-400 rounded-lg hover:bg-red-950/60 transition-colors"
              >
                <Trash2 className="w-3.5 h-3.5" />
                Delete {selected.size}
              </button>
            )}
          </div>
        </div>

        {/* ── Filter Panel ── */}
        <AnimatePresence>
          {showFilters && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: "auto" }}
              exit={{ opacity: 0, height: 0 }}
              className="overflow-hidden shrink-0"
            >
              <div className="bg-card border border-border rounded-xl p-4 flex flex-wrap gap-4">
                {/* Severity */}
                <div>
                  <label className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground block mb-1.5">Severity</label>
                  <div className="flex bg-background border border-border rounded-lg p-1 gap-0.5">
                    {SEVERITY_FILTERS.map((f) => (
                      <button
                        key={f}
                        onClick={() => setSeverityFilter(f)}
                        className={`px-2.5 py-1 text-xs font-mono uppercase rounded-md transition-colors ${
                          severityFilter === f
                            ? "bg-primary text-primary-foreground"
                            : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                        }`}
                      >
                        {f}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Status */}
                <div>
                  <label className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground block mb-1.5">Status</label>
                  <div className="flex bg-background border border-border rounded-lg p-1 gap-0.5">
                    {STATUS_FILTERS.map((f) => (
                      <button
                        key={f}
                        onClick={() => setStatusFilter(f)}
                        className={`px-2.5 py-1 text-xs font-mono uppercase rounded-md transition-colors ${
                          statusFilter === f
                            ? "bg-primary text-primary-foreground"
                            : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                        }`}
                      >
                        {f}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Date range */}
                <div>
                  <label className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground block mb-1.5">Date From</label>
                  <input
                    type="date"
                    value={dateFrom}
                    onChange={(e) => setDateFrom(e.target.value)}
                    className="bg-background border border-border rounded-lg px-3 py-1.5 text-xs text-foreground outline-none focus:border-primary"
                  />
                </div>
                <div>
                  <label className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground block mb-1.5">Date To</label>
                  <input
                    type="date"
                    value={dateTo}
                    onChange={(e) => setDateTo(e.target.value)}
                    className="bg-background border border-border rounded-lg px-3 py-1.5 text-xs text-foreground outline-none focus:border-primary"
                  />
                </div>

                {/* Detection Type */}
                <div>
                  <label className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground block mb-1.5">Detection Type</label>
                  <div className="flex bg-background border border-border rounded-lg p-1 gap-0.5 flex-wrap">
                    {CLASS_FILTERS.map((f) => (
                      <button
                        key={f.value}
                        onClick={() => setClassFilter(f.value)}
                        className={`px-2.5 py-1 text-xs font-mono rounded-md transition-colors whitespace-nowrap ${
                          classFilter === f.value
                            ? "bg-primary text-primary-foreground"
                            : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                        }`}
                      >
                        {f.label}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Per page */}
                <div>
                  <label className="text-[10px] font-mono uppercase tracking-wider text-muted-foreground block mb-1.5">Per Page</label>
                  <select
                    value={perPage}
                    onChange={(e) => setPerPage(Number(e.target.value))}
                    className="bg-background border border-border rounded-lg px-3 py-1.5 text-xs text-foreground outline-none focus:border-primary"
                  >
                    {PER_PAGE_OPTIONS.map((n) => (
                      <option key={n} value={n}>{n}</option>
                    ))}
                  </select>
                </div>

                <button
                  onClick={() => {
                    setSeverityFilter("all");
                    setStatusFilter("all");
                    setClassFilter("all");
                    setDateFrom("");
                    setDateTo("");
                    setSearchQuery("");
                  }}
                  className="self-end px-3 py-1.5 text-xs font-mono uppercase text-muted-foreground border border-border rounded-lg hover:text-foreground hover:bg-muted/40 transition-colors"
                >
                  Clear
                </button>
              </div>
            </motion.div>
          )}
        </AnimatePresence>

        {/* ── Error ── */}
        {error && (
          <div className="flex items-center gap-3 bg-red-950/60 border border-red-500/40 text-red-300 px-4 py-3 rounded-xl text-sm font-mono shrink-0">
            <AlertCircle className="w-4 h-4 shrink-0" />
            <span className="flex-1">{error}</span>
            <button onClick={loadEvents} className="flex items-center gap-1 text-red-200 hover:text-white transition-colors text-xs">
              <RefreshCw className="w-3 h-3" /> Retry
            </button>
          </div>
        )}

        {/* ── Table ── */}
        <div className="flex-1 bg-card border border-border rounded-xl flex flex-col overflow-hidden">
          {/* Column headers */}
          <div className="grid grid-cols-12 gap-3 px-4 py-3 border-b border-border bg-muted/20 text-[10px] font-mono uppercase text-muted-foreground font-bold tracking-wider shrink-0">
            <div className="col-span-1 flex items-center">
              <button onClick={toggleSelectAll} className="p-0.5 text-muted-foreground hover:text-foreground transition-colors">
                <CheckSquare className={`w-3.5 h-3.5 ${allSelected ? "text-primary" : ""}`} />
              </button>
            </div>
            <div className="col-span-2">Time</div>
            <div className="col-span-2">Camera</div>
            <div className="col-span-2">Event Type</div>
            <div className="col-span-2 text-center">Severity</div>
            <div className="col-span-2 text-center">Status</div>
            <div className="col-span-1 text-right">Action</div>
          </div>

          <div className="flex-1 overflow-y-auto">
            {/* Skeleton */}
            {loading && (
              <div className="space-y-0">
                {Array.from({ length: 8 }).map((_, i) => (
                  <div key={i} className="grid grid-cols-12 gap-3 px-4 py-3 border-b border-border/60 animate-pulse">
                    {[1, 2, 2, 2, 2, 2, 1].map((cols, j) => (
                      <div key={j} className={`col-span-${cols} h-5 bg-muted rounded`} />
                    ))}
                  </div>
                ))}
              </div>
            )}

            {!loading && events.map((evt, i) => {
              const statusInfo = STATUS_INFO[evt.status] ?? STATUS_INFO.new;
              const isSelected = selected.has(evt.id);
              return (
                <motion.div
                  key={evt.id}
                  initial={{ opacity: 0, x: -10 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: i * 0.02 }}
                  className={`grid grid-cols-12 gap-3 px-4 py-3 border-b border-border hover:bg-muted/20 transition-colors items-center text-sm ${
                    isSelected ? "bg-primary/5 border-primary/20" : ""
                  }`}
                >
                  <div className="col-span-1">
                    <input
                      type="checkbox"
                      checked={isSelected}
                      onChange={() => toggleSelect(evt.id)}
                      className="accent-primary w-3.5 h-3.5 cursor-pointer"
                    />
                  </div>
                  <div className="col-span-2 flex items-center gap-1.5 text-muted-foreground font-mono text-xs">
                    <Clock3 className="w-3 h-3 shrink-0" />
                    {evt.time}
                  </div>
                  <div className="col-span-2 text-muted-foreground truncate text-xs">{evt.camera}</div>
                  <div className="col-span-2 font-medium text-foreground truncate">{evt.threat}</div>
                  <div className="col-span-2 flex justify-center">
                    <ThreatBadge level={evt.severity} />
                  </div>
                  <div className="col-span-2 flex justify-center items-center gap-1.5">
                    <div className={`w-2 h-2 rounded-full shrink-0 ${statusInfo.dot}`} />
                    <span className="text-xs uppercase font-mono tracking-wider text-muted-foreground">{statusInfo.label}</span>
                  </div>
                  <div className="col-span-1 flex justify-end gap-1">
                    <button
                      onClick={() => setSelectedEvent(evt)}
                      className="text-[10px] font-mono bg-background hover:bg-primary/20 text-foreground hover:text-primary border border-border px-2 py-1 rounded transition-colors cursor-pointer"
                    >
                      VIEW
                    </button>
                  </div>
                </motion.div>
              );
            })}

            {!loading && events.length === 0 && (
              <div className="flex flex-col items-center justify-center h-48 text-muted-foreground">
                <ShieldAlert className="w-12 h-12 mb-4 opacity-20" />
                <p className="font-mono text-sm uppercase tracking-widest">No matching events</p>
              </div>
            )}
          </div>

          {/* ── Pagination ── */}
          <div className="flex items-center justify-between px-4 py-3 border-t border-border bg-muted/10 shrink-0">
            <span className="text-xs font-mono text-muted-foreground">
              Page {page} of {totalPages} · {total} total
            </span>
            <div className="flex items-center gap-2">
              <button
                onClick={() => setPage((p) => Math.max(1, p - 1))}
                disabled={page === 1}
                className="p-1.5 rounded-lg border border-border hover:bg-muted/40 disabled:opacity-30 disabled:cursor-not-allowed transition-colors"
              >
                <ChevronLeft className="w-4 h-4" />
              </button>

              {Array.from({ length: Math.min(5, totalPages) }, (_, i) => {
                const start = Math.max(1, Math.min(page - 2, totalPages - 4));
                const p = start + i;
                return p <= totalPages ? (
                  <button
                    key={p}
                    onClick={() => setPage(p)}
                    className={`w-7 h-7 text-xs font-mono rounded-lg border transition-colors ${
                      p === page
                        ? "bg-primary text-primary-foreground border-primary"
                        : "border-border text-muted-foreground hover:text-foreground hover:bg-muted/40"
                    }`}
                  >
                    {p}
                  </button>
                ) : null;
              })}

              <button
                onClick={() => setPage((p) => Math.min(totalPages, p + 1))}
                disabled={page >= totalPages}
                className="p-1.5 rounded-lg border border-border hover:bg-muted/40 disabled:opacity-30 disabled:cursor-not-allowed transition-colors"
              >
                <ChevronRight className="w-4 h-4" />
              </button>
            </div>
          </div>
        </div>
      </div>
    </>
  );
}
