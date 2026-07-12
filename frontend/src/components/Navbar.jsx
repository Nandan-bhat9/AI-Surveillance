import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Clock3, Search, Bell } from 'lucide-react';

export default function Navbar({ sidebarCollapsed }) {
  const [time, setTime] = useState(new Date());

  useEffect(() => {
    const timer = setInterval(() => setTime(new Date()), 1000);
    return () => clearInterval(timer);
  }, []);

  const timeString = time.toLocaleTimeString('en-US', { hour12: false });
  const dateString = time.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' });

  return (
    <motion.header
      initial={false}
      animate={{ paddingLeft: sidebarCollapsed ? '64px' : '240px' }}
      transition={{ duration: 0.3, ease: 'easeInOut' }}
      className="fixed top-0 right-0 left-0 h-16 bg-background border-b border-border z-10 flex items-center justify-between px-6"
    >
      {/* Left */}
      <div className="flex-1">
        <span className="font-mono text-[11px] text-muted-foreground tracking-[0.2em] uppercase">
          System Active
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

      {/* Right */}
      <div className="flex-1 flex justify-end items-center gap-4">
        <div className="relative group">
          <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground group-focus-within:text-primary transition-colors" />
          <input
            type="search"
            placeholder="Search systems..."
            className="bg-card border border-border rounded-full pl-9 pr-4 py-1.5 text-sm w-44 focus:w-60 transition-all outline-none focus:border-primary text-foreground placeholder:text-muted-foreground"
          />
        </div>

        <button className="relative p-2 rounded-full hover:bg-secondary transition-colors group">
          <Bell className="w-5 h-5 text-muted-foreground group-hover:text-foreground transition-colors" />
          <span className="absolute top-1.5 right-1.5 w-2 h-2 bg-primary rounded-full animate-pulse shadow-[0_0_8px_rgba(229,9,20,0.8)]" />
          <span className="sr-only">3 notifications</span>
        </button>

        <div className="h-8 w-8 rounded-full bg-secondary border border-border flex items-center justify-center font-mono text-xs font-bold text-foreground cursor-pointer select-none">
          AD
        </div>
      </div>
    </motion.header>
  );
}
