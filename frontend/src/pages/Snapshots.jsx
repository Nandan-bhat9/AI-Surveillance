import { useState, useEffect, useCallback, useMemo } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  Image, RefreshCw, AlertCircle, Download, X, Search,
  Trash2, HardDrive, ChevronLeft, ChevronRight, ZoomIn, ZoomOut,
} from "lucide-react";
import ThreatBadge from "../components/ThreatBadge";
import { getFilteredSnapshots, deleteSnapshot, bulkDeleteSnapshots, getStorage } from "../api/api";

const SNAP_BASE = "http://127.0.0.1:5000/api/snapshot-image";

function snapUrl(imagePath) {
  if (!imagePath) return null;
  return `${SNAP_BASE}/${encodeURIComponent(imagePath.split(/[/\\]/).pop())}`;
}

const DATE_FILTERS = [
  { label: "All",        value: null },
  { label: "Today",      value: "today" },
  { label: "Yesterday",  value: "yesterday" },
  { label: "This Week",  value: "week" },
  { label: "This Month", value: "month" },
];
const THREAT_FILTERS = ["All", "CRITICAL", "HIGH", "MEDIUM", "LOW"];
const PER_PAGE_OPTIONS = [12, 24, 48];

function dateRangeFor(preset) {
  const now = new Date();
  const pad = (n) => String(n).padStart(2, "0");
  const fmt = (d) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
  if (!preset) return { date_from: null, date_to: null };
  if (preset === "today") {
    const s = fmt(now);
    return { date_from: s, date_to: s };
  }
  if (preset === "yesterday") {
    const d = new Date(now); d.setDate(d.getDate() - 1);
    const s = fmt(d);
    return { date_from: s, date_to: s };
  }
  if (preset === "week") {
    const d = new Date(now); d.setDate(d.getDate() - 6);
    return { date_from: fmt(d), date_to: fmt(now) };
  }
  if (preset === "month") {
    const d = new Date(now); d.setDate(1);
    return { date_from: fmt(d), date_to: fmt(now) };
  }
  return { date_from: null, date_to: null };
}

// ── Confirm dialog ───────────────────────────────────────────────────────────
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
          <button onClick={onCancel} className="flex-1 py-2 text-xs font-mono uppercase border border-border rounded-lg hover:bg-muted/40 transition-colors text-muted-foreground">Cancel</button>
          <button onClick={onConfirm} className="flex-1 py-2 text-xs font-mono uppercase bg-destructive text-destructive-foreground rounded-lg hover:opacity-90">Confirm</button>
        </div>
      </motion.div>
    </div>
  );
}

