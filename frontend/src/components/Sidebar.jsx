import { Link, useLocation } from 'wouter';
import { motion } from 'framer-motion';
import {
  LayoutDashboard,
  Camera,
  BarChart3,
  Activity,
  Settings,
  LogOut,
  ChevronLeft,
  ChevronRight,
  ShieldAlert,
  Image,
} from 'lucide-react';

const NAV_ITEMS = [
  { name: 'Dashboard',    path: '/dashboard',  icon: LayoutDashboard },
  { name: 'Live Cameras', path: '/cameras',    icon: Camera },
  { name: 'Analytics',    path: '/analytics',  icon: BarChart3 },
  { name: 'Events',       path: '/events',     icon: Activity },
  { name: 'Snapshots',    path: '/snapshots',  icon: Image },
  { name: 'Settings',     path: '/settings',   icon: Settings },
];

export default function Sidebar({ collapsed, setCollapsed }) {
  const [location] = useLocation();

  return (
    <motion.aside
      initial={{ width: 240 }}
      animate={{ width: collapsed ? 64 : 240 }}
      transition={{ duration: 0.3, ease: 'easeInOut' }}
      className="fixed left-0 top-0 h-screen bg-sidebar border-r border-sidebar-border z-20 flex flex-col overflow-hidden"
    >
      {/* Logo */}
      <div className="h-16 flex items-center px-4 border-b border-sidebar-border shrink-0">
        <ShieldAlert className="w-7 h-7 text-primary shrink-0" />
        <motion.span
          animate={{ opacity: collapsed ? 0 : 1, width: collapsed ? 0 : 'auto' }}
          transition={{ duration: 0.2 }}
          className="font-bold text-base tracking-[0.2em] text-sidebar-foreground ml-3 whitespace-nowrap overflow-hidden"
        >
          KAVACH
        </motion.span>
      </div>

      {/* Nav */}
      <nav className="flex-1 overflow-y-auto py-4 flex flex-col gap-1 px-2">
        {NAV_ITEMS.map(({ name, path, icon: Icon }) => {
          const active = location === path;
          return (
            <Link key={path} href={path} className="block">
              <div
                className={`flex items-center px-3 py-2.5 rounded-md cursor-pointer transition-colors ${
                  active
                    ? 'bg-sidebar-accent border-l-[3px] border-primary text-primary'
                    : 'text-sidebar-foreground hover:bg-sidebar-accent/50 border-l-[3px] border-transparent'
                }`}
              >
                <Icon className={`w-5 h-5 shrink-0 ${active ? 'text-primary' : 'text-sidebar-foreground'}`} />
                <motion.span
                  animate={{ opacity: collapsed ? 0 : 1, width: collapsed ? 0 : 'auto' }}
                  transition={{ duration: 0.2 }}
                  className="ml-3 text-sm font-medium whitespace-nowrap overflow-hidden"
                >
                  {name}
                </motion.span>
              </div>
            </Link>
          );
        })}
      </nav>

      {/* Logout */}
      <div className="p-2 border-t border-sidebar-border shrink-0">
        <Link href="/" className="block">
          <div className="flex items-center px-3 py-2.5 rounded-md cursor-pointer text-sidebar-foreground hover:bg-sidebar-accent/50 transition-colors">
            <LogOut className="w-5 h-5 shrink-0" />
            <motion.span
              animate={{ opacity: collapsed ? 0 : 1, width: collapsed ? 0 : 'auto' }}
              transition={{ duration: 0.2 }}
              className="ml-3 text-sm font-medium whitespace-nowrap overflow-hidden"
            >
              Logout
            </motion.span>
          </div>
        </Link>
      </div>

      {/* Collapse toggle */}
      <button
        onClick={() => setCollapsed(!collapsed)}
        className="absolute -right-3 top-20 bg-sidebar border border-sidebar-border rounded-full p-1 text-sidebar-foreground hover:text-primary transition-colors z-30"
      >
        {collapsed ? <ChevronRight className="w-4 h-4" /> : <ChevronLeft className="w-4 h-4" />}
      </button>
    </motion.aside>
  );
}
