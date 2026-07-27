import { useState, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { AlertTriangle, Trash2, X } from "lucide-react";

/**
 * Destructive action confirmation dialog.
 *
 * Props:
 *   open       — boolean
 *   cameraName — string  (name shown in the warning message)
 *   onConfirm  — async () => void  (called when user clicks Delete)
 *   onClose    — () => void
 */
export default function DeleteConfirmDialog({ open, cameraName, onConfirm, onClose }) {
  const [deleting, setDeleting] = useState(false);
  const [error, setError] = useState("");

  // Reset state every time the dialog opens so a previous success/failure
  // doesn't leave the button stuck in "Deleting…" or show a stale error.
  useEffect(() => {
    if (open) {
      setDeleting(false);
      setError("");
    }
  }, [open]);

  const handleConfirm = async () => {
    setDeleting(true);
    setError("");
    try {
      await onConfirm();
      setDeleting(false);
      onClose();
    } catch (err) {
      setError(err?.response?.data?.error ?? err?.message ?? "Delete failed.");
      setDeleting(false);
    }
  };

  return (
    <AnimatePresence>
      {open && (
        <div className="fixed inset-0 z-50 flex items-center justify-center">
          {/* Backdrop */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="absolute inset-0 bg-black/80 backdrop-blur-sm"
            onClick={onClose}
          />

          {/* Panel */}
          <motion.div
            initial={{ opacity: 0, scale: 0.92, y: 12 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.92, y: 12 }}
            transition={{ type: "spring", stiffness: 400, damping: 34 }}
            className="relative bg-card border border-red-500/40 rounded-2xl p-6 w-full max-w-sm shadow-2xl shadow-red-900/30 z-10 mx-4"
            onClick={(e) => e.stopPropagation()}
          >
            {/* Close button */}
            <button
              onClick={onClose}
              disabled={deleting}
              className="absolute top-4 right-4 p-1 rounded-lg hover:bg-muted/50 text-muted-foreground hover:text-foreground transition-colors cursor-pointer"
            >
              <X className="w-4 h-4" />
            </button>

            {/* Icon */}
            <div className="flex items-center justify-center w-12 h-12 rounded-full bg-red-950/60 border border-red-500/40 mx-auto mb-4">
              <AlertTriangle className="w-6 h-6 text-red-400" />
            </div>

            {/* Text */}
            <h2 className="text-base font-bold text-center text-foreground mb-1">
              Delete Camera?
            </h2>
            <p className="text-sm text-center text-muted-foreground mb-6 leading-relaxed">
              <span className="text-foreground font-medium">{cameraName}</span> will be
              permanently removed. Its live stream will be stopped immediately.
              This action cannot be undone.
            </p>

            {error && (
              <p className="text-xs text-red-400 font-mono bg-red-950/40 border border-red-500/30 rounded-lg px-3 py-2 mb-4">
                {error}
              </p>
            )}

            {/* Actions */}
            <div className="flex gap-3">
              <button
                onClick={onClose}
                disabled={deleting}
                className="flex-1 px-4 py-2.5 text-xs font-mono uppercase text-muted-foreground hover:text-foreground border border-border rounded-lg transition-colors cursor-pointer"
              >
                Cancel
              </button>
              <button
                id="confirm-delete-camera"
                onClick={handleConfirm}
                disabled={deleting}
                className="flex-1 flex items-center justify-center gap-2 px-4 py-2.5 text-xs font-mono uppercase bg-red-600 hover:bg-red-500 text-white rounded-lg transition-colors shadow-[0_0_14px_rgba(220,38,38,0.3)] disabled:opacity-50 cursor-pointer"
              >
                {deleting ? (
                  <>
                    <span className="w-3 h-3 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                    Deleting…
                  </>
                ) : (
                  <>
                    <Trash2 className="w-3.5 h-3.5" />
                    Delete
                  </>
                )}
              </button>
            </div>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
}
