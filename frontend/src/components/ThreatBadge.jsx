const BADGE_CLASSES = {
  critical: 'bg-red-950/60 text-red-400 border-red-500/50',
  high:     'bg-orange-950/60 text-orange-400 border-orange-500/50',
  medium:   'bg-yellow-950/60 text-yellow-400 border-yellow-500/50',
  safe:     'bg-green-950/60 text-green-400 border-green-500/50',
  low:      'bg-green-950/60 text-green-400 border-green-500/50',
};

export default function ThreatBadge({ level, className = '' }) {
  const cls = BADGE_CLASSES[level] ?? 'bg-zinc-900 text-zinc-400 border-zinc-600';
  return (
    <span
      className={`inline-block text-[10px] px-2 py-0.5 rounded border font-mono font-bold uppercase tracking-wider ${cls} ${className}`}
    >
      {level}
    </span>
  );
}
