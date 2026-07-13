import axios from "axios";

// -----------------------------------------------
// Axios instance pointed at local Flask backend
// -----------------------------------------------
const API = axios.create({
  baseURL: "http://127.0.0.1:5000/api",
  timeout: 8000,
});

// -----------------------------------------------
// Helper: classify severity from class_name
// -----------------------------------------------
function classifySeverity(className) {
  if (["Handgun", "heavy-weapon", "fire"].includes(className)) return "critical";
  if (className === "smoke") return "high";
  return "low";
}

// -----------------------------------------------
// SYSTEM STATUS
// -----------------------------------------------
export async function getStatus() {
  const { data } = await API.get("/status");
  return data;
}

// -----------------------------------------------
// CAMERAS
// GET /api/cameras → { id, name, type, status }
// -----------------------------------------------
export async function getCameras() {
  const { data } = await API.get("/cameras");

  return data.map((camera) => ({
    id: camera.id,
    name: camera.name ?? `Camera ${camera.id}`,
    type: camera.type ?? "Unknown",
    // Backend returns "Online"/"Offline"/"Warning" — normalise to lowercase
    status: (camera.status ?? "offline").toLowerCase(),
    // Provide sensible defaults for fields the backend doesn't supply
    location: camera.location ?? "",
    signal: camera.signal ?? 85,
    threatLevel: camera.threat_level ?? "safe",
  }));
}

// -----------------------------------------------
// EVENTS
// GET /api/events → { id, class_name, timestamp, confidence, image_path }
// -----------------------------------------------
export async function getEvents() {
  const { data } = await API.get("/events");

  return data.map((event) => ({
    id: event.id,
    time: formatTimestamp(event.timestamp),
    rawTimestamp: event.timestamp, // e.g. "2026-07-12 16:33:50"
    camera: event.camera ?? "Camera 1",
    threat: event.class_name,
    severity: classifySeverity(event.class_name),
    status: "active",
    confidence: Math.round(event.confidence * 100),
    image: event.image_path ?? null,
  }));
}

// -----------------------------------------------
// STATISTICS
// GET /api/statistics → { total_events, critical, high, medium, low, classes }
// -----------------------------------------------
export async function getStatistics() {
  const { data } = await API.get("/statistics");
  return data;
}

// -----------------------------------------------
// LATEST THREAT
// GET /api/latest-threat → { level, object, confidence (already %), camera, timestamp, snapshot }
// -----------------------------------------------
export async function getLatestThreat() {
  const { data } = await API.get("/latest-threat");

  // Backend returns { status: "No Threat" } when nothing detected
  if (!data || data.status === "No Threat" || !data.level) return null;

  return {
    level: data.level.toLowerCase(),         // "critical" | "high" | "low"
    object: data.object,
    // Backend already multiplied confidence by 100
    confidence: Math.round(data.confidence),
    camera: data.camera ?? "Camera 1",
    timestamp: formatTimestamp(data.timestamp),
    rawTimestamp: data.timestamp,             // e.g. "2026-07-12 16:33:50"
    snapshot: data.snapshot ?? null,
    severity: classifySeverity(data.object),
  };
}

// -----------------------------------------------
// SNAPSHOTS
// GET /api/snapshots → [{ id, timestamp, class_name, confidence, image_path }]
// -----------------------------------------------
export async function getSnapshots() {
  const { data } = await API.get("/snapshots");

  return data.map((snap) => ({
    id: snap.id,
    time: formatTimestamp(snap.timestamp),
    rawTimestamp: snap.timestamp,
    threat: snap.class_name,
    severity: classifySeverity(snap.class_name),
    confidence: Math.round(snap.confidence * 100),
    imagePath: snap.image_path ?? null,
    // Correct URL: Flask blueprint prefix is /api, so route is /api/snapshots/<filename>
    imageUrl: snap.image_path
      ? `http://127.0.0.1:5000/api/snapshots/${encodeURIComponent(snap.image_path.split(/[\\/]/).pop())}`
      : null,
  }));
}

// -----------------------------------------------
// Utility: format ISO/datetime timestamp to HH:MM
// -----------------------------------------------
function formatTimestamp(ts) {
  if (!ts) return "--:--";
  // If it's already a short time string like "HH:MM:SS", slice it
  if (/^\d{2}:\d{2}/.test(ts)) return ts.slice(0, 5);
  // Try parsing as a date
  try {
    const d = new Date(ts);
    if (!isNaN(d)) {
      return d.toLocaleTimeString("en-US", { hour12: false, hour: "2-digit", minute: "2-digit" });
    }
  } catch {
    // fall through
  }
  return ts;
}