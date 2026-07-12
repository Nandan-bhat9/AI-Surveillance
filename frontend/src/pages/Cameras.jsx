import { useEffect, useState } from "react";
import { motion } from "framer-motion";
import { List } from "lucide-react";

import CameraCard from "../components/CameraCard";
import { getCameras } from "../api/api";

const FILTERS = ["all", "online", "warning", "offline"];

export default function Cameras() {
  const [filter, setFilter] = useState("all");
  const [cameras, setCameras] = useState([]);

  useEffect(() => {
    async function loadCameras() {
      try {
        const cameras = await getCameras();
          setCameras(cameras);
      } catch (error) {
        console.error("Failed to load cameras:", error);
      }
    }

    loadCameras();
  }, []);

  const filtered = cameras.filter(
    (camera) =>
      filter === "all" ||
      camera.status.toLowerCase() === filter
  );

  return (
    <div className="flex flex-col h-full gap-6">
      {/* Header */}
      <div className="flex items-center justify-between shrink-0">
        <div>
          <h1 className="text-2xl font-bold font-mono tracking-widest uppercase">
            Live Cameras
          </h1>

          <p className="text-muted-foreground text-sm mt-1">
            Monitoring {cameras.length} video streams across all sectors.
          </p>
        </div>

        <div className="flex items-center gap-4">
          <div className="flex bg-card border border-border rounded-lg p-1">
            {FILTERS.map((f) => (
              <button
                key={f}
                onClick={() => setFilter(f)}
                className={`px-4 py-1.5 text-xs font-mono uppercase rounded-md transition-colors ${
                  filter === f
                    ? "bg-primary text-primary-foreground"
                    : "text-muted-foreground hover:text-foreground hover:bg-muted/50"
                }`}
              >
                {f}
              </button>
            ))}
          </div>

          <button className="flex items-center gap-2 bg-card border border-border hover:border-primary/50 hover:text-primary transition-colors px-4 py-2 rounded-lg text-sm font-medium">
            <List className="w-4 h-4" />
            Add Camera
          </button>
        </div>
      </div>

      {/* Camera Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-5 flex-1 auto-rows-max overflow-y-auto pb-4">
        {filtered.map((cam, i) => (
          <motion.div
            key={cam.id}
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ delay: i * 0.05 }}
            className="aspect-video"
          >
            <CameraCard camera={cam} />
          </motion.div>
        ))}
      </div>
    </div>
  );
}