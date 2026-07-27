import axios from "axios";

// -----------------------------------------------
// Axios instance pointed at Flask API backend
// -----------------------------------------------
const API = axios.create({
  baseURL: "http://127.0.0.1:5000/api",
  timeout: 8000,
});

// -----------------------------------------------
// Helper: classify severity from class_name
// -----------------------------------------------
export function classifySeverity(className) {
  if (!className) return "low";
  if (["Handgun", "heavy-weapon", "fire"].includes(className)) return "critical";
  if (className === "smoke") return "high";
  return "low";
}

// -----------------------------------------------
// Utility: format ISO/datetime timestamp to HH:MM
// -----------------------------------------------
export function formatTimestamp(ts) {
  if (!ts) return "--:--";
  if (/^\d{2}:\d{2}/.test(ts)) return ts.slice(0, 5);
  try {
    const d = new Date(ts.includes("T") ? ts : ts.replace(" ", "T"));
    if (!isNaN(d.getTime())) {
      return d.toLocaleTimeString("en-US", {
        hour12: false,
        hour: "2-digit",
        minute: "2-digit",
      });
    }
  } catch {
    // fall through
  }
  return ts;
}

// -----------------------------------------------
// Video feed URL helper (Phase 4)
// -----------------------------------------------
export function videoFeedUrl(cameraId) {
  return `http://127.0.0.1:5000/api/video_feed/${cameraId}`;
}

// -----------------------------------------------
// SYSTEM STATUS
// GET /api/status
// -----------------------------------------------
export async function getStatus() {
  const { data } = await API.get("/status");
  return data;
}

// -----------------------------------------------
// CAMERAS — Phase 2
// -----------------------------------------------

/** Normalize a raw camera object from the backend */
function normalizeCamera(camera) {
  return {
    id: camera.id,
    name: camera.name ?? `Camera ${camera.id}`,
    source: camera.source ?? "",
    type: camera.type ?? "Webcam",
    status: (camera.status ?? "Offline").toLowerCase(),
    enabled: Boolean(camera.enabled ?? true),
    fps: camera.fps ?? 30,
    last_seen: camera.last_seen ?? null,
    resolution: camera.resolution ?? "Unknown",
    // Legacy / UI fields
    location: camera.location ?? "",
    signal: camera.signal ?? 95,
    threatLevel: camera.threat_level ?? "safe",
  };
}

/** GET /api/cameras */
export async function getCameras() {
  const { data } = await API.get("/cameras");
  return data.map(normalizeCamera);
}

/** POST /api/cameras */
export async function addCamera(payload) {
  const { data } = await API.post("/cameras", payload);
  return normalizeCamera(data);
}

/** PUT /api/cameras/:id */
export async function updateCamera(id, payload) {
  const { data } = await API.put(`/cameras/${id}`, payload);
  return normalizeCamera(data);
}

/** DELETE /api/cameras/:id */
export async function deleteCamera(id) {
  const { data } = await API.delete(`/cameras/${id}`);
  return data;
}

/** PATCH /api/cameras/:id/toggle */
export async function toggleCamera(id) {
  const { data } = await API.patch(`/cameras/${id}/toggle`);
  return normalizeCamera(data);
}

// -----------------------------------------------
// EVENTS
// GET /api/events
// -----------------------------------------------
export async function getEvents() {
  const { data } = await API.get("/events");

  return data.map((event) => ({
    id: event.id,
    time: formatTimestamp(event.timestamp),
    rawTimestamp: event.timestamp,
    camera: event.camera_name ?? event.camera ?? "Camera 1",
    threat: event.class_name,
    severity: classifySeverity(event.class_name),
    status: "active",
    confidence: Math.round((event.confidence ?? 0) * 100),
    image: event.image_path ?? null,
  }));
}

// -----------------------------------------------
// STATISTICS
// GET /api/statistics
// -----------------------------------------------
export async function getStatistics() {
  const { data } = await API.get("/statistics");
  return data;
}

// -----------------------------------------------
// LATEST THREAT
// GET /api/latest-threat
// -----------------------------------------------
export async function getLatestThreat() {
  const { data } = await API.get("/latest-threat");

  if (!data || data.status === "No Threat" || !data.level) return null;

  return {
    level: data.level.toLowerCase(),
    object: data.object,
    confidence: Math.round(data.confidence ?? 0),
    camera: data.camera ?? "Camera 1",
    timestamp: formatTimestamp(data.timestamp),
    rawTimestamp: data.timestamp,
    snapshot: data.snapshot ?? null,
    severity: classifySeverity(data.object),
  };
}

// -----------------------------------------------
// SNAPSHOTS
// GET /api/snapshots
// -----------------------------------------------
export async function getSnapshots() {
  const { data } = await API.get("/snapshots");

  return data.map((snap) => ({
    id: snap.id,
    time: formatTimestamp(snap.timestamp),
    rawTimestamp: snap.timestamp,
    threat: snap.class_name,
    severity: classifySeverity(snap.class_name),
    confidence: Math.round((snap.confidence ?? 0) * 100),
    imagePath: snap.image_path ?? null,
    imageUrl: snap.image_path
      ? `http://127.0.0.1:5000/api/snapshots/${encodeURIComponent(
          snap.image_path.split(/[\\\/]/).pop()
        )}`
      : null,
  }));
}