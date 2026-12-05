import React, { useState } from 'react';

export const SerializationShootoutSim: React.FC = () => {
  const [devices, setDevices] = useState<number>(50000);
  const [rate, setRate] = useState<number>(60);

  const msgsPerYear = (86400 / rate) * 365 * devices;
  const costPerMb = 1.25 / (1024 * 1024); // $1.25 per MB cellular roaming tariff

  const costJson = Math.round(msgsPerYear * 280 * costPerMb);
  const costCbor = Math.round(msgsPerYear * 62 * costPerMb);
  const costProto = Math.round(msgsPerYear * 28 * costPerMb);

  return (
    <div className="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 sm:p-8 space-y-6 max-w-5xl">
      <div>
        <h3 className="text-base sm:text-lg font-bold text-white flex items-center gap-2">
          <span>Binary Serialization & Airtime Inspector</span>
          <span className="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">
            Module 3 Sim
          </span>
        </h3>
        <p className="text-xs text-zinc-400 mt-1">
          Compare on-the-wire payload sizes, radio Time-on-Air (ToA), and cellular fleet costs between JSON, CBOR, and Protocol Buffers.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
        <div>
          <div className="flex justify-between text-xs mb-1.5">
            <span className="text-zinc-400">Fleet Size:</span>
            <span className="text-cyan-400 font-mono font-bold">
              {devices.toLocaleString()} Nodes
            </span>
          </div>
          <input
            type="range"
            min="5000"
            max="100000"
            step="5000"
            value={devices}
            onChange={(e) => setDevices(parseInt(e.target.value))}
            className="w-full cursor-pointer"
          />
        </div>

        <div>
          <div className="flex justify-between text-xs mb-1.5">
            <span className="text-zinc-400">Reporting Frequency:</span>
            <span className="text-cyan-400 font-mono font-bold">Every {rate} Seconds</span>
          </div>
          <input
            type="range"
            min="10"
            max="300"
            step="10"
            value={rate}
            onChange={(e) => setRate(parseInt(e.target.value))}
            className="w-full cursor-pointer"
          />
        </div>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div className="p-5 bg-zinc-950 border border-rose-500/30 rounded-xl space-y-2">
          <span className="text-xs font-bold text-rose-400 uppercase block font-mono">
            1. JSON (Text ASCII)
          </span>
          <div className="text-2xl font-bold font-mono text-white">280 Bytes</div>
          <p className="text-[11px] text-zinc-400 font-mono">
            Repeats field names, brackets & quotes on every packet
          </p>
          <div className="text-base font-mono text-rose-400 font-bold pt-1">
            ${costJson.toLocaleString()} / yr
          </div>
        </div>

        <div className="p-5 bg-zinc-950 border border-amber-500/30 rounded-xl space-y-2">
          <span className="text-xs font-bold text-amber-400 uppercase block font-mono">
            2. CBOR (Binary JSON)
          </span>
          <div className="text-2xl font-bold font-mono text-amber-300">62 Bytes</div>
          <p className="text-[11px] text-zinc-400 font-mono">
            Binary type-tags without ASCII text encoding overhead
          </p>
          <div className="text-base font-mono text-amber-300 font-bold pt-1">
            ${costCbor.toLocaleString()} / yr
          </div>
        </div>

        <div className="p-5 bg-zinc-950 border border-emerald-500/30 rounded-xl space-y-2">
          <span className="text-xs font-bold text-emerald-400 uppercase block font-mono">
            3. Protobuf (Compiled Binary)
          </span>
          <div className="text-2xl font-bold font-mono text-emerald-300">28 Bytes</div>
          <p className="text-[11px] text-zinc-400 font-mono">
            1-byte field tags + ZigZag varints (90% compression)
          </p>
          <div className="text-base font-mono text-emerald-300 font-bold pt-1">
            ${costProto.toLocaleString()} / yr
          </div>
        </div>
      </div>

      <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300 leading-relaxed">
        <strong className="text-cyan-400">Pedagogical Analysis for Fleet Architects:</strong>
        <br />
        • Transmitting JSON strings over cellular costs an astounding{' '}
        <strong className="text-rose-400">${costJson.toLocaleString()}</strong> per year.
        <br />
        • Compiling into Protocol Buffers binary slashes the annual cellular data bill to{' '}
        <strong className="text-emerald-400">${costProto.toLocaleString()}</strong> per year.
        <br />• Net corporate savings:{' '}
        <strong className="text-cyan-300">
          ${(costJson - costProto).toLocaleString()} annually
        </strong>
        —paying for the entire engineering department!
      </div>
    </div>
  );
};
