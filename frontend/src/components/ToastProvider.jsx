import { createContext, useContext, useState, useCallback, useRef } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { X, ShieldAlert, Camera, Image, Server, Settings, Info } from "lucide-react";

const ToastContext = createContext(null);

const ICONS = {
  detection:     <ShieldAlert className="w-4 h-4 text-red-400" />,
  camera_offline:<Camera className="w-4 h-4 text-yellow-400" />,
  snapshot:      <Image className="w-4 h-4 text-blue-400" />,
  backend:       <Server className="w-4 h-4 text-purple-400" />,
  settings:      <Settings className="w-4 h-4 text-green-400" />,
  info:          <Info className="w-4 h-4 text-zinc-400" />,
  success:       <Info className="w-4 h-4 text-green-400" />,
  error:         <ShieldAlert className="w-4 h-4 text-red-400" />,
};

const BORDER_COLOR = {
  detection:     "border-red-500/40",
  camera_offline:"border-yellow-500/40",
  snapshot:      "border-blue-500/40",
  backend:       "border-purple-500/40",
  settings:      "border-green-500/40",
  success:       "border-green-500/40",
  error:         "border-red-500/40",
  info:          "border-zinc-500/40",
};

export function ToastProvider({ children }) {
  const [toasts, setToasts] = useState([]);
  const counterRef = useRef(0);

  const addToast = useCallback(({ title, message = "", type = "info", duration = 4000 }) => {
    const id = ++counterRef.current;
    setToasts((prev) => [...prev.slice(-4), { id, title, message, type }]);
    if (duration > 0) {
      setTimeout(() => removeToast(id), duration);
    }
  }, []);

  const removeToast = useCallback((id) => {
    setToasts((prev) => prev.filter((t) => t.id !== id));
  }, []);

  return (
    <ToastContext.Provider value={addToast}>
      {children}
      <div className="fixed bottom-6 right-6 z-[200] flex flex-col gap-3 pointer-events-none">
        <AnimatePresence mode="sync">
          {toasts.map((toast) => (
            <motion.div
              key={toast.id}
              initial={{ opacity: 0, x: 80, scale: 0.95 }}
              animate={{ opacity: 1, x: 0, scale: 1 }}
              exit={{ opacity: 0, x: 80, scale: 0.9 }}
              transition={{ duration: 0.25, ease: "easeOut" }}
              className={`pointer-events-auto w-80 bg-card border ${BORDER_COLOR[toast.type] ?? BORDER_COLOR.info} rounded-xl shadow-2xl p-4 flex items-start gap-3`}
            >
              <div className="mt-0.5 shrink-0">
                {ICONS[toast.type] ?? ICONS.info}
              </div>
              <div className="flex-1 min-w-0">
                <div className="font-semibold text-sm text-foreground truncate">{toast.title}</div>
                {toast.message && (
                  <div className="text-xs text-muted-foreground mt-0.5 line-clamp-2">{toast.message}</div>
                )}
              </div>
              <button
                onClick={() => removeToast(toast.id)}
                className="shrink-0 p-0.5 text-muted-foreground hover:text-foreground transition-colors"
              >
                <X className="w-3.5 h-3.5" />
              </button>
            </motion.div>
          ))}
        </AnimatePresence>
      </div>
    </ToastContext.Provider>
  );
}

/** Hook: const toast = useToast(); toast({ title, message, type }) */
export function useToast() {
  return useContext(ToastContext);
}
