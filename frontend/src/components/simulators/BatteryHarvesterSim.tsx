import React, { useState, useMemo } from 'react';
import { BatteryCharging, Sun, Zap, Clock, ShieldCheck } from 'lucide-react';

export const BatteryHarvesterSim: React.FC = () => {
  const [txMs, setTxMs] = useState<number>(100);
  const [sleepSec, setSleepSec] = useState<number>(600);
  const [solarMw, setSolarMw] = useState<number>(0);

  const { iAvg, dutyPct, lifespanStr, isPerpetual, sleepMinutes } = useMemo(() => {
    const tActive = txMs / 1000.0;
    const tTotal = tActive + sleepSec;
    const duty = tActive / tTotal;

    const iActive = 80.0; // 80 mA active transmit
    const iSleep = 0.005; // 5 µA deep sleep
    let avg = (iActive * duty) + (iSleep * (1.0 - duty));

    // Solar harvesting calculation (3.3V, effective 6 hours solar/day = 0.25 duty)
    const solarCurrentMa = solarMw / 3.3;
    avg = Math.max(0.0001, avg - (solarCurrentMa * 0.25));

    const batteryCapMah = 2400 * 0.85; // 2,040 mAh usable capacity (15% derating)
    const hours = batteryCapMah / avg;
    const years = hours / 8760.0;

    const perpetual = solarMw >= 2.0 && years > 20;

    return {
      iAvg: avg,
      dutyPct: duty * 100,
      lifespanStr: perpetual ? "PERPETUAL (∞)" : `${years.toFixed(1)} Years`,
      isPerpetual: perpetual,
      sleepMinutes: Math.round(sleepSec / 60)
    };
  }, [txMs, sleepSec, solarMw]);

  return (
    <div className="bg-zinc-900/80 border border-zinc-800 rounded-xl p-6 space-y-6">
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-2 border-b border-zinc-800/80 pb-4">
        <div>
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <BatteryCharging className="w-5 h-5 text-cyan-400" />
            <span>Battery Duty-Cycling & Energy Harvesting Lifespan Calculator</span>
            <span className="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 9 Sim</span>
          </h3>
          <p className="text-xs text-zinc-400 mt-1">
            Adjust active radio transmission duration, deep sleep interval, and photovoltaic harvesting to model battery longevity and self-powered autonomous edge operation.
          </p>
        </div>
      </div>

      {/* Control Sliders */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
        <div>
          <div className="flex justify-between text-xs mb-1">
            <span className="text-zinc-400">Active Tx Duration:</span>
            <span className="text-cyan-400 font-mono font-bold">{txMs} ms</span>
          </div>
          <input
            type="range"
            min="20"
            max="2000"
            step="20"
            value={txMs}
            onChange={(e) => setTxMs(parseInt(e.target.value))}
            className="w-full accent-cyan-500 cursor-pointer"
          />
          <div className="flex justify-between text-[10px] text-zinc-500 mt-1">
            <span>20 ms (LoRa/BLE)</span>
            <span>2,000 ms (2G/GPS)</span>
          </div>
        </div>

        <div>
          <div className="flex justify-between text-xs mb-1">
            <span className="text-zinc-400">Deep Sleep Interval:</span>
            <span className="text-cyan-400 font-mono font-bold">
              {sleepSec}s ({sleepMinutes} min)
            </span>
          </div>
          <input
            type="range"
            min="10"
            max="3600"
            step="10"
            value={sleepSec}
            onChange={(e) => setSleepSec(parseInt(e.target.value))}
            className="w-full accent-cyan-500 cursor-pointer"
          />
          <div className="flex justify-between text-[10px] text-zinc-500 mt-1">
            <span>10s (High freq)</span>
            <span>3,600s (Hourly)</span>
          </div>
        </div>

        <div>
          <div className="flex justify-between text-xs mb-1">
            <span className="text-zinc-400">Solar Harvesting:</span>
            <span className="text-amber-400 font-mono font-bold">
              {solarMw.toFixed(1)} mW {solarMw === 0 ? '(None)' : ''}
            </span>
          </div>
          <input
            type="range"
            min="0"
            max="10"
            step="0.5"
            value={solarMw}
            onChange={(e) => setSolarMw(parseFloat(e.target.value))}
            className="w-full accent-amber-500 cursor-pointer"
          />
          <div className="flex justify-between text-[10px] text-zinc-500 mt-1">
            <span>0 mW (Dark Indoor)</span>
            <span>10 mW (Outdoor PV)</span>
          </div>
        </div>
      </div>

      {/* Output Metric Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div className="flex items-center justify-between mb-1">
            <span className="text-[11px] text-zinc-400 uppercase font-semibold">Average Current Draw (I_avg)</span>
            <Zap className="w-4 h-4 text-zinc-400" />
          </div>
          <div className="text-2xl font-bold font-mono text-white">
            {iAvg.toFixed(3)} mA
          </div>
          <span className="text-[10px] text-zinc-500 block mt-1">
            Net load taking sleep & harvesting into account
          </span>
        </div>

        <div className="p-4 bg-zinc-950 border border-cyan-500/20 rounded-lg">
          <div className="flex items-center justify-between mb-1">
            <span className="text-[11px] text-cyan-400 uppercase font-semibold">Duty Cycle (D)</span>
            <Clock className="w-4 h-4 text-cyan-400" />
          </div>
          <div className="text-2xl font-bold font-mono text-cyan-300">
            {dutyPct.toFixed(3)}%
          </div>
          <span className="text-[10px] text-zinc-500 block mt-1">
            Ratio of Active Tx to Total Interval
          </span>
        </div>

        <div className={`p-4 bg-zinc-950 rounded-lg border transition ${
          isPerpetual
            ? 'border-emerald-500/60 bg-emerald-950/10 shadow-lg shadow-emerald-500/10'
            : 'border-emerald-500/30'
        }`}>
          <div className="flex items-center justify-between mb-1">
            <span className="text-[11px] text-emerald-400 uppercase font-semibold">Projected Battery Lifespan</span>
            {isPerpetual ? <Sun className="w-4 h-4 text-amber-400" /> : <BatteryCharging className="w-4 h-4 text-emerald-400" />}
          </div>
          <div className="text-2xl font-bold font-mono text-emerald-400">
            {lifespanStr}
          </div>
          <span className="text-[10px] text-zinc-500 block mt-1">
            Based on standard LiSOCl2 2400 mAh Cell
          </span>
        </div>
      </div>

      {/* Pedagogical Takeaways */}
      <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300 space-y-2">
        <div className="flex items-center gap-2 text-cyan-400 font-bold">
          <ShieldCheck className="w-4 h-4" />
          <span>[CLASSROOM INSIGHT: Power Optimization Math]</span>
        </div>
        <ul className="list-disc pl-5 space-y-1 text-zinc-400">
          <li>
            With an active pulse of <strong className="text-zinc-200">{txMs} ms</strong> every <strong className="text-zinc-200">{sleepSec}s</strong>, the radio is in deep sleep <strong className="text-emerald-400">{(100 - dutyPct).toFixed(3)}% of the time</strong>.
          </li>
          <li>
            Even a tiny 50mm × 50mm solar cell producing <strong className="text-amber-400">{solarMw.toFixed(1)} mW</strong> eliminates battery degradation, achieving <strong className="text-emerald-400">{isPerpetual ? "true perpetual operation" : `${lifespanStr} field life`}</strong>.
          </li>
          <li>
            Instructor Tip: Emphasize to students why LiSOCl2 batteries require a parallel hybrid supercapacitor (HPC) to supply the 80 mA pulse without causing transient voltage collapse.
          </li>
        </ul>
      </div>
    </div>
  );
};
