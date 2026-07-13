import { useEffect, useState, useCallback, useMemo } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { List, RefreshCw, AlertCircle, X, PlusCircle } from "lucide-react";

import CameraCard from "../components/CameraCard";
import { getCameras } from "../api/api";

const FILTERS = ["all", "online", "warning", "offline"];

// -----------------------------------------------
// Add Camera Dialog
// -----------------------------------------------
function AddCameraDialog({ open, onClose }) {
  const [form, setForm] = useState({ name: "", type: "IP Camera", url: "" });
  const [submitted, setSubmitted] = useState(false);

  if (!open) return null;

  const handleSubmit = (e) => {
    e.preventDefault();
    // The backend doesn't support POST /cameras yet — show confirmation
    setSubmitted(true);
    setTimeout(() => {
      setSubmitted(false);
      onClose();
    }, 1500);
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center">
      {/* Backdrop */}
      <div
        className="absolute inset-0 bg-black/70 backdrop-blur-sm"
        onClick={onClose}
      />
      <motion.div
        initial={{ opacity: 0, scale: 0.92 }}
        animate={{ opacity: 1, scale: 1 }}
        exit={{ opacity: 0, scale: 0.92 }}
        className="relative bg-card border border-border rounded-xl p-6 w-full max-w-md shadow-2xl z-10"
      >
        <div className="flex justify-between items-center mb-6">
          <h2 className="text-sm font-bold font-mono uppercase tracking-widest text-foreground flex items-center gap-2">
            <PlusCircle className="w-4 h-4 text-primary" />
            Add Camera
          </h2>
          <button
            onClick={onClose}
            className="p-1 rounded hover:bg-muted/50 transition-colors text-muted-foreground hover:text-foreground"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {submitted ? (
          <div className="text-center py-6 text-green-400 font-mono text-sm uppercase tracking-widest">
            ✓ Camera added (backend integration pending)
          </div>
        ) : (
          <form onSubmit={handleSubmit} className="space-y-4">
            <div>
              <label className="block text-xs font-mono uppercase text-muted-foreground mb-1">
                Camera Name
              </label>
              <input
                type="text"
                required
                placeholder="e.g. Entrance Cam"
                value={form.name}
                onChange={e => setForm(f => ({ ...f, name: e.target.value }))}
                className="w-full bg-background border border-border rounded-md px-3 py-2 text-sm focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary transition-all"
              />
            </div>
            <div>
              <label className="block text-xs font-mono uppercase text-muted-foreground mb-1">
                Type
              </label>
              <select
                value={form.type}
                onChange={e => setForm(f => ({ ...f, type: e.target.value }))}
                className="w-full bg-background border border-border rounded-md px-3 py-2 text-sm focus:border-primary focus:outline-none transition-all"
              >
                <option>IP Camera</option>
                <option>Webcam</option>
                <option>RTSP Stream</option>
                <option>USB Camera</option>
              </select>
            </div>
            <div>
              <label className="block text-xs font-mono uppercase text-muted-foreground mb-1">
                Stream URL / Device Index
              </label>
              <input
                type="text"
                placeholder="rtsp://... or 0 for webcam"
                value={form.url}
                onChange={e => setForm(f => ({ ...f, url: e.target.value }))}
                className="w-full bg-background border border-border rounded-md px-3 py-2 text-sm focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary transition-all"
              />
            </div>
            <div className="flex justify-end gap-3 pt-2">
              <button
                type="button"
                onClick={onClose}
                className="px-4 py-2 text-xs font-mono uppercase text-muted-foreground hover:text-foreground border border-border rounded-md transition-colors"
              >
                Cancel
              </button>
              <button
                type="submit"
                className="px-4 py-2 text-xs font-mono uppercase bg-primary text-primary-foreground rounded-md hover:bg-primary/90 transition-colors shadow-[0_0_12px_rgba(229,9,20,0.3)]"
              >
                Add Camera
              </button>
            </div>
          </form>
        )}
      </motion.div>
    </div>
  );
}

