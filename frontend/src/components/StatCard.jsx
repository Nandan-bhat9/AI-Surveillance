import { motion } from 'framer-motion';

export default function StatCard({ label, value, icon: Icon, color, delay = 0 }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay }}
      className="bg-card border border-border p-6 rounded-xl flex items-start justify-between"
    >
      <div>
        <div className="text-3xl font-bold font-mono text-foreground mb-1">{value}</div>
        <div className="text-xs text-muted-foreground uppercase tracking-widest">{label}</div>
      </div>
      {Icon && <Icon className={`w-6 h-6 opacity-80 ${color}`} />}
    </motion.div>
  );
}
