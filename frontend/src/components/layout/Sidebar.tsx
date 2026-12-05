import React from 'react';
import type { ModuleData } from '../../types/curriculum';

interface SidebarProps {
  modules: ModuleData[];
  currentModuleId: number;
  passedExams: Set<number>;
  onSelectModule: (id: number) => void;
}

export const Sidebar: React.FC<SidebarProps> = ({
  modules,
  currentModuleId,
  passedExams,
  onSelectModule,
}) => {
  return (
    <aside className="w-full lg:w-72 bg-zinc-950/80 border-r border-zinc-800/80 p-4 flex flex-col space-y-2 overflow-y-auto">
      <div className="px-2 py-1 text-[11px] font-mono uppercase tracking-wider text-zinc-500 font-bold flex justify-between items-center">
        <span>Curriculum Modules</span>
        <span className="text-cyan-400 font-bold">10 Units</span>
      </div>

      <div className="space-y-1.5">
        {modules.map((m) => {
          const isPassed = passedExams.has(m.id);
          const isActive = m.id === currentModuleId;

          return (
            <button
              key={m.id}
              onClick={() => onSelectModule(m.id)}
              className={`w-full text-left p-3 rounded-xl transition-all flex items-start space-x-3 cursor-pointer ${
                isActive
                  ? 'bg-cyan-950/40 border border-cyan-500/40 shadow-lg shadow-cyan-950/50'
                  : 'hover:bg-zinc-900/60 border border-transparent text-zinc-400'
              }`}
            >
              <div className="flex-shrink-0 mt-0.5">
                {isPassed ? (
                  <div className="h-5 w-5 rounded-full bg-emerald-500/20 border border-emerald-400 text-emerald-400 flex items-center justify-center text-[10px] font-bold">
                    ✓
                  </div>
                ) : (
                  <div
                    className={`h-5 w-5 rounded-full ${
                      isActive
                        ? 'bg-cyan-500/20 border border-cyan-400 text-cyan-300'
                        : 'bg-zinc-800 border border-zinc-700 text-zinc-400'
                    } flex items-center justify-center text-[10px] font-mono font-bold`}
                  >
                    {m.id}
                  </div>
                )}
              </div>

              <div className="flex-1 min-w-0">
                <div className="flex items-center justify-between">
                  <span
                    className={`text-[10px] font-mono uppercase tracking-wider ${
                      isActive ? 'text-cyan-400 font-bold' : 'text-zinc-500'
                    }`}
                  >
                    Module 0{m.id}
                  </span>
                  <span className="text-[10px] text-zinc-500 font-mono">
                    {m.duration.split(' ')[0]}h
                  </span>
                </div>
                <p
                  className={`text-xs font-medium truncate ${
                    isActive ? 'text-zinc-100 font-semibold' : 'text-zinc-400'
                  }`}
                >
                  {m.title}
                </p>
                <div className="flex items-center gap-1.5 mt-1">
                  <span className="text-[9px] px-1.5 py-0.2 rounded bg-zinc-800/80 text-zinc-400 border border-zinc-700/50 truncate">
                    {m.badge}
                  </span>
                  {isPassed && (
                    <span className="text-[9px] text-emerald-400 font-mono font-bold">
                      PASS
                    </span>
                  )}
                </div>
              </div>
            </button>
          );
        })}
      </div>
    </aside>
  );
};
