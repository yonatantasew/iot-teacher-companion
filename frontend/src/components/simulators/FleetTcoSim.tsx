import React, { useState } from 'react';

export const FleetTcoSim: React.FC = () => {
  const [devices, setDevices] = useState<number>(50000);
  const [interval, setIntervalVal] = useState<number>(60);
  const [bytes, setBytes] = useState<number>(250);

  const dailyMsgs = 86400 / interval;
  const monthlyMb = (devices * dailyMsgs * bytes * 30) / (1024 * 1024);
  const monthlyGb = monthlyMb / 1024;

  const cellularCost5Yr = devices * 0.85 * 60;
  const gatewaysNeeded = Math.ceil(devices / 2000);
  const loraCost5Yr = gatewaysNeeded * 1200 + gatewaysNeeded * 50 * 5;
  const savings = cellularCost5Yr - loraCost5Yr;

  return (
    <div className="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 sm:p-8 space-y-6 max-w-5xl">
      <div>
        <h3 className="text-base sm:text-lg font-bold text-white flex items-center gap-2">
          <span>Fleet TCO & Cellular Bill Shock Calculator</span>
          <span className="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">
            Module 1 Sim
          </span>
        </h3>
        <p className="text-xs text-zinc-400 mt-1">
          Adjust fleet size, reporting interval, and payload size. Watch the 5-year CapEx/OpEx breakeven curve between Cellular and Private LoRaWAN.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
        <div>
          <div className="flex justify-between text-xs mb-1.5">
            <span className="text-zinc-400">Fleet Size (Devices):</span>
            <span className="text-cyan-400 font-mono font-bold">{devices.toLocaleString()}</span>
          </div>
          <input
            type="range"
            min="1000"
            max="250000"
            step="5000"
            value={devices}
            onChange={(e) => setDevices(parseInt(e.target.value))}
            className="w-full cursor-pointer"
          />
        </div>

        <div>
          <div className="flex justify-between text-xs mb-1.5">
            <span className="text-zinc-400">Uplink Interval (sec):</span>
            <span className="text-cyan-400 font-mono font-bold">{interval}s</span>
          </div>
          <input
            type="range"
            min="5"
            max="300"
            step="5"
            value={interval}
            onChange={(e) => setIntervalVal(parseInt(e.target.value))}
            className="w-full cursor-pointer"
          />
        </div>

        <div>
          <div className="flex justify-between text-xs mb-1.5">
            <span className="text-zinc-400">Payload Size (Bytes):</span>
            <span className="text-cyan-400 font-mono font-bold">{bytes} B</span>
          </div>
          <input
            type="range"
            min="20"
            max="1000"
            step="10"
            value={bytes}
            onChange={(e) => setBytes(parseInt(e.target.value))}
            className="w-full cursor-pointer"
          />
        </div>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <span className="text-[11px] text-zinc-500 uppercase block mb-1 font-mono">
            Monthly Fleet Data Volume
          </span>
          <span className="text-xl font-bold font-mono text-white block">
            {Math.round(monthlyGb).toLocaleString()} GB
          </span>
        </div>

        <div className="p-4 bg-zinc-950 border border-rose-500/20 rounded-lg">
          <span className="text-[11px] text-rose-400 uppercase block mb-1 font-mono">
            5-Yr Cellular OpEx Bill
          </span>
          <span className="text-xl font-bold font-mono text-rose-400 block">
            ${Math.round(cellularCost5Yr).toLocaleString()}
          </span>
        </div>

        <div className="p-4 bg-zinc-950 border border-emerald-500/20 rounded-lg">
          <span className="text-[11px] text-emerald-400 uppercase block mb-1 font-mono">
            5-Yr Private LoRaWAN CapEx+OpEx
          </span>
          <span className="text-xl font-bold font-mono text-emerald-400 block">
            ${Math.round(loraCost5Yr).toLocaleString()}
          </span>
        </div>
      </div>

      <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs text-zinc-300 font-mono leading-relaxed">
        <strong className="text-cyan-400">Instructor Takeaway:</strong> For a fleet of{' '}
        <strong>{devices.toLocaleString()} devices</strong> reporting every {interval}s, deploying
        a private LoRaWAN network saves{' '}
        <strong className="text-emerald-400">${Math.round(savings).toLocaleString()}</strong> over
        5 years compared to public cellular SIM subscriptions!
      </div>
    </div>
  );
};
