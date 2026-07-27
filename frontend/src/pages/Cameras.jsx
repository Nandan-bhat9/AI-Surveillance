import { useEffect, useState, useCallback, useMemo, useRef } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  RefreshCw, AlertCircle, PlusCircle,
  Wifi, WifiOff, Camera,
} from "lucide-react";

import CameraCard from "../components/CameraCard";
import CameraDialog from "../components/CameraDialog";
import DeleteConfirmDialog from "../components/DeleteConfirmDialog";
import {
  getCameras,
  addCamera,
  updateCamera,
  deleteCamera,
  toggleCamera,
} from "../api/api";

const FILTERS = ["all", "online", "offline"];
const POLL_INTERVAL = 10_000; // 10 s health poll

// -----------------------------------------------
// Summary stat chip
// -----------------------------------------------
function StatChip({ icon: Icon, value, label, color }) {
  return (
    <div className={`flex items-center gap-2 px-3 py-1.5 rounded-lg border ${color} text-xs font-mono`}>
      <Icon className="w-3.5 h-3.5" />
      <span className="font-bold">{value}</span>
      <span className="text-current/70">{label}</span>
    </div>
  );
}

// -----------------------------------------------
// Cameras Page
// -----------------------------------------------
export default function Cameras() {
  const [filter, setFilter] = useState("all");
  const [cameras, setCameras] = useState([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState(null);

  // Dialogs
  const [addOpen, setAddOpen] = useState(false);
  const [editCamera, setEditCamera] = useState(null);   // camera obj or null
  const [deleteTarget, setDeleteTarget] = useState(null); // camera obj or null

  const pollTimer = useRef(null);

  // ------------------------------------------------------------------
  // Data loading
  // ------------------------------------------------------------------
  const loadCameras = useCallback(async (silent = false) => {
    if (!silent) setRefreshing(true);
    try {
      const data = await getCameras();
      setCameras(data);
      setError(null);
    } catch {
      setError("Failed to reach the backend. Is the server running?");
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  }, []);

  useEffect(() => {
    loadCameras();
    // Background health poll
    pollTimer.current = setInterval(() => loadCameras(true), POLL_INTERVAL);
    return () => clearInterval(pollTimer.current);
  }, [loadCameras]);

  // ------------------------------------------------------------------
  // CRUD handlers
  // ------------------------------------------------------------------
  const handleAdd = async (payload) => {
    const cam = await addCamera(payload);
    setCameras((prev) => [...prev, cam]);
  };

  const handleUpdate = async (payload) => {
    const cam = await updateCamera(editCamera.id, payload);
    setCameras((prev) => prev.map((c) => (c.id === cam.id ? cam : c)));
  };

  const handleDelete = async () => {
    const id = deleteTarget?.id;
    if (!id) return;
    await deleteCamera(id);
    setCameras((prev) => prev.filter((c) => c.id !== id));
  };

  const handleToggle = async (camera) => {
    const cam = await toggleCamera(camera.id);
    setCameras((prev) => prev.map((c) => (c.id === cam.id ? cam : c)));
  };

  // ------------------------------------------------------------------
  // Filtered list + stats
  // ------------------------------------------------------------------
  const filtered = useMemo(
    () =>
      cameras.filter((cam) => {
        if (filter === "all") return true;
        if (filter === "online") return cam.status === "online" && cam.enabled;
        if (filter === "offline") return cam.status !== "online" || !cam.enabled;
        return true;
      }),
    [cameras, filter]
  );

  const onlineCount = cameras.filter((c) => c.status === "online" && c.enabled).length;
  const offlineCount = cameras.length - onlineCount;

  return (
    <>
      {/* Dialogs */}
      <CameraDialog
        open={addOpen}
        camera={null}
        onSave={handleAdd}
        onClose={() => setAddOpen(false)}
      />
      <CameraDialog
        open={editCamera !== null}
        camera={editCamera}
        onSave={handleUpdate}
        onClose={() => setEditCamera(null)}
      />
      <DeleteConfirmDialog
        open={deleteTarget !== null}
        cameraName={deleteTarget?.name ?? ""}
        onConfirm={handleDelete}
        onClose={() => setDeleteTarget(null)}
      />

      {/* Page */}
      <div className="flex flex-col h-full gap-6">
        {/* Header */}
        <div className="flex flex-wrap items-start justify-between gap-4 shrink-0">
          <div>
            <h1 className="text-2xl font-bold font-mono tracking-widest uppercase">
              Live Cameras
            </h1>
            <p className="text-muted-foreground text-sm mt-1">
              Monitoring {cameras.length} stream{cameras.length !== 1 ? "s" : ""} across all sectors.
            </p>
            {/* Stats */}
            {!loading && cameras.length > 0 && (
              <div className="flex gap-2 mt-3">
                <StatChip
                  icon={Wifi}
                  value={onlineCount}
                  label="online"
                  color="border-green-500/30 bg-green-950/30 text-green-400"
                />
                <StatChip
                  icon={WifiOff}
                  value={offlineCount}
                  label="offline"
                  color="border-zinc-600/40 bg-zinc-900/40 text-zinc-400"
                />
              </div>
            )}
          </div>

          {/* Controls */}
          <div className="flex items-center gap-3 flex-wrap">
            {/* Filter tabs */}
            <div className="flex bg-card border border-border rounded-lg p-1">
              {FILTERS.map((f) => (
                <button
                  key={f}
                  onClick={() => setFilter(f)}
                  className={`px-4 py-1.5 text-xs font-mono uppercase rounded-md transition-colors cursor-pointer ${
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
              onClick={() => loadCameras()}
              title="Refresh cameras"
              className="p-2 bg-card border border-border rounded-lg hover:border-primary/50 hover:text-primary transition-colors text-muted-foreground cursor-pointer"
            >
              <RefreshCw className={`w-4 h-4 ${refreshing ? "animate-spin" : ""}`} />
            </button>

            {/* Add Camera */}
            <button
              id="add-camera-btn"
              onClick={() => setAddOpen(true)}
              className="flex items-center gap-2 bg-primary text-primary-foreground hover:bg-primary/90 transition-colors px-4 py-2 rounded-lg text-sm font-medium shadow-[0_0_14px_rgba(229,9,20,0.2)] cursor-pointer"
            >
              <PlusCircle className="w-4 h-4" />
              Add Camera
            </button>
          </div>
        </div>

        {/* Error banner */}
        <AnimatePresence>
          {error && (
            <motion.div
              initial={{ opacity: 0, y: -8 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -8 }}
              className="flex items-center gap-3 bg-red-950/60 border border-red-500/40 text-red-300 px-4 py-3 rounded-xl text-sm font-mono"
            >
              <AlertCircle className="w-4 h-4 shrink-0" />
              <span className="flex-1">{error}</span>
              <button
                onClick={() => loadCameras()}
                className="flex items-center gap-1 text-red-200 hover:text-white transition-colors text-xs cursor-pointer"
              >
                <RefreshCw className="w-3 h-3" /> Retry
              </button>
            </motion.div>
          )}
        </AnimatePresence>

        {/* Skeleton loading */}
        {loading && (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-5">
            {[1, 2, 3].map((i) => (
              <div
                key={i}
                className="aspect-video bg-card border border-border rounded-xl animate-pulse"
              />
            ))}
          </div>
        )}

        {/* Camera grid */}
        {!loading && (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-5 flex-1 auto-rows-max overflow-y-auto pb-4">
            <AnimatePresence>
              {filtered.map((cam, i) => (
                <motion.div
                  key={cam.id}
                  initial={{ opacity: 0, scale: 0.95 }}
                  animate={{ opacity: 1, scale: 1 }}
                  exit={{ opacity: 0, scale: 0.9 }}
                  transition={{ delay: i * 0.04 }}
                  className="aspect-video"
                >
                  <CameraCard
                    camera={cam}
                    onEdit={() => setEditCamera(cam)}
                    onDelete={() => setDeleteTarget(cam)}
                    onToggle={() => handleToggle(cam)}
                  />
                </motion.div>
              ))}
            </AnimatePresence>

            {/* Empty state */}
            {filtered.length === 0 && (
              <div className="col-span-4 flex flex-col items-center justify-center h-48 text-muted-foreground gap-3">
                <Camera className="w-10 h-10 opacity-20" />
                <span className="font-mono text-xs uppercase tracking-widest">
                  {cameras.length === 0
                    ? "No cameras configured yet"
                    : `No cameras match "${filter}"`}
                </span>
                {cameras.length === 0 && (
                  <button
                    onClick={() => setAddOpen(true)}
                    className="mt-2 flex items-center gap-2 text-xs font-mono text-primary hover:text-primary/80 transition-colors cursor-pointer"
                  >
                    <PlusCircle className="w-3.5 h-3.5" />
                    Add your first camera
                  </button>
                )}
              </div>
            )}
          </div>
        )}
      </div>
    </>
  );
}