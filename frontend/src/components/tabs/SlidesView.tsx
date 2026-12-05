import React from 'react';
import type { ModuleData } from '../../types/curriculum';
import { ChevronLeft, ChevronRight, Maximize2 } from 'lucide-react';

interface SlidesViewProps {
  module: ModuleData;
  currentSlideIdx: number;
  onNextSlide: () => void;
  onPrevSlide: () => void;
  onLaunchProjector: () => void;
}

export const SlidesView: React.FC<SlidesViewProps> = ({
  module,
  currentSlideIdx,
  onNextSlide,
  onPrevSlide,
  onLaunchProjector,
}) => {
  const currentSlide = module.slides[currentSlideIdx] || module.slides[0];

  return (
    <div className="space-y-6 max-w-5xl">
      <div className="flex items-center justify-between">
        <div>
          <h3 className="text-base font-bold text-white">Classroom Slide Deck</h3>
          <p className="text-xs text-zinc-400">
            Interactive presentation deck for instructing 25 trainees in real-time
          </p>
        </div>
        <button
          onClick={onLaunchProjector}
          className="px-3.5 py-2 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-xs font-semibold text-white flex items-center space-x-1.5 shadow-lg shadow-indigo-500/20 transition-all cursor-pointer"
        >
          <Maximize2 className="w-4 h-4" />
          <span>Launch Projector Mode</span>
        </button>
      </div>

      {/* Slide Card Container */}
      <div className="bg-zinc-900 border border-zinc-700 rounded-2xl p-6 sm:p-8 shadow-2xl space-y-6">
        <div className="flex justify-between items-center border-b border-zinc-800 pb-3">
          <span className="text-xs font-mono text-cyan-400 font-bold">
            SLIDE {currentSlideIdx + 1} OF {module.slides.length}
          </span>
          <span className="text-xs text-zinc-400 truncate max-w-md">
            {module.title}
          </span>
        </div>

        <h2 className="text-xl sm:text-2xl font-bold text-white">
          {currentSlide.title}
        </h2>

        <ul className="space-y-3 text-sm text-zinc-200 list-disc list-inside leading-relaxed">
          {currentSlide.bullets.map((b, idx) => (
            <li key={idx} className="pl-1">
              {b}
            </li>
          ))}
        </ul>

        {currentSlide.codeOrDiagram && (
          <pre className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed">
            {currentSlide.codeOrDiagram}
          </pre>
        )}

        {/* Speaker Notes */}
        <div className="p-4 bg-amber-950/20 border border-amber-500/30 rounded-xl text-xs space-y-1">
          <span className="font-bold text-amber-400 block uppercase tracking-wider font-mono">
            Teacher's Private Speaker Notes:
          </span>
          <p className="text-amber-200 leading-relaxed font-mono">
            {currentSlide.speakerNotes}
          </p>
        </div>

        {/* Navigation buttons */}
        <div className="flex items-center justify-between pt-3 border-t border-zinc-800">
          <button
            onClick={onPrevSlide}
            disabled={currentSlideIdx === 0}
            className="px-3.5 py-1.5 rounded-lg bg-zinc-800 hover:bg-zinc-700 disabled:opacity-30 disabled:pointer-events-none text-xs font-medium text-zinc-200 flex items-center gap-1 cursor-pointer"
          >
            <ChevronLeft className="w-4 h-4" />
            <span>Previous</span>
          </button>
          <span className="text-xs font-mono text-zinc-500">
            {currentSlideIdx + 1} / {module.slides.length}
          </span>
          <button
            onClick={onNextSlide}
            disabled={currentSlideIdx === module.slides.length - 1}
            className="px-3.5 py-1.5 rounded-lg bg-cyan-600 hover:bg-cyan-500 disabled:opacity-30 disabled:pointer-events-none text-xs font-medium text-white flex items-center gap-1 cursor-pointer"
          >
            <span>Next</span>
            <ChevronRight className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  );
};
