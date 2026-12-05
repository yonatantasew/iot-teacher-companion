import React, { useEffect, useState } from 'react';
import type { Slide } from '../../types/curriculum';
import { X, ChevronLeft, ChevronRight, Eye, EyeOff } from 'lucide-react';

interface ProjectorModalProps {
  slides: Slide[];
  currentSlideIdx: number;
  moduleTitle: string;
  moduleId: number;
  isOpen: boolean;
  onClose: () => void;
  onNext: () => void;
  onPrev: () => void;
}

export const ProjectorModal: React.FC<ProjectorModalProps> = ({
  slides,
  currentSlideIdx,
  moduleTitle,
  moduleId,
  isOpen,
  onClose,
  onNext,
  onPrev,
}) => {
  const [showNotes, setShowNotes] = useState(false);

  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (!isOpen) return;

      if (e.key === 'ArrowRight' || e.key === ' ') {
        e.preventDefault();
        onNext();
      } else if (e.key === 'ArrowLeft') {
        e.preventDefault();
        onPrev();
      } else if (e.key === 'Escape') {
        onClose();
      } else if (e.key === 's' || e.key === 'S') {
        setShowNotes((prev) => !prev);
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [isOpen, onNext, onPrev, onClose]);

  if (!isOpen) return null;

  const slide = slides[currentSlideIdx] || slides[0];

  return (
    <div className="fixed inset-0 z-50 bg-black flex flex-col justify-between p-6 sm:p-12 animate-in fade-in duration-200">
      {/* Top Projector Toolbar */}
      <div className="flex items-center justify-between text-zinc-400 border-b border-zinc-800/80 pb-4">
        <div className="flex items-center space-x-3">
          <span className="px-2.5 py-0.5 rounded text-xs font-mono font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
            Module 0{moduleId}
          </span>
          <span className="text-sm font-medium text-zinc-300 truncate max-w-lg">
            {moduleTitle}
          </span>
        </div>

        <div className="flex items-center space-x-4">
          <span className="text-xs font-mono text-zinc-400">
            Slide {currentSlideIdx + 1} of {slides.length}
          </span>
          <button
            onClick={() => setShowNotes(!showNotes)}
            className={`px-3 py-1.5 rounded-lg text-xs font-semibold flex items-center gap-1.5 transition-all cursor-pointer ${
              showNotes
                ? 'bg-amber-500/20 text-amber-300 border border-amber-500/30'
                : 'bg-zinc-800 text-zinc-300 hover:bg-zinc-700'
            }`}
          >
            {showNotes ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
            <span>Speaker Notes (Key 'S')</span>
          </button>
          <button
            onClick={onClose}
            className="p-1.5 rounded-lg bg-zinc-800 hover:bg-zinc-700 text-zinc-300 transition-all cursor-pointer"
          >
            <X className="w-5 h-5" />
          </button>
        </div>
      </div>

      {/* Main Slide Stage */}
      <div className="my-auto max-w-5xl w-full mx-auto space-y-8">
        <h1 className="text-3xl sm:text-5xl font-extrabold text-white tracking-tight leading-tight">
          {slide.title}
        </h1>

        <ul className="space-y-4 text-lg sm:text-2xl text-zinc-200 list-disc list-inside leading-relaxed">
          {slide.bullets.map((b, idx) => (
            <li key={idx} className="pl-2">
              {b}
            </li>
          ))}
        </ul>

        {slide.codeOrDiagram && (
          <pre className="p-6 bg-zinc-950 border border-zinc-700 rounded-2xl text-sm sm:text-base font-mono text-cyan-300 overflow-x-auto leading-relaxed shadow-2xl">
            {slide.codeOrDiagram}
          </pre>
        )}

        {/* Hidden Speaker Notes Box */}
        {showNotes && (
          <div className="p-5 bg-amber-950/40 border border-amber-500/50 rounded-xl space-y-2 text-xs sm:text-sm animate-in slide-in-from-bottom-2">
            <span className="font-bold text-amber-400 block uppercase tracking-wider font-mono">
              Instructor's Private Stage Script:
            </span>
            <p className="text-amber-200 leading-relaxed font-mono">
              {slide.speakerNotes}
            </p>
          </div>
        )}
      </div>

      {/* Bottom Nav Bar */}
      <div className="flex items-center justify-between text-zinc-400 border-t border-zinc-800/80 pt-4">
        <span className="text-xs font-mono text-zinc-500">
          Navigation: [←] Previous | [→] / [Space] Next | [S] Notes | [Esc] Exit
        </span>

        <div className="flex items-center space-x-3">
          <button
            onClick={onPrev}
            disabled={currentSlideIdx === 0}
            className="px-4 py-2 rounded-lg bg-zinc-800 hover:bg-zinc-700 disabled:opacity-30 disabled:pointer-events-none text-xs font-medium text-zinc-200 flex items-center gap-1 cursor-pointer"
          >
            <ChevronLeft className="w-4 h-4" />
            <span>Previous</span>
          </button>
          <button
            onClick={onNext}
            disabled={currentSlideIdx === slides.length - 1}
            className="px-4 py-2 rounded-lg bg-cyan-600 hover:bg-cyan-500 disabled:opacity-30 disabled:pointer-events-none text-xs font-medium text-white flex items-center gap-1 cursor-pointer"
          >
            <span>Next</span>
            <ChevronRight className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  );
};
