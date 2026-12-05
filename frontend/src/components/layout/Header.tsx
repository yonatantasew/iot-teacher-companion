import React from 'react';
import { Server } from 'lucide-react';

interface HeaderProps {
  certifiedCount: number;
  totalModules: number;
  onOpenServices?: () => void;
}

export const Header: React.FC<HeaderProps> = ({ certifiedCount, totalModules, onOpenServices }) => {
  const pct = Math.round((certifiedCount / totalModules) * 100);

  const getLevelBadge = () => {
    if (certifiedCount >= 10) return { title: 'Level: Master Instructor (100%)', color: 'bg-emerald-500/20 text-emerald-300 border-emerald-500/30' };
    if (certifiedCount >= 7) return { title: 'Level: Senior Instructor', color: 'bg-cyan-500/20 text-cyan-300 border-cyan-500/30' };
    if (certifiedCount >= 3) return { title: 'Level: Certified Trainer', color: 'bg-indigo-500/20 text-indigo-300 border-indigo-500/30' };
    if (certifiedCount >= 1) return { title: 'Level: Associate Trainer', color: 'bg-amber-500/20 text-amber-300 border-amber-500/30' };
    return { title: 'Level: Candidate', color: 'bg-zinc-800 text-zinc-400 border-zinc-700' };
  };

  const badge = getLevelBadge();

  return (
    <header className="flex flex-col sm:flex-row items-start sm:items-center justify-between px-6 py-3 bg-zinc-950/90 border-b border-zinc-800 backdrop-blur-md sticky top-0 z-40 gap-3">
      <div className="flex items-center space-x-3">
        <div className="h-2.5 w-2.5 rounded-full bg-emerald-400 animate-pulse flex-shrink-0" />
        <span className="text-xs font-semibold uppercase tracking-wider text-zinc-300">
          IoT Master Instructor Qualification Academy
        </span>
        <span className="hidden md:inline text-xs text-zinc-600">|</span>
        <span className="hidden md:inline text-xs text-zinc-400">
          Advanced Solutions (25 Trainees, 2 Rounds)
        </span>
      </div>

      <div className="flex items-center space-x-4 self-end sm:self-auto">
        <div className="flex items-center space-x-2.5">
          <span className="text-xs text-zinc-400 hidden sm:inline">Qualification:</span>
          <div className="w-28 sm:w-36 bg-zinc-800 rounded-full h-2 overflow-hidden">
            <div
              className="bg-gradient-to-r from-cyan-500 to-emerald-400 h-2 rounded-full transition-all duration-500"
              style={{ width: `${pct}%` }}
            />
          </div>
          <span className="text-xs font-mono text-cyan-300 font-semibold">
            {certifiedCount}/{totalModules} Passed
          </span>
        </div>

        {onOpenServices && (
          <button
            onClick={onOpenServices}
            className="flex items-center gap-1.5 px-2.5 py-1 rounded-lg text-xs font-semibold bg-zinc-900 hover:bg-zinc-800 text-zinc-300 border border-zinc-700 hover:border-cyan-500/50 transition cursor-pointer"
            title="Manage Docker containers and multi-tier services"
          >
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
            <Server className="w-3.5 h-3.5 text-cyan-400" />
            <span className="hidden sm:inline">Services</span>
          </button>
        )}

        <span className={`px-2.5 py-0.5 rounded-full text-[11px] font-semibold border ${badge.color}`}>
          {badge.title}
        </span>
      </div>
    </header>
  );
};
