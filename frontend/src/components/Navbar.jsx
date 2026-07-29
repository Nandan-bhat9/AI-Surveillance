import { useState, useEffect, useCallback } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Clock3, Search, Bell, Wifi, WifiOff } from 'lucide-react';
import NotificationCenter from './NotificationCenter';
import GlobalSearch from './GlobalSearch';

export default function Navbar({ sidebarCollapsed }) {
  const [time, setTime] = useState(new Date());
  const [notifOpen, setNotifOpen] = useState(false);
  const [searchOpen, setSearchOpen] = useState(false);
  const [unreadCount, setUnreadCount] = useState(0);
  const [connected, setConnected] = useState(true);

  useEffect(() => {
    const timer = setInterval(() => setTime(new Date()), 1000);
    return () => clearInterval(timer);
  }, []);

  // Keyboard shortcut: Ctrl+K opens global search
  useEffect(() => {
    const handler = (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
        e.preventDefault();
        setSearchOpen(true);
      }
      if (e.key === 'Escape') {
        setSearchOpen(false);
        setNotifOpen(false);
      }
    };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
  }, []);

  // Monitor backend connection
  useEffect(() => {
    const check = async () => {
      try {
        const res = await fetch('http://127.0.0.1:5000/api/status', { signal: AbortSignal.timeout(3000) });
        setConnected(res.ok);
      } catch {
        setConnected(false);
      }
    };
    check();
    const id = setInterval(check, 10000);
    return () => clearInterval(id);
  }, []);

  const timeString = time.toLocaleTimeString('en-US', { hour12: false });
  const dateString = time.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' });

  return (
    <>
      <motion.header
        initial={false}
        animate={{ paddingLeft: sidebarCollapsed ? '64px' : '240px' }}
        transition={{ duration: 0.3, ease: 'easeInOut' }}
        className="fixed top-0 right-0 left-0 h-16 bg-background border-b border-border z-10 flex items-center justify-between px-6"
      >
        {/* Left — connection status */}
        <div className="flex-1 flex items-center gap-2">
          {connected ? (
            <Wifi className="w-3.5 h-3.5 text-green-500" />
          ) : (
            <WifiOff className="w-3.5 h-3.5 text-red-500 animate-pulse" />
          )}
          <span className={`font-mono text-[11px] tracking-[0.2em] uppercase ${connected ? 'text-muted-foreground' : 'text-red-400'}`}>
            {connected ? 'System Active' : 'Connection Lost'}
          </span>
        </div>

        {/* Center — live clock */}
        <div className="flex flex-col items-center justify-center flex-1">
          <div className="flex items-center gap-2 text-primary">
            <Clock3 className="w-4 h-4" />
            <span className="font-mono text-xl font-bold tracking-wider">{timeString}</span>
          </div>
          <span className="font-mono text-[10px] text-muted-foreground uppercase tracking-wider">{dateString}</span>
        </div>

        {/* Right — search + notifications + avatar */}
        <div className="flex-1 flex justify-end items-center gap-3">
          {/* Search trigger */}
          <button
            onClick={() => setSearchOpen(true)}
            className="relative group flex items-center gap-2 bg-card border border-border rounded-full pl-3 pr-3 py-1.5 text-sm text-muted-foreground hover:border-primary/50 hover:text-foreground transition-all"
          >
            <Search className="w-4 h-4" />
            <span className="text-xs hidden sm:block">Search</span>
            <kbd className="hidden sm:block text-[10px] font-mono border border-border rounded px-1 py-0.5 ml-1">⌃K</kbd>
          </button>

          {/* Notification bell */}
          <button
            onClick={() => setNotifOpen((v) => !v)}
            className="relative p-2 rounded-full hover:bg-secondary transition-colors group"
          >
            <Bell className="w-5 h-5 text-muted-foreground group-hover:text-foreground transition-colors" />
            <AnimatePresence>
              {unreadCount > 0 && (
                <motion.span
                  key="badge"
                  initial={{ scale: 0 }}
                  animate={{ scale: 1 }}
                  exit={{ scale: 0 }}
                  className="absolute -top-0.5 -right-0.5 min-w-[16px] h-4 bg-primary text-primary-foreground text-[9px] font-bold font-mono rounded-full flex items-center justify-center px-1 shadow-[0_0_8px_rgba(229,9,20,0.8)]"
                >
                  {unreadCount > 99 ? '99+' : unreadCount}
                </motion.span>
              )}
              {unreadCount === 0 && (
                <motion.span
                  key="dot"
                  className="absolute top-1.5 right-1.5 w-2 h-2 bg-primary rounded-full animate-pulse shadow-[0_0_6px_rgba(229,9,20,0.6)]"
                />
              )}
            </AnimatePresence>
          </button>

          {/* Avatar */}
          <div className="h-8 w-8 rounded-full bg-secondary border border-border flex items-center justify-center font-mono text-xs font-bold text-foreground cursor-pointer select-none hover:border-primary/50 transition-colors">
            AD
          </div>
        </div>
      </motion.header>

      {/* Notification Center */}
      <NotificationCenter
        open={notifOpen}
        onClose={() => setNotifOpen(false)}
        onUnreadChange={setUnreadCount}
      />

      {/* Global Search */}
      <GlobalSearch
        open={searchOpen}
        onClose={() => setSearchOpen(false)}
      />
    </>
  );
}
