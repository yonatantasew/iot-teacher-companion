import React from 'react';
import type { ModuleData } from '../../types/curriculum';

interface TeacherNotesViewProps {
  module: ModuleData;
}

export const TeacherNotesView: React.FC<TeacherNotesViewProps> = ({ module }) => {
  const { teacherNotes } = module;

  return (
    <div className="space-y-6 max-w-5xl">
      {/* ELI5 Mental Model */}
      <div className="bg-amber-950/20 border border-amber-500/40 rounded-xl p-5 sm:p-6 space-y-2">
        <span className="text-xs font-bold uppercase tracking-wider text-amber-400 flex items-center gap-1.5">
          <span>👶 Explain Like I'm 5 (The Core Mental Model)</span>
        </span>
        <p className="text-xs sm:text-sm text-amber-200 leading-relaxed font-mono">
          {teacherNotes.eli5}
        </p>
      </div>

      {/* Socratic Icebreaker */}
      {teacherNotes.icebreaker && (
        <div className="bg-indigo-950/20 border border-indigo-500/30 rounded-xl p-5 space-y-2">
          <span className="text-xs font-bold uppercase tracking-wider text-indigo-400 flex items-center gap-1.5">
            <span>🎯 Socratic Classroom Icebreaker (Minute 0 Challenge)</span>
          </span>
          <p className="text-xs sm:text-[13px] text-indigo-200 leading-relaxed">
            {teacherNotes.icebreaker}
          </p>
        </div>
      )}

      {/* 5-Minute Live Teacher Demo Script */}
      {teacherNotes.liveDemo && (
        <div className="bg-emerald-950/20 border border-emerald-500/30 rounded-xl p-5 space-y-2">
          <span className="text-xs font-bold uppercase tracking-wider text-emerald-400 flex items-center gap-1.5">
            <span>⚡ 5-Minute Live Teacher Demo Script</span>
          </span>
          <p className="text-xs text-emerald-200 leading-relaxed font-mono">
            {teacherNotes.liveDemo}
          </p>
        </div>
      )}

      {/* Whiteboard Drawing Guide */}
      <div className="bg-zinc-900/70 border border-zinc-800 rounded-xl p-5 sm:p-6 space-y-3">
        <span className="text-xs font-bold uppercase tracking-wider text-cyan-400 block">
          ✏️ What to Draw on the Whiteboard in Class
        </span>
        <pre className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-emerald-400 overflow-x-auto leading-relaxed">
          {teacherNotes.whiteboard}
        </pre>
      </div>

      {/* Student Traps & Pitfalls */}
      <div className="bg-rose-950/20 border border-rose-500/30 rounded-xl p-5 sm:p-6 space-y-3">
        <span className="text-xs font-bold uppercase tracking-wider text-rose-400 block">
          ⚠️ Top Student Pitfalls & Misconceptions to Preempt
        </span>
        <ul className="space-y-2 text-xs sm:text-[13px] text-rose-200 leading-relaxed list-disc list-inside">
          {teacherNotes.traps.map((trap, idx) => (
            <li key={idx} className="pl-1">
              {trap}
            </li>
          ))}
        </ul>
      </div>

      {/* Top FAQs */}
      <div className="bg-zinc-900/70 border border-zinc-800 rounded-xl p-5 sm:p-6 space-y-4">
        <span className="text-xs font-bold uppercase tracking-wider text-indigo-400 block">
          ❓ Top Trainee Questions & Authoritative Teacher Responses
        </span>
        <div className="space-y-3">
          {teacherNotes.faqs.map((faq, idx) => (
            <div
              key={idx}
              className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg space-y-2"
            >
              <p className="text-xs sm:text-sm font-bold text-zinc-200">
                Q: "{faq.q}"
              </p>
              <p className="text-xs text-emerald-300 leading-relaxed">
                <strong>Teacher Response:</strong> {faq.a}
              </p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};
