import React from 'react';
import type { ModuleData } from '../../types/curriculum';

interface ModuleHeaderProps {
  module: ModuleData;
  isCertified: boolean;
  onLaunchProjector: () => void;
  onTakeExam: () => void;
}

export const ModuleHeader: React.FC<ModuleHeaderProps> = ({
  module,
  isCertified,
  onLaunchProjector,
  onTakeExam,
}) => {
  return (
    <div className="p-6 bg-gradient-to-r from-zinc-950 via-zinc-900 to-zinc-950 border-b border-zinc-800 flex flex-col md:flex-row md:items-center justify-between gap-4">
      <div className="space-y-1.5">
        <div className="flex flex-wrap items-center gap-2">
          <span className="px-2 py-0.5 rounded text-[11px] font-mono font-bold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
            MODULE 0{module.id}
          </span>
          <span className="text-xs text-zinc-400 font-mono">⏱️ {module.duration}</span>
          {isCertified ? (
            <span className="px-2 py-0.5 rounded text-[11px] font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 flex items-center gap-1">
              <span>✓</span> Certified Master Instructor
            </span>
          ) : (
            <span className="px-2 py-0.5 rounded text-[11px] font-mono bg-amber-500/10 text-amber-300 border border-amber-500/20">
              Exam Pending
            </span>
          )}
        </div>
        <h1 className="text-xl md:text-2xl font-extrabold text-white tracking-tight">
          {module.title}
        </h1>
        <p className="text-xs text-zinc-300 max-w-4xl leading-relaxed">
          {module.objective}
        </p>
      </div>

      <div className="flex items-center gap-2 flex-shrink-0 self-start md:self-auto">
        <button
          onClick={onLaunchProjector}
          className="px-3.5 py-2 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-xs font-semibold text-white flex items-center space-x-1.5 shadow-lg shadow-indigo-500/20 transition-all cursor-pointer"
        >
          <span>📽️</span>
          <span>Projector Mode</span>
        </button>
        <button
          onClick={onTakeExam}
          className="px-3.5 py-2 rounded-lg bg-cyan-600 hover:bg-cyan-500 text-xs font-semibold text-white flex items-center space-x-1.5 shadow-lg shadow-cyan-500/20 transition-all cursor-pointer"
        >
          <span>🎓</span>
          <span>Take Exam</span>
        </button>
      </div>
    </div>
  );
};