// -----------------------------------------------
// Cameras page
// -----------------------------------------------
export default function Cameras() {
  const [filter, setFilter] = useState("all");
  const [cameras, setCameras] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [dialogOpen, setDialogOpen] = useState(false);

  const loadCameras = useCallback(async () => {
    try {
      const data = await getCameras();
      setCameras(data);
      setError(null);
    } catch {
      setError("Failed to load cameras from backend.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadCameras();
  }, [loadCameras]);

  const filtered = useMemo(
    () => cameras.filter(cam => filter === "all" || cam.status === filter),
    [cameras, filter]
  );

  return (
    <>
      <AnimatePresence>
        {dialogOpen && (
          <AddCameraDialog open={dialogOpen} onClose={() => setDialogOpen(false)} />
        )}
      </AnimatePresence>

      <div className="flex flex-col h-full gap-6">
        {/* Header */}
        <div className="flex items-center justify-between shrink-0">
          <div>
            <h1 className="text-2xl font-bold font-mono tracking-widest uppercase">
              Live Cameras
            </h1>
            <p className="text-muted-foreground text-sm mt-1">
              Monitoring {cameras.length} video stream{cameras.length !== 1 ? "s" : ""} across all sectors.
            </p>
          </div>

          <div className="flex items-center gap-4">
            {/* Status filters */}
            <div className="flex bg-card border border-border rounded-lg p-1">
              {FILTERS.map(f => (
                <button
                  key={f}
                  onClick={() => setFilter(f)}
                  className={`px-4 py-1.5 text-xs font-mono uppercase rounded-md transition-colors ${
                    filter === f
                      ? "bg-primary text-primary-foreground"
                      : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                  }`}
                >
                  {f}
                </button>
              ))}
            </div>

            {/* Refresh */}
            <button
              onClick={loadCameras}
              title="Refresh cameras"
              className="p-2 bg-card border border-border rounded-lg hover:border-primary/50 hover:text-primary transition-colors text-muted-foreground"
            >
              <RefreshCw className={`w-4 h-4 ${loading ? "animate-spin" : ""}`} />
            </button>

            {/* Add Camera */}
            <button
              onClick={() => setDialogOpen(true)}
              className="flex items-center gap-2 bg-card border border-border hover:border-primary/50 hover:text-primary transition-colors px-4 py-2 rounded-lg text-sm font-medium"
            >
              <List className="w-4 h-4" />
              Add Camera
            </button>
          </div>
        </div>

        {/* Error banner */}
        {error && (
          <div className="flex items-center gap-3 bg-red-950/60 border border-red-500/40 text-red-300 px-4 py-3 rounded-xl text-sm font-mono">
            <AlertCircle className="w-4 h-4 shrink-0" />
            <span className="flex-1">{error}</span>
            <button
              onClick={loadCameras}
              className="flex items-center gap-1 text-red-200 hover:text-white transition-colors text-xs"
            >
              <RefreshCw className="w-3 h-3" /> Retry
            </button>
          </div>
        )}

        {/* Loading skeleton */}
        {loading && (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-5">
            {[1, 2, 3].map(i => (
              <div key={i} className="aspect-video bg-card border border-border rounded-xl animate-pulse" />
            ))}
          </div>
        )}

        {/* Camera Grid */}
        {!loading && (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-5 flex-1 auto-rows-max overflow-y-auto pb-4">
            {filtered.map((cam, i) => (
              <motion.div
                key={cam.id}
                initial={{ opacity: 0, scale: 0.95 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ delay: i * 0.05 }}
                className="aspect-video"
              >
                <CameraCard camera={cam} />
              </motion.div>
            ))}

            {filtered.length === 0 && (
              <div className="col-span-4 flex flex-col items-center justify-center h-40 text-muted-foreground gap-2">
                <AlertCircle className="w-8 h-8 opacity-30" />
                <span className="font-mono text-xs uppercase tracking-widest">
                  No cameras match &quot;{filter}&quot;
                </span>
              </div>
            )}
          </div>
        )}
      </div>
    </>
  );
}