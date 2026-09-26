import { useState } from 'react';
import { motion } from 'framer-motion';
import { Route, Switch, Router as WouterRouter, Redirect } from 'wouter';

import Sidebar from './components/Sidebar';
import Navbar  from './components/Navbar';
import { ToastProvider } from './components/ToastProvider';
import { ThemeProvider } from './context/ThemeContext';

import Dashboard from './pages/Dashboard';
import Cameras   from './pages/Cameras';
import Events    from './pages/Events';
import Analytics from './pages/Analytics';
import Settings  from './pages/Settings';
import Snapshots from './pages/Snapshots';

// Stable layout wrapper — state lives here so it survives route changes
function AppShell({ children }) {
  const [collapsed, setCollapsed] = useState(false);

  return (
    <div className="min-h-screen bg-background text-foreground flex overflow-hidden">
      <Sidebar collapsed={collapsed} setCollapsed={setCollapsed} />
      <Navbar sidebarCollapsed={collapsed} />
      <motion.main
        initial={false}
        animate={{ marginLeft: collapsed ? 64 : 240 }}
        transition={{ duration: 0.3, ease: 'easeInOut' }}
        className="flex-1 mt-16 p-6 overflow-y-auto relative"
        style={{ height: 'calc(100vh - 64px)' }}
      >
        {children}
      </motion.main>
    </div>
  );
}

function Router() {
  return (
    <Switch>
      <Route path="/">
        <Redirect to="/dashboard" />
      </Route>

      <Route path="/dashboard">
        <AppShell><Dashboard /></AppShell>
      </Route>

      <Route path="/cameras">
        <AppShell><Cameras /></AppShell>
      </Route>

      <Route path="/analytics">
        <AppShell><Analytics /></AppShell>
      </Route>

      <Route path="/events">
        <AppShell><Events /></AppShell>
      </Route>

      <Route path="/snapshots">
        <AppShell><Snapshots /></AppShell>
      </Route>

      <Route path="/settings">
        <AppShell><Settings /></AppShell>
      </Route>

      {/* Fallback */}
      <Route>
        <Redirect to="/dashboard" />
      </Route>
    </Switch>
  );
}

export default function App() {
  return (
    <ThemeProvider>
      <WouterRouter base={import.meta.env.BASE_URL.replace(/\/$/, '')}>
        <ToastProvider>
          <Router />
        </ToastProvider>
      </WouterRouter>
    </ThemeProvider>
  );
}
