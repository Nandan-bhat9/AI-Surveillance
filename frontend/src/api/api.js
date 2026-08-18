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
  if (["smoke", "violence"].includes(className)) return "high";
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
// GET /api/status (legacy)
// -----------------------------------------------
export async function getStatus() {
  const { data } = await API.get("/status");
  return data;
}

// -----------------------------------------------
// SYSTEM STATUS PANEL — Phase 6
// GET /api/system/status
// -----------------------------------------------
export async function getSystemStatus() {
  const { data } = await API.get("/system/status");
  return data;
}

// -----------------------------------------------
// PERFORMANCE METRICS — Phase 6
// GET /api/performance
// -----------------------------------------------
export async function getPerformance() {
  const { data } = await API.get("/performance");
  return data;
}

// -----------------------------------------------
// STORAGE INFO — Phase 6
// GET /api/storage
// -----------------------------------------------
export async function getStorage() {
  const { data } = await API.get("/storage");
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
    // Violence detection — last event within past 5 min (or null)
    lastViolence: camera.last_violence ?? null,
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

/** GET /api/camera/:id/diagnostics */
export async function getCameraDiagnostics(id) {
  const { data } = await API.get(`/camera/${id}/diagnostics`);
  return data;
}

/** POST /api/camera/:id/restart */
export async function restartCameraStream(id) {
  const { data } = await API.post(`/camera/${id}/restart`);
  return data;
}

// -----------------------------------------------
// EVENTS — Phase 2 + Phase 6 extensions
// -----------------------------------------------

/** Normalize a raw event row */
function normalizeEvent(event) {
  return {
    id: event.id,
    time: formatTimestamp(event.timestamp),
    rawTimestamp: event.timestamp,
    camera: event.camera_name ?? event.camera ?? "Camera 1",
    threat: event.class_name,
    severity: classifySeverity(event.class_name),
    status: event.status ?? "new",
    confidence: Math.round((event.confidence ?? 0) * 100),
    image: event.image_path ?? null,
    notes: event.notes ?? "",
    reviewedBy: event.reviewed_by ?? "",
    reviewedAt: event.reviewed_at ?? "",
    threatLevel: event.threat_level ?? "",
    bbox: {
      x1: event.x1,
      y1: event.y1,
      x2: event.x2,
      y2: event.y2,
    },
    processingTimeMs: event.processing_time_ms ?? 0,
  };
}

/** GET /api/events */
export async function getEvents() {
  const { data } = await API.get("/events");
  if (Array.isArray(data)) return data.map(normalizeEvent);
  return (data.events ?? []).map(normalizeEvent);
}

/**
 * GET /api/events with full filter/sort/pagination support
 * params: { camera, threat, confidence_min, confidence_max,
 *           date_from, date_to, status, class: className,
 *           sort, page, per_page }
 */
export async function getFilteredEvents(params = {}) {
  const { data } = await API.get("/events", { params });
  const rows = Array.isArray(data) ? data : (data.events ?? []);
  const total = data.total ?? rows.length;
  return { events: rows.map(normalizeEvent), total };
}

/** GET /api/events/:id */
export async function getEvent(id) {
  const { data } = await API.get(`/events/${id}`);
  return normalizeEvent(data);
}

/** POST /api/events/:id/acknowledge */
export async function acknowledgeEvent(id) {
  const { data } = await API.post(`/events/${id}/acknowledge`);
  return data;
}

/** POST /api/events/:id/close */
export async function closeEvent(id) {
  const { data } = await API.post(`/events/${id}/close`);
  return data;
}

/** DELETE /api/events/:id */
export async function deleteEvent(id) {
  const { data } = await API.delete(`/events/${id}`);
  return data;
}

/** DELETE /api/events/bulk-delete  body: { ids: [] } */
export async function bulkDeleteEvents(ids) {
  const { data } = await API.delete("/events/bulk-delete", { data: { ids } });
  return data;
}

/** PATCH /api/events/:id/notes  body: { notes } */
export async function updateEventNotes(id, notes) {
  const { data } = await API.patch(`/events/${id}/notes`, { notes });
  return data;
}

// -----------------------------------------------
// CLIENT-SIDE EXPORT HELPERS
// -----------------------------------------------

export function exportToCSV(events) {
  const headers = ["ID", "Time", "Camera", "Threat", "Severity", "Status", "Confidence (%)"];
  const rows = events.map((e) => [
    e.id, e.time, e.camera, e.threat, e.severity, e.status, e.confidence,
  ]);
  const csv = [headers, ...rows]
    .map((row) => row.map((cell) => `"${String(cell ?? "").replace(/"/g, '""')}"`).join(","))
    .join("\n");
  const blob = new Blob([csv], { type: "text/csv;charset=utf-8;" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `events_${new Date().toISOString().slice(0, 10)}.csv`;
  a.click();
  URL.revokeObjectURL(url);
}

export function exportToJSON(events) {
  const blob = new Blob([JSON.stringify(events, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `events_${new Date().toISOString().slice(0, 10)}.json`;
  a.click();
  URL.revokeObjectURL(url);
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
// SNAPSHOTS — Phase 6 enhanced
// -----------------------------------------------

function normalizeSnapshot(snap) {
  return {
    id: snap.id,
    time: formatTimestamp(snap.timestamp),
    rawTimestamp: snap.timestamp,
    threat: snap.class_name,
    severity: classifySeverity(snap.class_name),
    confidence: Math.round((snap.confidence ?? 0) * 100),
    imagePath: snap.image_path ?? null,
    camera: snap.camera_name ?? "Unknown",
    threatLevel: snap.threat_level ?? "",
    fileSizeBytes: snap.file_size ?? 0,
    resolution: snap.snap_resolution ?? "",
    imageUrl: snap.image_path
      ? `http://127.0.0.1:5000/api/snapshots/${encodeURIComponent(
          snap.image_path.split(/[\\\/]/).pop()
        )}`
      : null,
  };
}

/** GET /api/snapshots (simple) */
export async function getSnapshots() {
  const { data } = await API.get("/snapshots");
  if (Array.isArray(data)) return data.map(normalizeSnapshot);
  return (data.snapshots ?? []).map(normalizeSnapshot);
}

/**
 * GET /api/snapshots with filters
 * params: { camera, threat, filename, date_from, date_to, page, per_page }
 */
export async function getFilteredSnapshots(params = {}) {
  const { data } = await API.get("/snapshots", { params });
  const rows = Array.isArray(data) ? data : (data.snapshots ?? []);
  const total = data.total ?? rows.length;
  return { snapshots: rows.map(normalizeSnapshot), total };
}

/** DELETE /api/snapshots/:id */
export async function deleteSnapshot(id) {
  const { data } = await API.delete(`/snapshots/${id}`);
  return data;
}

/** DELETE /api/snapshots/bulk-delete  body: { ids: [] } */
export async function bulkDeleteSnapshots(ids) {
  const { data } = await API.delete("/snapshots/bulk-delete", { data: { ids } });
  return data;
}

// -----------------------------------------------
// NOTIFICATIONS — Phase 6
// -----------------------------------------------

/** GET /api/notifications */
export async function getNotifications(limit = 50) {
  const { data } = await API.get("/notifications", { params: { limit } });
  return data; // { notifications: [], unread_count: N }
}

/** PATCH /api/notifications/:id/read */
export async function markNotificationRead(id) {
  const { data } = await API.patch(`/notifications/${id}/read`);
  return data;
}

/** POST /api/notifications/read-all */
export async function markAllNotificationsRead() {
  const { data } = await API.post("/notifications/read-all");
  return data;
}

// -----------------------------------------------
// GLOBAL SEARCH — Phase 6
// GET /api/search?q=query
// -----------------------------------------------
export async function globalSearch(query) {
  const { data } = await API.get("/search", { params: { q: query } });
  return data; // { events: [], cameras: [], snapshots: [] }
}

// -----------------------------------------------
// SETTINGS — Phase 5
// -----------------------------------------------

/** GET /api/settings → {key: value, ...} */
export async function getSettings() {
  const { data } = await API.get("/settings");
  return data;
}

/** PUT /api/settings  — bulk update {key: value, ...} */
export async function updateSettings(payload) {
  const { data } = await API.put("/settings", payload);
  return data;
}

/** POST /api/settings/reset → resets all to defaults */
export async function resetSettings() {
  const { data } = await API.post("/settings/reset");
  return data.settings; // returns the full settings dict after reset
}

// -----------------------------------------------
// FACTORY RESET
// POST /api/system/factory-reset
// -----------------------------------------------

/** Wipe ALL events, snapshots (files + DB) and notifications for a fresh start. */
export async function factoryReset() {
  const { data } = await API.post("/system/factory-reset");
  return data; // { success, events_deleted, snapshots_deleted, files_deleted, notifications_deleted }
}

// -----------------------------------------------
// AI MODELS
// GET /api/models
// -----------------------------------------------

/** GET /api/models → returns list of active/discovered YOLO models */
export async function getModels() {
  const { data } = await API.get("/models");
  return data;
}