// ── Lightbox ─────────────────────────────────────────────────────────────────
function Lightbox({ snap, onClose, onDelete, onDownload }) {
  const [zoom, setZoom] = useState(1);
  const url = snapUrl(snap?.imagePath);

  useEffect(() => setZoom(1), [snap?.id]);

  if (!snap) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/90 backdrop-blur-sm" onClick={onClose}>
      <motion.div
        initial={{ opacity: 0, scale: 0.9 }}
        animate={{ opacity: 1, scale: 1 }}
        className="max-w-4xl w-full mx-4 relative"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="bg-card border border-border rounded-xl overflow-hidden shadow-2xl">
          {/* Header */}
          <div className="flex justify-between items-center px-4 py-3 border-b border-border bg-black/40">
            <span className="font-mono text-xs text-white uppercase tracking-wider">
              Snapshot #{snap.id} · {snap.camera}
            </span>
            <div className="flex items-center gap-2">
              <button onClick={() => setZoom((z) => Math.max(0.5, z - 0.25))} className="p-1 rounded hover:bg-white/10 text-white/70 hover:text-white transition-colors">
                <ZoomOut className="w-4 h-4" />
              </button>
              <span className="text-[10px] font-mono text-white/60 w-10 text-center">{Math.round(zoom * 100)}%</span>
              <button onClick={() => setZoom((z) => Math.min(3, z + 0.25))} className="p-1 rounded hover:bg-white/10 text-white/70 hover:text-white transition-colors">
                <ZoomIn className="w-4 h-4" />
              </button>
              <button onClick={onClose} className="p-1 rounded hover:bg-white/10 text-white/70 hover:text-white transition-colors ml-2">
                <X className="w-4 h-4" />
              </button>
            </div>
          </div>

          {/* Image */}
          <div className="overflow-auto bg-black" style={{ maxHeight: "70vh" }}>
            {url ? (
              <img
                src={url}
                alt={`Snapshot ${snap.id}`}
                style={{ transform: `scale(${zoom})`, transformOrigin: "top left", transition: "transform 0.2s" }}
                className="block"
                onError={(e) => { e.currentTarget.style.display = "none"; }}
              />
            ) : (
              <div className="flex items-center justify-center h-48 text-muted-foreground">
                <Image className="w-12 h-12 opacity-20" />
              </div>
            )}
          </div>

          {/* Footer */}
          <div className="p-4 flex justify-between items-center">
            <div>
              <div className="font-bold text-sm text-foreground">{snap.threat}</div>
              <div className="text-xs text-muted-foreground font-mono mt-0.5">
                {snap.time} · CONF: {snap.confidence}%
                {snap.fileSizeBytes > 0 && ` · ${(snap.fileSizeBytes / 1024).toFixed(1)} KB`}
              </div>
            </div>
            <div className="flex items-center gap-3">
              <ThreatBadge level={snap.severity} />
              <button onClick={() => onDownload(snap)} className="p-2 bg-muted rounded-lg hover:bg-primary/20 hover:text-primary transition-colors cursor-pointer">
                <Download className="w-4 h-4" />
              </button>
              <button onClick={() => onDelete(snap.id)} className="p-2 bg-muted rounded-lg hover:bg-red-500/20 hover:text-red-400 transition-colors cursor-pointer">
                <Trash2 className="w-4 h-4" />
              </button>
            </div>
          </div>
        </div>
      </motion.div>
    </div>
  );
}

