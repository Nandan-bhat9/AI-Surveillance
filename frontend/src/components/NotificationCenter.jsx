import { useState, useEffect, useCallback, useRef } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Bell, X, ShieldAlert, Camera, Image, Server, Settings, Info, CheckCheck } from "lucide-react";
import { getNotifications, markNotificationRead, markAllNotificationsRead } from "../api/api";

const TYPE_ICONS = {
  detection:     <ShieldAlert className="w-3.5 h-3.5 text-red-400" />,
  camera_offline:<Camera className="w-3.5 h-3.5 text-yellow-400" />,
  snapshot:      <Image className="w-3.5 h-3.5 text-blue-400" />,
  backend:       <Server className="w-3.5 h-3.5 text-purple-400" />,
  settings:      <Settings className="w-3.5 h-3.5 text-green-400" />,
  info:          <Info className="w-3.5 h-3.5 text-zinc-400" />,
  warning:       <ShieldAlert className="w-3.5 h-3.5 text-orange-400" />,
};

const TYPE_DOT = {
  detection:     "bg-red-500",
  camera_offline:"bg-yellow-500",
  snapshot:      "bg-blue-500",
  backend:       "bg-purple-500",
  settings:      "bg-green-500",
  info:          "bg-zinc-500",
  warning:       "bg-orange-500",
};

function timeAgo(ts) {
  if (!ts) return "";
  const d = new Date(ts.includes("T") ? ts : ts.replace(" ", "T"));
  const diffSec = Math.floor((Date.now() - d.getTime()) / 1000);
  if (diffSec < 60) return "just now";
  if (diffSec < 3600) return `${Math.floor(diffSec / 60)}m ago`;
  if (diffSec < 86400) return `${Math.floor(diffSec / 3600)}h ago`;
  return `${Math.floor(diffSec / 86400)}d ago`;
}

export default function NotificationCenter({ open, onClose, onUnreadChange }) {
  const [notifications, setNotifications] = useState([]);
  const [unreadCount, setUnreadCount] = useState(0);
  const [loading, setLoading] = useState(false);
  const pollRef = useRef(null);

  const load = useCallback(async () => {
    try {
      const data = await getNotifications(50);
      setNotifications(data.notifications ?? []);
      const count = data.unread_count ?? 0;
      setUnreadCount(count);
      onUnreadChange?.(count);
    } catch {
      // silent
    }
  }, [onUnreadChange]);

  useEffect(() => {
    load();
    pollRef.current = setInterval(load, 5000);
    return () => clearInterval(pollRef.current);
  }, [load]);

  const handleMarkOne = async (id) => {
    await markNotificationRead(id);
    setNotifications((prev) =>
      prev.map((n) => (n.id === id ? { ...n, read: 1 } : n))
    );
    setUnreadCount((c) => Math.max(0, c - 1));
    onUnreadChange?.(Math.max(0, unreadCount - 1));
  };

  const handleMarkAll = async () => {
    await markAllNotificationsRead();
    setNotifications((prev) => prev.map((n) => ({ ...n, read: 1 })));
    setUnreadCount(0);
    onUnreadChange?.(0);
  };

  return (
    <AnimatePresence>
      {open && (
        <>
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 z-[90]"
            onClick={onClose}
          />
          <motion.div
            initial={{ opacity: 0, y: -8, scale: 0.96 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: -8, scale: 0.96 }}
            transition={{ duration: 0.18, ease: "easeOut" }}
            className="fixed top-16 right-4 w-80 z-[100] bg-card border border-border rounded-2xl shadow-2xl overflow-hidden"
          >
            {/* Header */}
            <div className="flex items-center justify-between px-4 py-3 border-b border-border bg-muted/20">
              <div className="flex items-center gap-2">
                <Bell className="w-4 h-4 text-primary" />
                <span className="text-sm font-bold font-mono uppercase tracking-wider text-foreground">
                  Notifications
                </span>
                {unreadCount > 0 && (
                  <span className="bg-primary text-primary-foreground text-[10px] font-bold font-mono px-1.5 py-0.5 rounded-full">
                    {unreadCount}
                  </span>
                )}
              </div>
              <div className="flex items-center gap-2">
                {unreadCount > 0 && (
                  <button
                    onClick={handleMarkAll}
                    title="Mark all read"
                    className="p-1.5 rounded-lg text-muted-foreground hover:text-foreground hover:bg-muted/40 transition-colors"
                  >
                    <CheckCheck className="w-4 h-4" />
                  </button>
                )}
                <button
                  onClick={onClose}
                  className="p-1.5 rounded-lg text-muted-foreground hover:text-foreground hover:bg-muted/40 transition-colors"
                >
                  <X className="w-4 h-4" />
                </button>
              </div>
            </div>

            {/* List */}
            <div className="max-h-96 overflow-y-auto">
              {notifications.length === 0 && (
                <div className="py-10 text-center">
                  <Bell className="w-8 h-8 mx-auto text-muted-foreground opacity-20 mb-2" />
                  <p className="text-xs font-mono text-muted-foreground uppercase tracking-widest">
                    No notifications
                  </p>
                </div>
              )}

              {notifications.map((n) => (
                <div
                  key={n.id}
                  className={`flex items-start gap-3 px-4 py-3 border-b border-border/60 transition-colors ${
                    !n.read ? "bg-primary/5" : "hover:bg-muted/20"
                  }`}
                >
                  <div className="mt-0.5 shrink-0">
                    {TYPE_ICONS[n.type] ?? TYPE_ICONS.info}
                  </div>
                  <div className="flex-1 min-w-0">
                    <div className="flex items-start justify-between gap-2">
                      <span className={`text-sm font-medium truncate ${!n.read ? "text-foreground" : "text-muted-foreground"}`}>
                        {n.title}
                      </span>
                      {!n.read && (
                        <div className={`w-2 h-2 rounded-full shrink-0 mt-1 ${TYPE_DOT[n.type] ?? "bg-zinc-500"}`} />
                      )}
                    </div>
                    {n.message && (
                      <p className="text-xs text-muted-foreground mt-0.5 line-clamp-2">{n.message}</p>
                    )}
                    <div className="flex items-center justify-between mt-1">
                      <span className="text-[10px] font-mono text-muted-foreground/60">{timeAgo(n.timestamp)}</span>
                      {!n.read && (
                        <button
                          onClick={() => handleMarkOne(n.id)}
                          className="text-[10px] font-mono text-primary/70 hover:text-primary transition-colors"
                        >
                          Mark read
                        </button>
                      )}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
}
