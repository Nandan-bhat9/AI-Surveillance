import { useState, useEffect, useCallback, useMemo } from "react";
import { motion } from "framer-motion";
import { Image, RefreshCw, AlertCircle, Download, X } from "lucide-react";
import ThreatBadge from "../components/ThreatBadge";
import { getSnapshots } from "../api/api";

const SNAP_BASE = "http://127.0.0.1:5000/api/snapshots";

function snapUrl(imagePath) {
  if (!imagePath) return null;
  return `${SNAP_BASE}/${encodeURIComponent(imagePath.split(/[/\\]/).pop())}`;
}

export default function Snapshots() {
  const [snapshots, setSnapshots] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [selected, setSelected] = useState(null);

  const load = useCallback(async () => {
    setLoading(true);
    try {
      const data = await getSnapshots();
      setSnapshots(data);
      setError(null);
    } catch {
      setError("Failed to load snapshots from backend.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    load();
    const id = setInterval(load, 10000);
    return () => clearInterval(id);
  }, [load]);

  const filteredSnapshots = useMemo(() => snapshots, [snapshots]);

  const handleDownload = (snap) => {
    const url = snapUrl(snap.imagePath);
    if (!url) return;
    const link = document.createElement("a");
    link.href = url;
    link.download = `snapshot_${snap.id}.jpg`;
    link.target = "_blank";
    link.click();
  };

  return (
    <>
      {/* Lightbox Modal */}
      {selected && (
        <div
          className="fixed inset-0 z-50 flex items-center justify-center bg-black/90 backdrop-blur-sm"
          onClick={() => setSelected(null)}
        >
          <motion.div
            initial={{ opacity: 0, scale: 0.9 }}
            animate={{ opacity: 1, scale: 1 }}
            className="max-w-3xl w-full mx-4 relative"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="bg-card border border-border rounded-xl overflow-hidden shadow-2xl">
              <div className="flex justify-between items-center px-4 py-3 border-b border-border bg-black/40">
                <span className="font-mono text-xs text-white uppercase tracking-wider">
                  Snapshot View #{selected.id}
                </span>
                <button
                  onClick={() => setSelected(null)}
                  className="p-1 rounded hover:bg-white/10 text-white/70 hover:text-white transition-colors cursor-pointer"
                >
                  <X className="w-4 h-4" />
                </button>
              </div>

              {snapUrl(selected.imagePath) ? (
                <img
                  src={snapUrl(selected.imagePath)}
                  alt={`Snapshot ${selected.id}`}
                  className="w-full max-h-[70vh] object-contain bg-black"
                  onError={(e) => {
                    e.currentTarget.style.display = "none";
                  }}
                />
              ) : null}

              <div className="p-4 flex justify-between items-center">
                <div>
                  <div className="font-bold text-sm text-foreground">
                    {selected.threat}
                  </div>
                  <div className="text-xs text-muted-foreground font-mono mt-0.5">
                    {selected.time} · CONF: {selected.confidence}%
                  </div>
                </div>
                <div className="flex items-center gap-3">
                  <ThreatBadge level={selected.severity} />
                  <button
                    onClick={() => handleDownload(selected)}
                    title="Download snapshot"
                    className="p-2 bg-muted rounded-lg hover:bg-primary/20 hover:text-primary transition-colors cursor-pointer"
                  >
                    <Download className="w-4 h-4" />
                  </button>
                </div>
              </div>
            </div>
          </motion.div>
        </div>
      )}

      <div className="flex flex-col h-full gap-6">
        <div className="flex items-center justify-between shrink-0">
          <div>
            <h1 className="text-2xl font-bold font-mono tracking-widest uppercase flex items-center gap-3">
              <Image className="w-7 h-7 text-primary" />
              Snapshots
            </h1>
            <p className="text-muted-foreground text-sm mt-1">
              {snapshots.length} latest detection snapshot
              {snapshots.length !== 1 ? "s" : ""}.
            </p>
          </div>
          <button
            onClick={load}
            className="p-2 bg-card border border-border rounded-lg hover:text-primary transition-colors text-muted-foreground cursor-pointer"
            title="Refresh snapshots"
          >
            <RefreshCw className={`w-5 h-5 ${loading ? "animate-spin" : ""}`} />
          </button>
        </div>

        {error && (
          <div className="flex items-center gap-3 bg-red-950/60 border border-red-500/40 text-red-300 px-4 py-3 rounded-xl text-sm font-mono shrink-0">
            <AlertCircle className="w-4 h-4 shrink-0" />
            <span className="flex-1">{error}</span>
            <button
              onClick={load}
              className="flex items-center gap-1 text-red-200 hover:text-white transition-colors text-xs cursor-pointer"
            >
              <RefreshCw className="w-3 h-3" /> Retry
            </button>
          </div>
        )}

        {loading && (
          <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-4">
            {Array.from({ length: 10 }).map((_, i) => (
              <div
                key={i}
                className="aspect-video bg-card border border-border rounded-xl animate-pulse"
              />
            ))}
          </div>
        )}

        {!loading && (
          <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-4 overflow-y-auto pb-4 flex-1 auto-rows-max">
            {filteredSnapshots.map((snap, i) => {
              const imgUrl = snapUrl(snap.imagePath);
              return (
                <motion.div
                  key={snap.id}
                  initial={{ opacity: 0, scale: 0.95 }}
                  animate={{ opacity: 1, scale: 1 }}
                  transition={{ delay: i * 0.04 }}
                  onClick={() => setSelected(snap)}
                  className="cursor-pointer group relative aspect-video bg-black rounded-xl overflow-hidden border border-border hover:border-primary/50 transition-colors"
                >
                  {imgUrl ? (
                    <img
                      src={imgUrl}
                      alt={`Detection: ${snap.threat}`}
                      className="absolute inset-0 w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                      onError={(e) => {
                        e.currentTarget.style.display = "none";
                      }}
                    />
                  ) : null}

                  {!imgUrl && (
                    <div className="absolute inset-0 flex items-center justify-center text-muted-foreground">
                      <Image className="w-8 h-8 opacity-20" />
                    </div>
                  )}

                  <div className="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent pointer-events-none" />

                  <div className="absolute bottom-2 left-2 right-2 z-10">
                    <div className="font-bold text-xs text-white truncate">
                      {snap.threat}
                    </div>
                    <div className="flex justify-between items-center mt-1">
                      <ThreatBadge
                        level={snap.severity}
                        className="scale-90 origin-left"
                      />
                      <span className="text-[10px] font-mono text-white/60">
                        {snap.time}
                      </span>
                    </div>
                  </div>
                </motion.div>
              );
            })}

            {filteredSnapshots.length === 0 && !loading && (
              <div className="col-span-5 flex flex-col items-center justify-center h-40 text-muted-foreground gap-2">
                <Image className="w-10 h-10 opacity-20" />
                <span className="font-mono text-xs uppercase tracking-widest">
                  No snapshots recorded
                </span>
              </div>
            )}
          </div>
        )}
      </div>
    </>
  );
}
