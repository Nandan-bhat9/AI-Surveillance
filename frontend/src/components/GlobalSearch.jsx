import { useState, useEffect, useRef, useCallback } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Search, X, Activity, Camera, Image, ChevronRight } from "lucide-react";
import { globalSearch, classifySeverity } from "../api/api";
import { useLocation } from "wouter";

function useDebounce(value, delay) {
  const [debouncedValue, setDebouncedValue] = useState(value);
  useEffect(() => {
    const timer = setTimeout(() => setDebouncedValue(value), delay);
    return () => clearTimeout(timer);
  }, [value, delay]);
  return debouncedValue;
}

export default function GlobalSearch({ open, onClose }) {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const inputRef = useRef(null);
  const [, navigate] = useLocation();
  const debouncedQuery = useDebounce(query, 300);

  useEffect(() => {
    if (open && inputRef.current) {
      setTimeout(() => inputRef.current?.focus(), 80);
    }
    if (!open) {
      setQuery("");
      setResults(null);
    }
  }, [open]);

  useEffect(() => {
    if (!debouncedQuery || debouncedQuery.length < 2) {
      setResults(null);
      return;
    }
    let cancelled = false;
    setLoading(true);
    globalSearch(debouncedQuery).then((data) => {
      if (!cancelled) {
        setResults(data);
        setLoading(false);
      }
    }).catch(() => {
      if (!cancelled) setLoading(false);
    });
    return () => { cancelled = true; };
  }, [debouncedQuery]);

  const goTo = useCallback((path) => {
    navigate(path);
    onClose();
  }, [navigate, onClose]);

  const totalResults = results
    ? (results.events?.length ?? 0) + (results.cameras?.length ?? 0)
    : 0;

  return (
    <AnimatePresence>
      {open && (
        <>
          {/* Backdrop */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 z-[100] bg-black/60 backdrop-blur-sm"
            onClick={onClose}
          />

          {/* Panel */}
          <motion.div
            initial={{ opacity: 0, y: -20, scale: 0.97 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: -20, scale: 0.97 }}
            transition={{ duration: 0.18, ease: "easeOut" }}
            className="fixed top-24 left-1/2 -translate-x-1/2 w-full max-w-xl z-[110] px-4"
          >
            <div className="bg-card border border-border rounded-2xl shadow-2xl overflow-hidden">
              {/* Search input */}
              <div className="flex items-center gap-3 px-4 py-3.5 border-b border-border">
                <Search className="w-4 h-4 text-muted-foreground shrink-0" />
                <input
                  ref={inputRef}
                  type="text"
                  placeholder="Search events, cameras, threats…"
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  className="flex-1 bg-transparent text-sm text-foreground placeholder:text-muted-foreground outline-none"
                />
                {query && (
                  <button
                    onClick={() => setQuery("")}
                    className="text-muted-foreground hover:text-foreground transition-colors"
                  >
                    <X className="w-4 h-4" />
                  </button>
                )}
                <kbd className="text-[10px] font-mono text-muted-foreground border border-border rounded px-1.5 py-0.5">
                  ESC
                </kbd>
              </div>

              {/* Results */}
              <div className="max-h-80 overflow-y-auto">
                {loading && (
                  <div className="py-6 text-center text-xs font-mono text-muted-foreground uppercase tracking-widest">
                    Searching…
                  </div>
                )}

                {!loading && results && totalResults === 0 && (
                  <div className="py-6 text-center text-xs font-mono text-muted-foreground uppercase tracking-widest">
                    No results for "{query}"
                  </div>
                )}

                {!loading && results && results.events?.length > 0 && (
                  <div>
                    <div className="px-4 py-2 text-[10px] font-mono uppercase tracking-widest text-muted-foreground border-b border-border bg-muted/10">
                      Events ({results.events.length})
                    </div>
                    {results.events.map((e) => (
                      <button
                        key={e.id}
                        onClick={() => goTo("/events")}
                        className="w-full flex items-center gap-3 px-4 py-3 hover:bg-muted/30 transition-colors text-left border-b border-border/50"
                      >
                        <Activity className="w-4 h-4 text-primary shrink-0" />
                        <div className="flex-1 min-w-0">
                          <div className="text-sm font-medium text-foreground truncate">{e.class_name}</div>
                          <div className="text-xs text-muted-foreground truncate">{e.camera_name} · {e.timestamp}</div>
                        </div>
                        <span className={`text-[10px] font-mono uppercase px-2 py-0.5 rounded-full border shrink-0 ${
                          classifySeverity(e.class_name) === "critical"
                            ? "border-red-500/50 text-red-400 bg-red-950/30"
                            : classifySeverity(e.class_name) === "high"
                            ? "border-orange-500/50 text-orange-400 bg-orange-950/30"
                            : "border-zinc-500/50 text-zinc-400"
                        }`}>
                          {classifySeverity(e.class_name)}
                        </span>
                        <ChevronRight className="w-3.5 h-3.5 text-muted-foreground" />
                      </button>
                    ))}
                  </div>
                )}

                {!loading && results && results.cameras?.length > 0 && (
                  <div>
                    <div className="px-4 py-2 text-[10px] font-mono uppercase tracking-widest text-muted-foreground border-b border-border bg-muted/10">
                      Cameras ({results.cameras.length})
                    </div>
                    {results.cameras.map((c) => (
                      <button
                        key={c.id}
                        onClick={() => goTo("/cameras")}
                        className="w-full flex items-center gap-3 px-4 py-3 hover:bg-muted/30 transition-colors text-left border-b border-border/50"
                      >
                        <Camera className="w-4 h-4 text-blue-400 shrink-0" />
                        <div className="flex-1 min-w-0">
                          <div className="text-sm font-medium text-foreground truncate">{c.name}</div>
                          <div className="text-xs text-muted-foreground truncate">{c.source} · {c.status}</div>
                        </div>
                        <ChevronRight className="w-3.5 h-3.5 text-muted-foreground" />
                      </button>
                    ))}
                  </div>
                )}

                {!query && (
                  <div className="px-4 py-5 space-y-1">
                    <p className="text-xs text-muted-foreground font-mono uppercase tracking-widest mb-3">Quick Access</p>
                    {[
                      { label: "Critical Events", path: "/events?filter=critical", icon: <Activity className="w-4 h-4 text-red-400" /> },
                      { label: "All Cameras", path: "/cameras", icon: <Camera className="w-4 h-4 text-blue-400" /> },
                      { label: "Snapshot Gallery", path: "/snapshots", icon: <Image className="w-4 h-4 text-green-400" /> },
                    ].map(({ label, path, icon }) => (
                      <button
                        key={path}
                        onClick={() => goTo(path)}
                        className="w-full flex items-center gap-3 px-3 py-2.5 rounded-lg hover:bg-muted/40 transition-colors text-left"
                      >
                        {icon}
                        <span className="text-sm text-foreground">{label}</span>
                        <ChevronRight className="w-3.5 h-3.5 text-muted-foreground ml-auto" />
                      </button>
                    ))}
                  </div>
                )}
              </div>
            </div>
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
}