// ── Main page ─────────────────────────────────────────────────────────────────
export default function Snapshots() {
  const [snapshots, setSnapshots]     = useState([]);
  const [total,     setTotal]         = useState(0);
  const [loading,   setLoading]       = useState(true);
  const [error,     setError]         = useState(null);
  const [selected,  setSelected]      = useState(null);    // lightbox
  const [selected2, setSelected2]     = useState(new Set()); // multi-select
  const [storage,   setStorage]       = useState(null);
  const [confirmDelete, setConfirmDelete] = useState(null);

  // Filters
  const [searchQuery, setSearchQuery]   = useState("");
  const [datePreset,  setDatePreset]    = useState(null);
  const [threatFilter,setThreatFilter]  = useState("All");
  const [perPage,     setPerPage]       = useState(24);
  const [page,        setPage]          = useState(1);

  const totalPages = Math.max(1, Math.ceil(total / perPage));

  const load = useCallback(async () => {
    setLoading(true);
    try {
      const { date_from, date_to } = dateRangeFor(datePreset);
      const params = { page, per_page: perPage };
      if (searchQuery) params.filename = searchQuery;
      if (threatFilter !== "All") params.threat = threatFilter;
      if (date_from) params.date_from = date_from;
      if (date_to)   params.date_to   = date_to;

      const [{ snapshots: data, total: t }, storageData] = await Promise.all([
        getFilteredSnapshots(params),
        getStorage(),
      ]);
      setSnapshots(data);
      setTotal(t);
      setStorage(storageData);
      setError(null);
    } catch {
      setError("Failed to load snapshots from backend.");
    } finally {
      setLoading(false);
    }
  }, [searchQuery, datePreset, threatFilter, page, perPage]);

  useEffect(() => {
    setPage(1);
  }, [searchQuery, datePreset, threatFilter, perPage]);

  useEffect(() => {
    load();
    const id = setInterval(load, 10000);
    return () => clearInterval(id);
  }, [load]);

  const handleDownload = (snap) => {
    const url = snapUrl(snap.imagePath);
    if (!url) return;
    const a = document.createElement("a");
    a.href = url;
    a.download = `snapshot_${snap.id}.jpg`;
    a.target = "_blank";
    a.click();
  };

  const handleDelete = (id) => {
    setConfirmDelete({ ids: [id], isBulk: false });
  };

  const handleBulkDelete = () => {
    if (selected2.size === 0) return;
    setConfirmDelete({ ids: [...selected2], isBulk: true });
  };

  const confirmDeleteAction = async () => {
    const { ids, isBulk } = confirmDelete;
    if (ids.length === 1 && !isBulk) {
      await deleteSnapshot(ids[0]);
      if (selected?.id === ids[0]) setSelected(null);
    } else {
      await bulkDeleteSnapshots(ids);
      setSelected2(new Set());
    }
    setConfirmDelete(null);
    load();
  };

  const toggleSelect2 = (id) => {
    setSelected2((prev) => {
      const next = new Set(prev);
      next.has(id) ? next.delete(id) : next.add(id);
      return next;
    });
  };

  const storageUsedMB   = storage?.used_mb ?? 0;
  const storageFreeMB   = storage?.free_mb ?? 0;
  const storageTotalGB  = storage?.disk_total_gb ?? 0;
  const storagePct      = storageTotalGB > 0 ? ((storageUsedMB / 1024) / storageTotalGB) * 100 : 0;

  return (
    <>
      {selected && (
        <Lightbox
          snap={selected}
          onClose={() => setSelected(null)}
          onDelete={(id) => { setSelected(null); handleDelete(id); }}
          onDownload={handleDownload}
        />
      )}
      {confirmDelete && (
        <ConfirmDialog
          title={confirmDelete.isBulk ? "Bulk Delete Snapshots" : "Delete Snapshot"}
          message={confirmDelete.isBulk ? `Delete ${confirmDelete.ids.length} snapshot(s)?` : `Delete snapshot #${confirmDelete.ids[0]}?`}
          onConfirm={confirmDeleteAction}
          onCancel={() => setConfirmDelete(null)}
        />
      )}

      <div className="flex flex-col h-full gap-5">
        {/* ── Header ── */}
        <div className="flex items-center justify-between shrink-0 flex-wrap gap-3">
          <div>
            <h1 className="text-2xl font-bold font-mono tracking-widest uppercase flex items-center gap-3">
              <Image className="w-7 h-7 text-primary" />
              Snapshot Gallery
            </h1>
            <p className="text-muted-foreground text-xs mt-1 font-mono">
              {total} snapshot{total !== 1 ? "s" : ""}
            </p>
          </div>
          <div className="flex items-center gap-2">
            {selected2.size > 0 && (
              <button
                onClick={handleBulkDelete}
                className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-mono uppercase bg-red-950/40 border border-red-500/40 text-red-400 rounded-lg hover:bg-red-950/60 transition-colors"
              >
                <Trash2 className="w-3.5 h-3.5" /> Delete {selected2.size}
              </button>
            )}
            <button onClick={load} className="p-2 bg-card border border-border rounded-lg hover:text-primary transition-colors text-muted-foreground cursor-pointer">
              <RefreshCw className={`w-5 h-5 ${loading ? "animate-spin" : ""}`} />
            </button>
          </div>
        </div>

        {/* ── Storage Info ── */}
        {storage && (
          <div className="bg-card border border-border rounded-xl p-4 shrink-0">
            <div className="flex items-center justify-between mb-2">
              <div className="flex items-center gap-2 text-xs font-mono text-muted-foreground uppercase tracking-wider">
                <HardDrive className="w-3.5 h-3.5" />
                Storage
              </div>
              <div className="flex items-center gap-4 text-xs font-mono">
                <span><span className="text-foreground font-medium">{storage.snapshot_count}</span> snapshots</span>
                <span><span className="text-foreground font-medium">{storageUsedMB.toFixed(1)} MB</span> used</span>
                <span><span className="text-foreground font-medium">{storageFreeMB.toFixed(0)} MB</span> free</span>
              </div>
            </div>
            <div className="w-full h-1.5 bg-muted rounded-full overflow-hidden">
              <motion.div
                className={`h-full rounded-full ${storagePct > 85 ? "bg-red-500" : storagePct > 60 ? "bg-yellow-400" : "bg-green-500"}`}
                initial={{ width: 0 }}
                animate={{ width: `${Math.min(100, storagePct)}%` }}
                transition={{ duration: 0.6 }}
              />
            </div>
          </div>
        )}

        {/* ── Search + Filters ── */}
        <div className="flex flex-wrap items-center gap-3 shrink-0">
          {/* Search */}
          <div className="relative group">
            <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground group-focus-within:text-primary transition-colors" />
            <input
              type="search"
              placeholder="Search by filename…"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="bg-card border border-border rounded-lg pl-9 pr-4 py-2 text-xs w-48 outline-none focus:border-primary text-foreground placeholder:text-muted-foreground transition-all"
            />
          </div>

          {/* Date presets */}
          <div className="flex bg-card border border-border rounded-lg p-1 gap-0.5">
            {DATE_FILTERS.map((f) => (
              <button
                key={f.label}
                onClick={() => setDatePreset(f.value)}
                className={`px-2.5 py-1 text-xs font-mono uppercase rounded-md transition-colors ${
                  datePreset === f.value
                    ? "bg-primary text-primary-foreground"
                    : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                }`}
              >
                {f.label}
              </button>
            ))}
          </div>

          {/* Threat filter */}
          <div className="flex bg-card border border-border rounded-lg p-1 gap-0.5">
            {THREAT_FILTERS.map((f) => (
              <button
                key={f}
                onClick={() => setThreatFilter(f)}
                className={`px-2.5 py-1 text-xs font-mono uppercase rounded-md transition-colors ${
                  threatFilter === f
                    ? "bg-primary text-primary-foreground"
                    : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                }`}
              >
                {f}
              </button>
            ))}
          </div>

          {/* Per page */}
          <div className="flex bg-card border border-border rounded-lg p-1 gap-0.5">
            {PER_PAGE_OPTIONS.map((n) => (
              <button
                key={n}
                onClick={() => setPerPage(n)}
                className={`px-2.5 py-1 text-xs font-mono rounded-md transition-colors ${
                  perPage === n
                    ? "bg-primary text-primary-foreground"
                    : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                }`}
              >
                {n}
              </button>
            ))}
          </div>
        </div>

        {/* ── Error ── */}
        {error && (
          <div className="flex items-center gap-3 bg-red-950/60 border border-red-500/40 text-red-300 px-4 py-3 rounded-xl text-sm font-mono shrink-0">
            <AlertCircle className="w-4 h-4 shrink-0" />
            <span className="flex-1">{error}</span>
            <button onClick={load} className="flex items-center gap-1 text-red-200 hover:text-white transition-colors text-xs">
              <RefreshCw className="w-3 h-3" /> Retry
            </button>
          </div>
        )}

        {/* ── Grid ── */}
        <div className="flex-1 overflow-y-auto">
          {loading && (
            <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 xl:grid-cols-6 gap-4">
              {Array.from({ length: perPage }).map((_, i) => (
                <div key={i} className="aspect-video bg-card border border-border rounded-xl animate-pulse" />
              ))}
            </div>
          )}

          {!loading && (
            <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 xl:grid-cols-6 gap-4">
              {snapshots.map((snap, i) => {
                const imgUrl = snap.imageUrl;
                const isSelected = selected2.has(snap.id);
                return (
                  <motion.div
                    key={snap.id}
                    initial={{ opacity: 0, scale: 0.95 }}
                    animate={{ opacity: 1, scale: 1 }}
                    transition={{ delay: i * 0.02 }}
                    className={`cursor-pointer group relative aspect-video bg-black rounded-xl overflow-hidden border transition-all ${
                      isSelected
                        ? "border-primary ring-1 ring-primary"
                        : "border-border hover:border-primary/50"
                    }`}
                  >
                    {/* Click to open lightbox */}
                    <div className="absolute inset-0" onClick={() => setSelected(snap)} />

                    {imgUrl ? (
                      <img
                        src={imgUrl}
                        alt={`Detection: ${snap.threat}`}
                        className="absolute inset-0 w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                        onError={(e) => {
                          // Replace broken img with placeholder div
                          const parent = e.currentTarget.parentElement;
                          e.currentTarget.remove();
                          const ph = document.createElement("div");
                          ph.className = "absolute inset-0 flex flex-col items-center justify-center gap-1 bg-muted/30";
                          ph.innerHTML = `<svg xmlns='http://www.w3.org/2000/svg' width='24' height='24' fill='none' stroke='currentColor' stroke-width='1.5' viewBox='0 0 24 24' class='opacity-30'><rect width='18' height='18' x='3' y='3' rx='2'/><circle cx='8.5' cy='8.5' r='1.5'/><path d='m21 15-5-5L5 21'/></svg><span style='font-size:9px;opacity:0.4;font-family:monospace'>unavailable</span>`;
                          parent?.appendChild(ph);
                        }}
                      />
                    ) : (
                      <div className="absolute inset-0 flex items-center justify-center text-muted-foreground">
                        <Image className="w-8 h-8 opacity-20" />
                      </div>
                    )}

                    <div className="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent pointer-events-none" />

                    {/* Multi-select checkbox */}
                    <button
                      onClick={(e) => { e.stopPropagation(); toggleSelect2(snap.id); }}
                      className={`absolute top-2 left-2 w-5 h-5 rounded border flex items-center justify-center transition-all z-10 ${
                        isSelected
                          ? "bg-primary border-primary"
                          : "bg-black/40 border-white/30 opacity-0 group-hover:opacity-100"
                      }`}
                    >
                      {isSelected && <span className="text-white text-[9px] font-bold">✓</span>}
                    </button>

                    {/* Quick delete */}
                    <button
                      onClick={(e) => { e.stopPropagation(); handleDelete(snap.id); }}
                      className="absolute top-2 right-2 p-1 rounded bg-black/40 border border-white/20 text-white/60 hover:text-red-400 hover:bg-red-950/60 transition-colors opacity-0 group-hover:opacity-100 z-10"
                    >
                      <Trash2 className="w-3 h-3" />
                    </button>

                    <div className="absolute bottom-2 left-2 right-2 z-10">
                      <div className="font-bold text-xs text-white truncate">{snap.threat}</div>
                      <div className="flex justify-between items-center mt-1">
                        <ThreatBadge level={snap.severity} className="scale-90 origin-left" />
                        <span className="text-[10px] font-mono text-white/60">{snap.time}</span>
                      </div>
                    </div>
                  </motion.div>
                );
              })}

              {snapshots.length === 0 && (
                <div className="col-span-6 flex flex-col items-center justify-center h-40 text-muted-foreground gap-2">
                  <Image className="w-10 h-10 opacity-20" />
                  <span className="font-mono text-xs uppercase tracking-widest">No snapshots found</span>
                </div>
              )}
            </div>
          )}
        </div>

        {/* ── Pagination ── */}
        {totalPages > 1 && (
          <div className="flex items-center justify-between shrink-0">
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
        )}
      </div>
    </>
  );
}
