import React, { useState } from 'react';
import type { ModuleData } from '../../types/curriculum';
import { Copy, Check, AlertTriangle } from 'lucide-react';

interface LabBlueprintViewProps {
  module: ModuleData;
}

export const LabBlueprintView: React.FC<LabBlueprintViewProps> = ({ module }) => {
  const [labMode, setLabMode] = useState<'virtual' | 'physical'>('virtual');
  const [copiedCmd, setCopiedCmd] = useState(false);

  const copyVerifyCmd = () => {
    navigator.clipboard.writeText(module.lab.verifyCommand);
    setCopiedCmd(true);
    setTimeout(() => setCopiedCmd(false), 2000);
  };

  const copyTroubleshooter = () => {
    navigator.clipboard.writeText('python3 labs/emergency_troubleshooter.py');
    setCopiedCmd(true);
    setTimeout(() => setCopiedCmd(false), 2000);
  };

  return (
    <div className="space-y-6 max-w-5xl">
      <div className="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 sm:p-8 space-y-6">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between border-b border-zinc-800 pb-4 gap-3">
          <div>
            <h3 className="text-base sm:text-lg font-bold text-white">
              {module.lab.title}
            </h3>
            <p className="text-xs text-zinc-400 mt-1">{module.lab.overview}</p>
          </div>

          <div className="flex items-center gap-1.5 bg-zinc-950 p-1 rounded-lg border border-zinc-800 text-xs self-start sm:self-auto">
            <button
              onClick={() => setLabMode('virtual')}
              className={`px-3 py-1.5 rounded font-medium transition-all cursor-pointer ${
                labMode === 'virtual'
                  ? 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/30'
                  : 'text-zinc-400 hover:text-zinc-200'
              }`}
            >
              Option A: Virtual Docker
            </button>
            <button
              onClick={() => setLabMode('physical')}
              className={`px-3 py-1.5 rounded font-medium transition-all cursor-pointer ${
                labMode === 'physical'
                  ? 'bg-amber-500/20 text-amber-300 border border-amber-500/30'
                  : 'text-zinc-400 hover:text-zinc-200'
              }`}
            >
              Option B: Physical Bench
            </button>
          </div>
        </div>

        {/* Topology Diagram */}
        <div className="space-y-2">
          <span className="text-xs font-semibold uppercase text-zinc-400">
            Architectural Topology:
          </span>
          <pre className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed">
            {module.lab.topology}
          </pre>
        </div>

        {/* Step-by-Step Instructions */}
        <div className="space-y-3">
          <span className="text-xs font-semibold uppercase text-zinc-400">
            Step-by-Step {labMode === 'virtual' ? 'Docker Virtualization' : 'Physical Hardware'} Steps:
          </span>
          <ol className="space-y-2 text-xs text-zinc-300 list-decimal list-inside leading-relaxed bg-zinc-950/60 p-4 rounded-lg border border-zinc-800">
            {(labMode === 'virtual' ? module.lab.virtualSteps : module.lab.physicalSteps).map(
              (step, idx) => (
                <li key={idx} className="pl-1">
                  {step}
                </li>
              )
            )}
          </ol>
        </div>

        {/* Terminal Command */}
        <div className="space-y-2">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold uppercase text-zinc-400">
              Terminal Verification Command:
            </span>
            <button
              onClick={copyVerifyCmd}
              className="text-xs text-cyan-400 hover:text-cyan-300 font-mono flex items-center gap-1 cursor-pointer"
            >
              {copiedCmd ? <Check className="w-3.5 h-3.5 text-emerald-400" /> : <Copy className="w-3.5 h-3.5" />}
              <span>{copiedCmd ? 'Copied to Clipboard' : 'Copy Command'}</span>
            </button>
          </div>
          <pre className="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-emerald-400 overflow-x-auto">
            $ {module.lab.verifyCommand}
          </pre>
        </div>

        {/* Emergency Classroom Troubleshooting Matrix */}
        <div className="space-y-3 pt-3 border-t border-zinc-800/80">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <span className="text-xs font-bold uppercase tracking-wider text-rose-400 flex items-center gap-1.5">
              <AlertTriangle className="w-4 h-4" />
              <span>Emergency Troubleshooting Matrix ("Teacher, It's Not Working!")</span>
            </span>
            <button
              onClick={copyTroubleshooter}
              className="text-xs text-cyan-400 hover:text-cyan-300 font-mono cursor-pointer"
            >
              Copy Auto-Troubleshooter Script Command
            </button>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs border border-zinc-800 rounded-lg overflow-hidden">
              <thead className="bg-zinc-950 text-zinc-400 uppercase font-mono text-[10px]">
                <tr>
                  <th className="p-3 border-b border-zinc-800">Symptom</th>
                  <th className="p-3 border-b border-zinc-800">Root Cause</th>
                  <th className="p-3 border-b border-zinc-800">Diagnostic Test</th>
                  <th className="p-3 border-b border-zinc-800">1-Line Instructor Fix Command</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-zinc-800 bg-zinc-900/60 font-mono">
                {module.lab.emergencyTable.map((t, idx) => (
                  <tr key={idx} className="hover:bg-zinc-900/90 transition-colors">
                    <td className="p-3 text-rose-300 font-medium">{t.symptom}</td>
                    <td className="p-3 text-zinc-400">{t.cause}</td>
                    <td className="p-3 text-indigo-300">{t.diagnosis || 'Inspect logs'}</td>
                    <td className="p-3 text-emerald-400 bg-zinc-950/80 font-bold select-all">
                      {t.quickFixCmd}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
};
