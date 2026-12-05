import React, { useState } from 'react';

export const DeadbandFilterSim: React.FC = () => {
  const [thresh, setThresh] = useState<number>(1.0);
  const [noise, setNoise] = useState<number>(0.4);
  const [wanState, setWanState] = useState<'online' | 'offline'>('online');

  // Compute 100 samples with noise around steady state 65.0
  let published = 0;
  let lastVal = 65.0;
  for (let i = 0; i < 100; i++) {
    const rawVal = 65.0 + Math.sin(i * 0.2) * noise;
    if (Math.abs(rawVal - lastVal) >= thresh || i % 25 === 0) {
      published++;
      lastVal = rawVal;
    }
  }

  const savingsPct = ((100 - published) / 100) * 100;

  return (
    <div className="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 sm:p-8 space-y-6 max-w-5xl">
      <div>
        <h3 className="text-base sm:text-lg font-bold text-white flex items-center gap-2">
          <span>Sensor Deadband Filter & Spooling Buffer Simulator</span>
          <span className="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">
            Module 2 Sim
          </span>
        </h3>
        <p className="text-xs text-zinc-400 mt-1">
          Adjust deadband threshold and sensor noise. Watch how edge filtering suppresses redundant steady-state telemetry while logging significant anomalies.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
        <div>
          <div className="flex justify-between text-xs mb-1.5">
            <span className="text-zinc-400">Deadband Threshold (Epsilon):</span>
            <span className="text-cyan-400 font-mono font-bold">±{thresh.toFixed(1)} °C</span>
          </div>
          <input
            type="range"
            min="0.1"
            max="5.0"
            step="0.1"
            value={thresh}
            onChange={(e) => setThresh(parseFloat(e.target.value))}
            className="w-full cursor-pointer"
          />
        </div>

        <div>
          <div className="flex justify-between text-xs mb-1.5">
            <span className="text-zinc-400">Sensor Noise Amplitude:</span>
            <span className="text-cyan-400 font-mono font-bold">±{noise.toFixed(1)} °C</span>
          </div>
          <input
            type="range"
            min="0.0"
            max="2.0"
            step="0.1"
            value={noise}
            onChange={(e) => setNoise(parseFloat(e.target.value))}
            className="w-full cursor-pointer"
          />
        </div>

        <div>
          <label className="text-xs text-zinc-400 block mb-1.5 font-medium">
            Network WAN State:
          </label>
          <select
            value={wanState}
            onChange={(e) => setWanState(e.target.value as 'online' | 'offline')}
            className="w-full bg-zinc-900 border border-zinc-700 rounded p-2 text-xs text-zinc-200 cursor-pointer"
          >
            <option value="online">WAN Online (Live MQTT Ingress)</option>
            <option value="offline">WAN Offline (Spooling to SQLite Disk)</option>
          </select>
        </div>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <span className="text-[11px] text-zinc-500 uppercase block mb-1 font-mono">
            Raw Sensor Samples (10 Hz)
          </span>
          <span className="text-xl font-bold font-mono text-white block">100 Samples</span>
        </div>

        <div className="p-4 bg-zinc-950 border border-emerald-500/20 rounded-lg">
          <span className="text-[11px] text-emerald-400 uppercase block mb-1 font-mono">
            Published Packets
          </span>
          <span className="text-xl font-bold font-mono text-emerald-400 block">
            {published} Packets
          </span>
        </div>

        <div className="p-4 bg-zinc-950 border border-cyan-500/20 rounded-lg">
          <span className="text-[11px] text-cyan-400 uppercase block mb-1 font-mono">
            Bandwidth Savings
          </span>
          <span className="text-xl font-bold font-mono text-cyan-300 block">
            {savingsPct.toFixed(1)}%
          </span>
        </div>
      </div>

      <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300 leading-relaxed">
        {wanState === 'online' ? (
          <div>
            <strong className="text-emerald-400">Gateway Status: ONLINE</strong>
            <br />
            • Raw sampling at 10 Hz produced 100 readings.
            <br />
            • Deadband filter suppressed{' '}
            <strong>{100 - published} identical readings</strong>, cutting cellular traffic by{' '}
            <strong>{savingsPct.toFixed(1)}%</strong>.
            <br />
            • Heartbeat timer ensured sensor vitality every 25 samples.
          </div>
        ) : (
          <div>
            <strong className="text-amber-400">
              Gateway Status: OFFLINE (Store-and-Forward Active)
            </strong>
            <br />
            • Network drop detected. <strong>{published} filtered readings</strong> successfully spooled to local SQLite WAL disk buffer.
            <br />
            • Flash writes committed with zero locks. Zero data loss during network outage!
          </div>
        )}
      </div>
    </div>
  );
};
