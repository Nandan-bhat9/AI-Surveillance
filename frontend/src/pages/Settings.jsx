import { useState } from "react";
import {
  Settings as SettingsIcon,
  Monitor,
  Bell,
  ShieldAlert,
  EyeOff,
} from "lucide-react";

const TABS = [
  { id: "general", name: "General System", icon: SettingsIcon },
  { id: "cameras", name: "Camera Defaults", icon: Monitor },
  { id: "notifications", name: "Alert Rules", icon: Bell },
  { id: "security", name: "Access Control", icon: ShieldAlert },
];

const TOGGLES = [
  {
    id: "auto-resolve",
    label: "Auto-resolve low confidence alerts",
    desc: "Automatically close alerts with confidence < 40%",
    defaultOn: true,
  },
  {
    id: "dark-mode",
    label: "Force Dark Mode",
    desc: "Prevent operators from switching to light UI",
    defaultOn: true,
  },
  {
    id: "sound",
    label: "Critical Alert Audio",
    desc: "Play siren for critical threat levels",
    defaultOn: true,
  },
];

export default function Settings() {
  const [activeTab, setActiveTab] = useState("general");
  const [saved, setSaved] = useState(false);

  const handleSave = () => {
    setSaved(true);
    setTimeout(() => setSaved(false), 2000);
  };

  return (
    <div className="flex flex-col h-full max-w-5xl mx-auto">
      <div className="shrink-0 mb-8">
        <h1 className="text-2xl font-bold font-mono tracking-widest uppercase flex items-center gap-3">
          <SettingsIcon className="w-7 h-7 text-primary" />
          System Configuration
        </h1>
        <p className="text-muted-foreground text-sm mt-1">
          Manage global preferences and access controls.
        </p>
      </div>

      <div className="flex flex-1 gap-8 overflow-hidden">
        {/* Tab Navigation */}
        <div className="w-56 shrink-0 space-y-2">
          {TABS.map((tab) => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium transition-colors cursor-pointer ${
                activeTab === tab.id
                  ? "bg-primary text-primary-foreground shadow-[0_0_15px_rgba(229,9,20,0.3)]"
                  : "bg-card text-muted-foreground border border-border hover:bg-muted/50 hover:text-foreground"
              }`}
            >
              <tab.icon className="w-4 h-4" />
              {tab.name}
            </button>
          ))}
        </div>

        {/* Tab Content */}
        <div className="flex-1 bg-card border border-border rounded-xl p-8 overflow-y-auto">
          {activeTab === "general" ? (
            <div className="space-y-8">
              <div>
                <h3 className="text-base font-bold font-mono uppercase tracking-wider text-foreground mb-4 border-b border-border pb-2">
                  Global Settings
                </h3>
                <div className="space-y-4">
                  <div className="grid grid-cols-2 gap-4">
                    <div className="space-y-2">
                      <label className="text-xs font-mono uppercase text-muted-foreground">
                        Facility Name
                      </label>
                      <input
                        type="text"
                        defaultValue="Sector 7G Research Facility"
                        className="w-full bg-background border border-border rounded-md px-3 py-2 text-sm focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary transition-all"
                      />
                    </div>
                    <div className="space-y-2">
                      <label className="text-xs font-mono uppercase text-muted-foreground">
                        Timezone
                      </label>
                      <select className="w-full bg-background border border-border rounded-md px-3 py-2 text-sm focus:border-primary focus:outline-none transition-all">
                        <option>UTC-8 (Pacific Time)</option>
                        <option>UTC+0 (GMT)</option>
                        <option>UTC+5:30 (IST)</option>
                        <option>UTC+9 (JST)</option>
                      </select>
                    </div>
                  </div>
                  <div className="space-y-2">
                    <label className="text-xs font-mono uppercase text-muted-foreground">
                      Data Retention Period (Days)
                    </label>
                    <input
                      type="number"
                      defaultValue="90"
                      className="w-full md:w-1/2 bg-background border border-border rounded-md px-3 py-2 text-sm focus:border-primary focus:outline-none transition-all"
                    />
                  </div>
                </div>
              </div>

              <div>
                <h3 className="text-base font-bold font-mono uppercase tracking-wider text-foreground mb-4 border-b border-border pb-2">
                  System Behaviors
                </h3>
                <div className="space-y-3">
                  {TOGGLES.map((toggle) => (
                    <div
                      key={toggle.id}
                      className="flex items-center justify-between p-3 bg-background border border-border rounded-lg"
                    >
                      <div>
                        <div className="font-medium text-sm text-foreground">
                          {toggle.label}
                        </div>
                        <div className="text-xs text-muted-foreground">
                          {toggle.desc}
                        </div>
                      </div>
                      <label className="relative inline-flex items-center cursor-pointer">
                        <input
                          type="checkbox"
                          defaultChecked={toggle.defaultOn}
                          className="sr-only peer"
                        />
                        <div className="w-11 h-6 bg-muted rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-primary" />
                      </label>
                    </div>
                  ))}
                </div>
              </div>

              <div className="pt-2 flex items-center justify-between">
                {saved ? (
                  <span className="text-xs font-mono text-green-400 uppercase tracking-widest">
                    ✓ Settings saved successfully
                  </span>
                ) : (
                  <span />
                )}
                <button
                  onClick={handleSave}
                  className="bg-primary hover:bg-primary/90 text-primary-foreground px-6 py-2.5 rounded-lg text-sm font-bold font-mono uppercase tracking-wider transition-colors shadow-[0_0_15px_rgba(229,9,20,0.3)] cursor-pointer"
                >
                  Save Configuration
                </button>
              </div>
            </div>
          ) : (
            <div className="flex flex-col items-center justify-center h-full text-muted-foreground py-16">
              <EyeOff className="w-12 h-12 mb-4 opacity-20" />
              <p className="font-mono uppercase tracking-widest text-sm">
                Clearance Level Insufficient
              </p>
              <p className="text-xs mt-2">
                These settings require Level 5 Administrator access.
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
