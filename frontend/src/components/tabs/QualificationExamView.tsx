import React, { useState } from 'react';
import type { ModuleData } from '../../types/curriculum';
import { Award, AlertCircle } from 'lucide-react';

interface QualificationExamViewProps {
  module: ModuleData;
  isCertified: boolean;
  onPassExam: (moduleId: number) => void;
}

export const QualificationExamView: React.FC<QualificationExamViewProps> = ({
  module,
  isCertified,
  onPassExam,
}) => {
  const [selectedAnswers, setSelectedAnswers] = useState<Record<number, number>>({});
  const [submitted, setSubmitted] = useState(false);
  const [score, setScore] = useState<number | null>(null);

  const handleSelect = (qIdx: number, optIdx: number) => {
    if (submitted) return;
    setSelectedAnswers((prev) => ({ ...prev, [qIdx]: optIdx }));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    let correct = 0;
    module.exam.forEach((q, idx) => {
      if (selectedAnswers[idx] === q.correctIndex) {
        correct++;
      }
    });

    const pct = Math.round((correct / module.exam.length) * 100);
    setScore(pct);
    setSubmitted(true);

    if (pct >= 80) {
      onPassExam(module.id);
    }
  };

  const handleRetake = () => {
    setSelectedAnswers({});
    setSubmitted(false);
    setScore(null);
  };

  return (
    <div className="space-y-6 max-w-5xl">
      <div className="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 sm:p-8 space-y-6">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between border-b border-zinc-800 pb-4 gap-3">
          <div>
            <h3 className="text-base sm:text-lg font-bold text-white flex items-center gap-2">
              <span>Teacher Certification Exam: Module 0{module.id}</span>
              {isCertified && (
                <span className="text-xs px-2.5 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 flex items-center gap-1">
                  <Award className="w-3.5 h-3.5" />
                  <span>CERTIFIED MASTER INSTRUCTOR</span>
                </span>
              )}
            </h3>
            <p className="text-xs text-zinc-400 mt-1">
              Score &ge; 80% on scenario-based questions to validate pedagogical mastery before teaching this module.
            </p>
          </div>
        </div>

        <form onSubmit={handleSubmit} className="space-y-6">
          {module.exam.map((q, qIdx) => {
            const chosen = selectedAnswers[qIdx];
            const isCorrect = chosen === q.correctIndex;

            let cardBorder = 'border-zinc-800';
            if (submitted) {
              cardBorder = isCorrect ? 'border-emerald-500/50' : 'border-rose-500/50';
            }

            return (
              <div
                key={qIdx}
                className={`bg-zinc-950 border ${cardBorder} rounded-xl p-5 space-y-3 transition-colors`}
              >
                <div className="flex items-center justify-between">
                  <span className="text-xs font-bold text-cyan-400 font-mono">
                    Question {qIdx + 1} of {module.exam.length}:
                  </span>
                  {submitted && (
                    <span
                      className={`text-xs font-bold font-mono ${
                        isCorrect ? 'text-emerald-400' : 'text-rose-400'
                      }`}
                    >
                      {isCorrect ? '✓ CORRECT' : '✗ INCORRECT'}
                    </span>
                  )}
                </div>

                <p className="text-sm font-medium text-zinc-200 leading-relaxed">
                  {q.q}
                </p>

                <div className="space-y-2 pt-1">
                  {q.options.map((opt, optIdx) => {
                    const isOptionChosen = chosen === optIdx;
                    return (
                      <label
                        key={optIdx}
                        className={`flex items-start space-x-3 p-3 rounded-lg border cursor-pointer transition-all text-xs ${
                          isOptionChosen
                            ? 'bg-zinc-900 border-cyan-500/50 text-white font-medium'
                            : 'border-zinc-800/80 hover:bg-zinc-900 text-zinc-300'
                        }`}
                      >
                        <input
                          type="radio"
                          name={`q_${qIdx}`}
                          value={optIdx}
                          checked={isOptionChosen}
                          onChange={() => handleSelect(qIdx, optIdx)}
                          disabled={submitted}
                          className="mt-0.5 text-cyan-500 bg-zinc-900 border-zinc-700"
                          required
                        />
                        <span className="leading-relaxed">{opt}</span>
                      </label>
                    );
                  })}
                </div>

                {/* Graded Explanation Box */}
                {submitted && (
                  <div
                    className={`p-3.5 rounded-lg text-xs leading-relaxed mt-2 ${
                      isCorrect
                        ? 'bg-emerald-950/30 border border-emerald-500/30 text-emerald-200'
                        : 'bg-rose-950/30 border border-rose-500/30 text-rose-200'
                    }`}
                  >
                    <strong>
                      {isCorrect ? '✓ Correct! Instructor Rationale:' : '✗ Instructor Rationale:'}
                    </strong>{' '}
                    {q.explanation}
                  </div>
                )}
              </div>
            );
          })}

          <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between pt-4 border-t border-zinc-800 gap-4">
            {submitted && score !== null ? (
              <div className="flex items-center gap-3">
                <span
                  className={`text-base font-mono font-bold ${
                    score >= 80 ? 'text-emerald-400' : 'text-rose-400'
                  }`}
                >
                  {score >= 80 ? (
                    <>🎉 PASSED: {score}% — Certification Badge Granted!</>
                  ) : (
                    <>⚠️ SCORE: {score}% — Review Master Lecture and Retake.</>
                  )}
                </span>
                <button
                  type="button"
                  onClick={handleRetake}
                  className="px-3.5 py-1.5 rounded-lg bg-zinc-800 hover:bg-zinc-700 text-xs font-semibold text-zinc-300 transition-all cursor-pointer"
                >
                  Retake Exam
                </button>
              </div>
            ) : (
              <span className="text-xs text-zinc-500 font-mono flex items-center gap-1.5">
                <AlertCircle className="w-3.5 h-3.5" />
                <span>All questions required before submission</span>
              </span>
            )}

            {!submitted && (
              <button
                type="submit"
                className="w-full sm:w-auto px-6 py-2.5 rounded-lg bg-gradient-to-r from-amber-500 to-cyan-500 hover:from-amber-400 hover:to-cyan-400 text-zinc-950 font-bold text-xs shadow-lg transition-all cursor-pointer"
              >
                Submit Exam & Grade Answers
              </button>
            )}
          </div>
        </form>
      </div>
    </div>
  );
};
