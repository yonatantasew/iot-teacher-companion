import React, { useState } from 'react';
import type { ModuleData } from '../../types/curriculum';
import { Copy, Check } from 'lucide-react';

interface MasterLectureViewProps {
  module: ModuleData;
}

export const MasterLectureView: React.FC<MasterLectureViewProps> = ({ module }) => {
  const [copiedIdx, setCopiedIdx] = useState<number | null>(null);

  const copyCode = (code: string, idx: number) => {
    navigator.clipboard.writeText(code);
    setCopiedIdx(idx);
    setTimeout(() => setCopiedIdx(null), 2000);
  };

  return (
    <div className="space-y-6 max-w-5xl">
      <div className="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 sm:p-8">
        <span className="text-xs uppercase font-bold text-cyan-400 block mb-1">
          Study Guide & Technical Grounding
        </span>
        <h2 className="text-xl sm:text-2xl font-bold text-white mb-1">
          {module.lecture.title}
        </h2>
        {module.lecture.subtitle && (
          <p className="text-xs text-zinc-400 mb-6 italic">
            {module.lecture.subtitle}
          </p>
        )}

        <div className="space-y-8 mt-6">
          {module.lecture.sections.map((sec, idx) => (
            <div key={idx} className="border-t border-zinc-800/80 pt-6 space-y-3">
              <h3 className="text-sm sm:text-base font-bold text-zinc-100 flex items-center gap-2">
                <span className="text-cyan-400 font-mono text-xs font-semibold">
                  Section {idx + 1}:
                </span>
                <span>{sec.heading}</span>
              </h3>

              <div className="text-xs sm:text-[13px] text-zinc-300 leading-relaxed whitespace-pre-line">
                {sec.content}
              </div>

              {sec.formula && (
                <div className="p-3.5 bg-indigo-950/30 border border-indigo-500/30 rounded-lg text-xs font-mono text-indigo-300 flex items-start gap-2.5">
                  <span className="text-indigo-400 font-bold flex-shrink-0">📐 Formula:</span>
                  <span className="leading-relaxed">{sec.formula}</span>
                </div>
              )}

              {sec.code && (
                <div className="relative group">
                  <button
                    onClick={() => copyCode(sec.code!, idx)}
                    className="absolute right-2.5 top-2.5 p-1.5 rounded bg-zinc-800/80 hover:bg-zinc-700 text-zinc-300 text-xs flex items-center gap-1 transition-all opacity-80 group-hover:opacity-100 cursor-pointer"
                  >
                    {copiedIdx === idx ? (
                      <>
                        <Check className="w-3.5 h-3.5 text-emerald-400" />
                        <span className="text-[10px] text-emerald-400">Copied</span>
                      </>
                    ) : (
                      <>
                        <Copy className="w-3.5 h-3.5" />
                        <span className="text-[10px]">Copy</span>
                      </>
                    )}
                  </button>
                  <pre className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed">
                    {sec.code}
                  </pre>
                </div>
              )}
            </div>
          ))}
        </div>

        {/* Enterprise Case Study */}
        {module.lecture.caseStudy && (
          <div className="bg-gradient-to-br from-zinc-900 to-zinc-950 border border-cyan-500/30 rounded-xl p-6 space-y-3 mt-10">
            <span className="text-xs font-bold uppercase tracking-wider text-cyan-400 flex items-center gap-1.5">
              <span>🏭 Enterprise Case Study: {module.lecture.caseStudy.title}</span>
            </span>

            <div className="space-y-3 text-xs leading-relaxed">
              <p className="text-zinc-300">
                <strong className="text-white">Deployment Scenario:</strong>{' '}
                {module.lecture.caseStudy.scenario}
              </p>
              <p className="text-rose-300">
                <strong className="text-rose-400">Engineering Problem:</strong>{' '}
                {module.lecture.caseStudy.problem}
              </p>
              <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-zinc-300 font-mono whitespace-pre-line leading-relaxed">
                <strong className="text-cyan-300">Solution Architecture:</strong>
                <br />
                {module.lecture.caseStudy.architecture}
              </div>
              <p className="text-emerald-300">
                <strong className="text-emerald-400">Business & Technical Outcome:</strong>{' '}
                {module.lecture.caseStudy.outcome}
              </p>
            </div>
          </div>
        )}

        {/* Worked Numerical Example */}
        {module.lecture.workedExample && (
          <div className="bg-gradient-to-br from-zinc-900 to-zinc-950 border border-emerald-500/30 rounded-xl p-6 space-y-3 mt-6">
            <span className="text-xs font-bold uppercase tracking-wider text-emerald-400 flex items-center gap-1.5">
              <span>🧮 Worked Numerical Calculation: {module.lecture.workedExample.title}</span>
            </span>

            <div className="space-y-3 text-xs leading-relaxed">
              <p className="text-zinc-300">
                <strong className="text-white">Problem Statement:</strong>{' '}
                {module.lecture.workedExample.problem}
              </p>
              <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-emerald-300 font-mono whitespace-pre-line leading-relaxed">
                {module.lecture.workedExample.stepByStepSolution}
              </div>
              <p className="text-zinc-300">
                <strong className="text-cyan-400">Pedagogical Conclusion:</strong>{' '}
                {module.lecture.workedExample.conclusion}
              </p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
