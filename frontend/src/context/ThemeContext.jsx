import { createContext, useContext, useEffect, useState } from "react";

const ThemeContext = createContext({ theme: "dark", setTheme: () => {} });

function applyTheme(t) {
  const root = document.documentElement;
  if (t === "light") {
    root.classList.add("light");
    root.classList.remove("dark");
  } else {
    root.classList.add("dark");
    root.classList.remove("light");
  }
}

export function ThemeProvider({ children }) {
  const [theme, setThemeState] = useState(() => {
    try {
      const saved = localStorage.getItem("app-theme") ?? "dark";
      // Apply immediately — before first render — to prevent flicker
      applyTheme(saved);
      return saved;
    } catch {
      applyTheme("dark");
      return "dark";
    }
  });

  const setTheme = (t) => {
    setThemeState(t);
    applyTheme(t);
    try { localStorage.setItem("app-theme", t); } catch {}
  };

  // Keep in sync if state changes from outside
  useEffect(() => {
    applyTheme(theme);
  }, [theme]);

  return (
    <ThemeContext.Provider value={{ theme, setTheme }}>
      {children}
    </ThemeContext.Provider>
  );
}

export function useTheme() {
  return useContext(ThemeContext);
}
