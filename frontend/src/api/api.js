import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:5000/api",
});

// ---------------------------
// SYSTEM
// ---------------------------

export async function getStatus() {
  const { data } = await API.get("/status");
  return data;
}

// ---------------------------
// CAMERAS
// ---------------------------

export async function getCameras() {
  const { data } = await API.get("/cameras");

  return data.map((camera) => ({
    id: camera.id,
    name: camera.name,
    type: camera.type,
    status: camera.status.toLowerCase(),
  }));
}

// ---------------------------
// EVENTS
// ---------------------------

export async function getEvents() {
  const { data } = await API.get("/events");

  return data.map((event) => {

    let severity = "low";

    if (
      ["Handgun", "heavy-weapon", "fire"].includes(event.class_name)
    ) {
      severity = "critical";
    } else if (event.class_name === "smoke") {
      severity = "high";
    }

    return {
      id: event.id,
      time: event.timestamp,
      camera: "Camera 1",
      threat: event.class_name,
      severity,
      status: "active",
      confidence: Math.round(event.confidence * 100),
      image: event.image_path,
    };
  });
}

// ---------------------------
// STATISTICS
// ---------------------------

export async function getStatistics() {
  const { data } = await API.get("/statistics");
  return data;
}

// ---------------------------
// LATEST THREAT
// ---------------------------

export async function getLatestThreat() {
  const { data } = await API.get("/latest-threat");

  if (!data || Object.keys(data).length === 0) return null;

  let severity = "low";

  if (
    ["Handgun", "heavy-weapon", "fire"].includes(data.class_name)
  ) {
    severity = "critical";
  } else if (data.class_name === "smoke") {
    severity = "high";
  }

  return {
    ...data,
    severity,
  };
}

// ---------------------------
// SNAPSHOTS
// ---------------------------

export async function getSnapshots() {
  const { data } = await API.get("/snapshots");
  return data;
}