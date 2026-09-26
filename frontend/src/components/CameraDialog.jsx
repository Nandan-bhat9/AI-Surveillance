import { useState, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { X, Camera, Wifi, Monitor, Video, HardDrive, Server, MapPin, Navigation, ExternalLink } from "lucide-react";

// -----------------------------------------------
// Source-type hint helper
// -----------------------------------------------
const TYPE_OPTIONS = [
  { value: "Webcam",     label: "Webcam",       icon: Camera,    hint: "Device index (e.g. 0, 1, 2)" },
  { value: "IP Webcam",  label: "IP Webcam",    icon: Monitor,   hint: "http://192.168.x.x:8080/video" },
  { value: "IP Camera",  label: "IP Camera",    icon: Monitor,   hint: "http://192.168.x.x/stream" },
  { value: "RTSP",       label: "RTSP Stream",  icon: Wifi,      hint: "rtsp://user:pass@ip/stream" },
  { value: "NVR",        label: "NVR",          icon: Server,    hint: "rtsp://nvr-ip/ch1/main" },
  { value: "DVR",        label: "DVR",          icon: HardDrive, hint: "rtsp://dvr-ip/ch1/main" },
  { value: "File",       label: "Video File",   icon: Video,     hint: "Absolute path e.g. C:/videos/test.mp4" },
];


const RESOLUTION_OPTIONS = [
  "Auto", "3840x2160", "1920x1080", "1280x720", "640x480", "320x240",
];

const DEFAULT_FORM = {
  name: "",
  location: "",
  latitude: "",
  longitude: "",
  source: "",
  type: "Webcam",
  fps: 30,
  resolution: "Auto",
  enabled: true,
};

// -----------------------------------------------
// Form field wrapper
// -----------------------------------------------
function Field({ label, children }) {
  return (
    <div className="space-y-1.5">
      <label className="block text-[11px] font-mono uppercase tracking-widest text-muted-foreground">
        {label}
      </label>
      {children}
    </div>
  );
}

// -----------------------------------------------
// CameraDialog — shared Add & Edit modal
// -----------------------------------------------
export default function CameraDialog({ open, camera = null, onSave, onClose }) {
  const isEdit = camera !== null;

  const [form, setForm] = useState(DEFAULT_FORM);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");

  // Populate form when editing
  useEffect(() => {
    if (open) {
      if (isEdit) {
        setForm({
          name: camera.name ?? "",
          location: camera.location ?? "",
          latitude: camera.latitude != null ? String(camera.latitude) : "",
          longitude: camera.longitude != null ? String(camera.longitude) : "",
          source: camera.source ?? "",
          type: camera.type ?? "Webcam",
          fps: camera.fps ?? 30,
          resolution: camera.resolution && camera.resolution !== "Unknown"
            ? camera.resolution
            : "Auto",
          enabled: camera.enabled ?? true,
        });
      } else {
        setForm(DEFAULT_FORM);
      }
      setError("");
    }
  }, [open, camera, isEdit]);

  if (!open) return null;

  const set = (field, value) => setForm((f) => ({ ...f, [field]: value }));

  const currentType = TYPE_OPTIONS.find((t) => t.value === form.type) ?? TYPE_OPTIONS[0];

  const hasCoords = form.latitude !== "" && form.longitude !== "" &&
    !isNaN(Number(form.latitude)) && !isNaN(Number(form.longitude));

  const mapsSearchUrl = form.location.trim()
    ? `https://www.google.com/maps/search/${encodeURIComponent(form.location.trim())}`
    : "https://www.google.com/maps";

  const mapsCoordUrl = hasCoords
    ? `https://www.google.com/maps?q=${form.latitude},${form.longitude}`
    : null;

  /**
   * Smart paste handler for the latitude field.
   * Google Maps copies coordinates as "lat, lng" (e.g. "12.8714, 74.8431").
   * When that pattern is detected, we auto-split into both fields.
   */
  const handleLatPaste = (e) => {
    const text = (e.clipboardData || window.clipboardData).getData("text").trim();
    // Match two numbers optionally separated by comma/space/semicolon
    const match = text.match(
      /^(-?\d+\.?\d*)\s*[,;\s]\s*(-?\d+\.?\d*)$/
    );
    if (match) {
      e.preventDefault();
      const lat = match[1];
      const lng = match[2];
      const latNum = Number(lat);
      const lngNum = Number(lng);
      // Basic sanity check to ensure lat/lng are in valid range
      if (latNum >= -90 && latNum <= 90 && lngNum >= -180 && lngNum <= 180) {
        setForm((f) => ({ ...f, latitude: lat, longitude: lng }));
        return;
      }
    }
    // Fall through — let normal paste happen
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");

    if (!form.name.trim()) { setError("Camera name is required."); return; }
    if (!form.source.trim()) { setError("Source / URL is required."); return; }

    // Validate coordinates if partially filled
    const latVal = form.latitude.trim();
    const lngVal = form.longitude.trim();
    if ((latVal && !lngVal) || (!latVal && lngVal)) {
      setError("Both latitude and longitude must be provided, or leave both empty.");
      return;
    }
    if (latVal && lngVal) {
      const lat = Number(latVal);
      const lng = Number(lngVal);
      if (isNaN(lat) || lat < -90 || lat > 90) {
        setError("Latitude must be between -90 and 90."); return;
      }
      if (isNaN(lng) || lng < -180 || lng > 180) {
        setError("Longitude must be between -180 and 180."); return;
      }
    }

    setSaving(true);
    try {
      await onSave({
        name: form.name.trim(),
        location: form.location.trim(),
        latitude: latVal ? Number(latVal) : null,
        longitude: lngVal ? Number(lngVal) : null,
        source: form.source.trim(),
        type: form.type,
        fps: Number(form.fps),
        resolution: form.resolution === "Auto" ? "Unknown" : form.resolution,
        enabled: form.enabled,
      });
      onClose();
    } catch (err) {
      setError(err?.response?.data?.error ?? err?.message ?? "Save failed.");
    } finally {
      setSaving(false);
    }
  };

  return (
    <AnimatePresence>
      {open && (
        <div className="fixed inset-0 z-50 flex items-center justify-center">
          {/* Backdrop */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="absolute inset-0 bg-black/75 backdrop-blur-sm"
            onClick={onClose}
          />

          {/* Panel */}
          <motion.div
            initial={{ opacity: 0, scale: 0.93, y: 16 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.93, y: 16 }}
            transition={{ type: "spring", stiffness: 380, damping: 32 }}
            className="relative bg-card border border-border rounded-2xl p-6 w-full max-w-lg shadow-2xl z-10 mx-4 max-h-[90vh] overflow-y-auto"
            onClick={(e) => e.stopPropagation()}
          >
            {/* Header */}
            <div className="flex items-center justify-between mb-6">
              <div className="flex items-center gap-2.5">
                <div className="w-7 h-7 rounded-lg bg-primary/10 flex items-center justify-center">
                  <Camera className="w-4 h-4 text-primary" />
                </div>
                <h2 className="text-sm font-bold font-mono uppercase tracking-widest text-foreground">
                  {isEdit ? "Edit Camera" : "Add Camera"}
                </h2>
              </div>
              <button
                onClick={onClose}
                className="p-1.5 rounded-lg hover:bg-muted/50 transition-colors text-muted-foreground hover:text-foreground cursor-pointer"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <form onSubmit={handleSubmit} className="space-y-4">
              {/* Name */}
              <Field label="Camera Name">
                <input
                  id="camera-name"
                  type="text"
                  required
                  placeholder="e.g. Entrance Cam"
                  value={form.name}
                  onChange={(e) => set("name", e.target.value)}
                  className="w-full bg-background border border-border rounded-lg px-3 py-2.5 text-sm focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary/40 transition-all"
                />
              </Field>

              {/* Location */}
              <Field label="Location">
                <div className="relative">
                  <MapPin className="absolute left-3 top-1/2 -translate-y-1/2 w-3.5 h-3.5 text-muted-foreground pointer-events-none" />
                  <input
                    id="camera-location"
                    type="text"
                    placeholder="e.g. Main Gate, Floor 2 — Room 204"
                    value={form.location}
                    onChange={(e) => set("location", e.target.value)}
                    className="w-full bg-background border border-border rounded-lg pl-8 pr-3 py-2.5 text-sm focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary/40 transition-all"
                  />
                </div>
              </Field>

              {/* GPS Coordinates */}
              <Field label="GPS Coordinates">
                <div className="space-y-2">
                  <div className="grid grid-cols-2 gap-2">
                    <div className="relative">
                      <input
                        id="camera-latitude"
                        type="number"
                        step="any"
                        min="-90"
                        max="90"
                        placeholder="Latitude (e.g. 12.8714)"
                        value={form.latitude}
                        onChange={(e) => set("latitude", e.target.value)}
                        onPaste={handleLatPaste}
                        className="w-full bg-background border border-border rounded-lg px-3 py-2.5 text-sm font-mono focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary/40 transition-all"
                      />
                    </div>
                    <div className="relative">
                      <input
                        id="camera-longitude"
                        type="number"
                        step="any"
                        min="-180"
                        max="180"
                        placeholder="Longitude (e.g. 74.8431)"
                        value={form.longitude}
                        onChange={(e) => set("longitude", e.target.value)}
                        className="w-full bg-background border border-border rounded-lg px-3 py-2.5 text-sm font-mono focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary/40 transition-all"
                      />
                    </div>
                  </div>

                  {/* Helper buttons */}
                  <div className="flex items-center gap-2">
                    <a
                      href={mapsSearchUrl}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1.5 px-3 py-1.5 text-[10px] font-mono uppercase tracking-wider rounded-md border border-border bg-background text-muted-foreground hover:text-foreground hover:border-primary/40 transition-all cursor-pointer"
                    >
                      <Navigation className="w-3 h-3" />
                      Find on Google Maps
                      <ExternalLink className="w-2.5 h-2.5 opacity-50" />
                    </a>
                    {hasCoords && (
                      <a
                        href={mapsCoordUrl}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="inline-flex items-center gap-1.5 px-3 py-1.5 text-[10px] font-mono uppercase tracking-wider rounded-md border border-emerald-500/30 bg-emerald-950/20 text-emerald-400 hover:bg-emerald-950/40 transition-all cursor-pointer"
                      >
                        <MapPin className="w-3 h-3" />
                        Preview on Map
                        <ExternalLink className="w-2.5 h-2.5 opacity-50" />
                      </a>
                    )}
                  </div>

                  <p className="text-[10px] font-mono text-muted-foreground/60 leading-relaxed">
                    💡 <strong className="text-muted-foreground/80">Quick paste:</strong> In Google Maps, right-click any location and click the coordinates shown at the top — then paste directly into the Latitude field and both values fill automatically.
                    Alternatively, open Google Maps → right-click → copy coordinates → paste.
                    These will be included as a map link in alert emails.
                  </p>
                </div>
              </Field>

              {/* Type selector */}
              <Field label="Camera Type">
              <div className="grid grid-cols-4 gap-1.5">
                  {TYPE_OPTIONS.map((opt) => {
                    const Icon = opt.icon;
                    return (
                      <button
                        key={opt.value}
                        type="button"
                        onClick={() => set("type", opt.value)}
                        className={`flex flex-col items-center gap-1 py-2.5 px-2 rounded-lg border text-xs font-mono transition-all cursor-pointer ${
                          form.type === opt.value
                            ? "border-primary bg-primary/10 text-primary"
                            : "border-border bg-background text-muted-foreground hover:border-primary/40 hover:text-foreground"
                        }`}
                      >
                        <Icon className="w-4 h-4" />
                        {opt.label}
                      </button>
                    );
                  })}
                </div>
              </Field>

              {/* Source / URL */}
              <Field label={`Source — ${currentType.hint}`}>
                <input
                  id="camera-source"
                  type="text"
                  required
                  placeholder={currentType.hint}
                  value={form.source}
                  onChange={(e) => set("source", e.target.value)}
                  className="w-full bg-background border border-border rounded-lg px-3 py-2.5 text-sm font-mono focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary/40 transition-all"
                />
              </Field>

              {/* FPS + Resolution row */}
              <div className="grid grid-cols-2 gap-3">
                <Field label="Target FPS">
                  <input
                    id="camera-fps"
                    type="number"
                    min={1}
                    max={120}
                    value={form.fps}
                    onChange={(e) => set("fps", e.target.value)}
                    className="w-full bg-background border border-border rounded-lg px-3 py-2.5 text-sm focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary/40 transition-all"
                  />
                </Field>
                <Field label="Resolution">
                  <select
                    id="camera-resolution"
                    value={form.resolution}
                    onChange={(e) => set("resolution", e.target.value)}
                    className="w-full bg-background border border-border rounded-lg px-3 py-2.5 text-sm focus:border-primary focus:outline-none transition-all"
                  >
                    {RESOLUTION_OPTIONS.map((r) => (
                      <option key={r}>{r}</option>
                    ))}
                  </select>
                </Field>
              </div>

              {/* Enabled toggle */}
              <div className="flex items-center justify-between bg-background border border-border rounded-lg px-4 py-3">
                <div>
                  <p className="text-sm font-medium text-foreground">Enable Camera</p>
                  <p className="text-xs text-muted-foreground font-mono">
                    Start streaming on save
                  </p>
                </div>
                <button
                  type="button"
                  role="switch"
                  aria-checked={form.enabled}
                  onClick={() => set("enabled", !form.enabled)}
                  className={`relative w-11 h-6 rounded-full transition-colors cursor-pointer focus:outline-none ${
                    form.enabled ? "bg-primary" : "bg-muted"
                  }`}
                >
                  <span
                    className={`absolute top-0.5 left-0.5 w-5 h-5 bg-white rounded-full shadow transition-transform ${
                      form.enabled ? "translate-x-5" : "translate-x-0"
                    }`}
                  />
                </button>
              </div>

              {/* Error */}
              {error && (
                <p className="text-xs text-red-400 font-mono bg-red-950/40 border border-red-500/30 rounded-lg px-3 py-2">
                  {error}
                </p>
              )}

              {/* Actions */}
              <div className="flex justify-end gap-3 pt-1">
                <button
                  type="button"
                  onClick={onClose}
                  disabled={saving}
                  className="px-4 py-2 text-xs font-mono uppercase text-muted-foreground hover:text-foreground border border-border rounded-lg transition-colors cursor-pointer"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={saving}
                  className="px-5 py-2 text-xs font-mono uppercase bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-all shadow-[0_0_14px_rgba(229,9,20,0.25)] disabled:opacity-50 cursor-pointer flex items-center gap-2"
                >
                  {saving ? (
                    <>
                      <span className="w-3 h-3 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                      Saving…
                    </>
                  ) : isEdit ? (
                    "Update Camera"
                  ) : (
                    "Add Camera"
                  )}
                </button>
              </div>
            </form>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
}
