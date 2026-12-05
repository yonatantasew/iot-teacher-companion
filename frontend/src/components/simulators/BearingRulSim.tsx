import React, { useState, useMemo } from 'react';
import { Activity, Gauge, Cpu, CheckCircle2, AlertTriangle, ShieldAlert } from 'lucide-react';

export const BearingRulSim: React.FC = () => {
  const [vib, setVib] = useState<number>(1.8);
  const [hours, setHours] = useState<number>(4200);

  const { isoClass, isoColor, rulHours, statusIcon, memorySaved } = useMemo(() => {
    let cls = "Class A: Good (Normal Operation)";
    let col = "text-emerald-400";
    let icon = <CheckCircle2 className="w-4 h-4 text-emerald-400" />;
    let rul = Math.max(0, Math.round(20000 - (hours * 0.8) - (vib * 1200)));

    if (vib > 7.1) {
      cls = "Class D: Unacceptable (Critical Trip Danger)";
      col = "text-rose-400";
      icon = <ShieldAlert className="w-4 h-4 text-rose-400" />;
      rul = Math.min(rul, 48);
    } else if (vib > 4.5) {
      cls = "Class C: Unsatisfactory (Maintenance Alert)";
      col = "text-amber-400";
      icon = <AlertTriangle className="w-4 h-4 text-amber-400" />;
      rul = Math.min(rul, 500);
    } else if (vib > 2.8) {
      cls = "Class B: Acceptable (Minor Bearing Wear)";
      col = "text-cyan-300";
      icon = <Activity className="w-4 h-4 text-cyan-300" />;
    }

    return {
      isoClass: cls,
      isoColor: col,
      rulHours: rul,
      statusIcon: icon,
      memorySaved: "75% (1.05 MB vs 4.2 MB FP32)"
    };
  }, [vib, hours]);

  return (
    <div className="bg-zinc-900/80 border border-zinc-800 rounded-xl p-6 space-y-6">
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-2 border-b border-zinc-800/80 pb-4">
        <div>
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <Activity className="w-5 h-5 text-cyan-400" />
            <span>Edge TinyML Industrial Bearing RUL & Anomaly Simulator</span>
            <span className="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 5 Sim</span>
          </h3>
          <p className="text-xs text-zinc-400 mt-1">
            Adjust industrial motor vibration RMS and accumulated running hours to observe real-time ISO 10816 classification and Remaining Useful Life (RUL) inference.
          </p>
        </div>
      </div>

      {/* Control Sliders */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 p-4 bg-zinc-950 border border-zinc-800/80 rounded-lg">
        <div>
          <div className="flex justify-between text-xs mb-1">
            <span className="text-zinc-400">Measured Vibration RMS:</span>
            <span className="text-cyan-400 font-mono font-bold">{vib.toFixed(1)} mm/s</span>
          </div>
          <input
            type="range"
            min="0.5"
            max="12.0"
            step="0.1"
            value={vib}
            onChange={(e) => setVib(parseFloat(e.target.value))}
            className="w-full accent-cyan-500 cursor-pointer"
          />
          <div className="flex justify-between text-[10px] text-zinc-500 mt-1">
            <span>0.5 mm/s (Brand New)</span>
            <span>4.5 mm/s (Alert)</span>
            <span>12.0 mm/s (Severe)</span>
          </div>
        </div>

        <div>
          <div className="flex justify-between text-xs mb-1">
            <span className="text-zinc-400">Accumulated Operating Hours:</span>
            <span className="text-cyan-400 font-mono font-bold">{hours.toLocaleString()} Hours</span>
          </div>
          <input
            type="range"
            min="100"
            max="25000"
            step="100"
            value={hours}
            onChange={(e) => setHours(parseInt(e.target.value))}
            className="w-full accent-cyan-500 cursor-pointer"
          />
          <div className="flex justify-between text-[10px] text-zinc-500 mt-1">
            <span>100 Hrs (Commissioning)</span>
            <span>12,500 Hrs</span>
            <span>25,000 Hrs (End of Life)</span>
          </div>
        </div>
      </div>

      {/* Metric Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div className="p-4 bg-zinc-950 border border-indigo-500/30 rounded-lg">
          <div className="flex items-center justify-between mb-1">
            <span className="text-[11px] text-indigo-400 uppercase font-semibold">TinyML Memory (INT8)</span>
            <Cpu className="w-4 h-4 text-indigo-400" />
          </div>
          <div className="text-lg font-bold font-mono text-indigo-300">1.05 MB</div>
          <span className="text-[10px] text-zinc-500 block mt-1">
            Quantized from 4.2 MB FP32 ({memorySaved})
          </span>
        </div>

        <div className="p-4 bg-zinc-950 border border-cyan-500/30 rounded-lg">
          <div className="flex items-center justify-between mb-1">
            <span className="text-[11px] text-cyan-400 uppercase font-semibold">ISO 10816 Severity Class</span>
            {statusIcon}
          </div>
          <div className={`text-base font-bold font-mono ${isoColor} truncate`}>
            {isoClass}
          </div>
          <span className="text-[10px] text-zinc-500 block mt-1">
            Vibration Standard ISO 10816-3 Group 1
          </span>
        </div>

        <div className="p-4 bg-zinc-950 border border-amber-500/30 rounded-lg">
          <div className="flex items-center justify-between mb-1">
            <span className="text-[11px] text-amber-400 uppercase font-semibold">Predicted Remaining Life</span>
            <Gauge className="w-4 h-4 text-amber-400" />
          </div>
          <div className={`text-xl font-bold font-mono ${isoColor}`}>
            {rulHours.toLocaleString()} Hours
          </div>
          <span className="text-[10px] text-zinc-500 block mt-1">
            Calculated via Edge Autoencoder + Weibul RUL
          </span>
        </div>
      </div>

      {/* Pedagogical Analysis */}
      <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300 space-y-2">
        <div className="flex items-center gap-2 text-cyan-400 font-bold">
          <span>[CLASSROOM INSIGHT: ISO 10816 Edge Diagnostics]</span>
        </div>
        <ul className="list-disc pl-5 space-y-1 text-zinc-400">
          <li>
            At <strong className="text-zinc-200">{vib.toFixed(1)} mm/s RMS</strong>, the industrial drive is classified as <strong className={isoColor}>{isoClass}</strong>.
          </li>
          <li>
            The TinyML model predicts <strong className="text-zinc-200">{rulHours.toLocaleString()} operating hours</strong> remaining before physical bearing race degradation.
          </li>
          <li>
            Performing inference locally on an ARM Cortex-M55 or NPU avoids streaming continuous 12.8 kHz raw accelerometer spectra to AWS, saving <strong className="text-emerald-400">~$4,800/month per motor</strong> in cellular and cloud ingestion costs!
          </li>
        </ul>
      </div>
    </div>
  );
};
