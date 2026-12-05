import React, { useState } from 'react';
import { Network, Cpu, Lock, Play, RefreshCw, BarChart2 } from 'lucide-react';

export const FedAvgAggregatorSim: React.FC = () => {
  const [rounds, setRounds] = useState<number>(5);
  const [currentRound, setCurrentRound] = useState<number>(1);
  const [loss, setLoss] = useState<string>("0.6842");
  const [accuracy, setAccuracy] = useState<string>("76.4%");

  const plants = [
    { name: "Berlin Plant", samples: "5,000", weight: "15.6%", status: "Local Epoch 2 Complete" },
    { name: "Austin Factory", samples: "12,000", weight: "37.5%", status: "Local Epoch 2 Complete" },
    { name: "Tokyo Fab", samples: "3,000", weight: "9.4%", status: "Local Epoch 2 Complete" },
    { name: "Munich Plant", samples: "8,000", weight: "25.0%", status: "Local Epoch 2 Complete" },
    { name: "London Site", samples: "4,000", weight: "12.5%", status: "Local Epoch 2 Complete" },
  ];

  const handleExecuteRound = () => {
    const nextRound = currentRound + 1;
    setCurrentRound(nextRound);
    const computedLoss = Math.max(0.12, 0.6842 * Math.exp(-0.25 * nextRound)).toFixed(4);
    const computedAcc = Math.min(97.2, 76.4 + (nextRound * 3.8)).toFixed(1);
    setLoss(computedLoss);
    setAccuracy(`${computedAcc}%`);
  };

  const handleReset = () => {
    setCurrentRound(1);
    setLoss("0.6842");
    setAccuracy("76.4%");
  };

  return (
    <div className="bg-zinc-900/80 border border-zinc-800 rounded-xl p-6 space-y-6">
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-2 border-b border-zinc-800/80 pb-4">
        <div>
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <Network className="w-5 h-5 text-cyan-400" />
            <span>Decentralized Federated Learning & FedAvg Aggregation Simulator</span>
            <span className="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 8 Sim</span>
          </h3>
          <p className="text-xs text-zinc-400 mt-1">
            Simulate 5 distributed industrial factories training models locally on private edge sensor data and uploading encrypted weight deltas to a central FedAvg coordinator.
          </p>
        </div>
        <button
          onClick={handleReset}
          className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-zinc-800 hover:bg-zinc-700 text-zinc-200 border border-zinc-700 transition"
        >
          <RefreshCw className="w-3.5 h-3.5" />
          <span>Reset Rounds</span>
        </button>
      </div>

      {/* Control Panel */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
        <div>
          <div className="flex justify-between text-xs mb-1">
            <span className="text-zinc-400 font-semibold">Planned Communication Rounds:</span>
            <span className="text-cyan-400 font-mono font-bold">{rounds} Rounds</span>
          </div>
          <input
            type="range"
            min="1"
            max="10"
            step="1"
            value={rounds}
            onChange={(e) => setRounds(parseInt(e.target.value))}
            className="w-full accent-cyan-500 cursor-pointer"
          />
          <div className="flex justify-between text-[10px] text-zinc-500 mt-1">
            <span>1 Round</span>
            <span>Current: Round {currentRound}</span>
            <span>10 Rounds</span>
          </div>
        </div>

        <div className="flex items-end">
          <button
            onClick={handleExecuteRound}
            className="w-full py-2.5 px-4 rounded-lg bg-cyan-600 hover:bg-cyan-500 text-white font-bold text-xs shadow-lg transition flex items-center justify-center gap-2 cursor-pointer"
          >
            <Play className="w-4 h-4 fill-current" />
            <span>Execute FedAvg Aggregation Round ({currentRound} → {currentRound + 1})</span>
          </button>
        </div>
      </div>

      {/* Metric Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div className="flex items-center justify-between mb-1">
            <span className="text-[11px] text-zinc-400 uppercase font-semibold">Global Model Loss</span>
            <BarChart2 className="w-4 h-4 text-zinc-400" />
          </div>
          <div className="text-2xl font-bold font-mono text-white">{loss}</div>
          <span className="text-[10px] text-zinc-500 block mt-1">Categorical Cross-Entropy</span>
        </div>

        <div className="p-4 bg-zinc-950 border border-emerald-500/20 rounded-lg">
          <div className="flex items-center justify-between mb-1">
            <span className="text-[11px] text-emerald-400 uppercase font-semibold">Global Classification Accuracy</span>
            <Cpu className="w-4 h-4 text-emerald-400" />
          </div>
          <div className="text-2xl font-bold font-mono text-emerald-400">{accuracy}</div>
          <span className="text-[10px] text-zinc-500 block mt-1">Weighted Test Across All 5 Plants</span>
        </div>

        <div className="p-4 bg-zinc-950 border border-purple-500/20 rounded-lg">
          <div className="flex items-center justify-between mb-1">
            <span className="text-[11px] text-purple-400 uppercase font-semibold">Edge Data Privacy</span>
            <Lock className="w-4 h-4 text-purple-400" />
          </div>
          <div className="text-2xl font-bold font-mono text-purple-300">100% Secure</div>
          <span className="text-[10px] text-zinc-500 block mt-1">0 bytes raw vibration data uploaded</span>
        </div>
      </div>

      {/* 5 Edge Plants Table */}
      <div className="border border-zinc-800 rounded-lg overflow-hidden">
        <div className="bg-zinc-950 px-4 py-2 border-b border-zinc-800 flex justify-between text-xs text-zinc-400 font-semibold uppercase tracking-wider">
          <span>Participating Edge Factory Nodes</span>
          <span>Federated Weight Share (Total: 32,000 samples)</span>
        </div>
        <div className="divide-y divide-zinc-800/60 bg-zinc-950/50">
          {plants.map((p, idx) => (
            <div key={idx} className="px-4 py-2.5 flex items-center justify-between text-xs font-mono">
              <div className="flex items-center gap-2">
                <span className="w-2 h-2 rounded-full bg-emerald-400"></span>
                <span className="text-zinc-200 font-bold">{p.name}</span>
                <span className="text-zinc-500">({p.samples} samples)</span>
              </div>
              <div className="flex items-center gap-4">
                <span className="text-zinc-400">{p.status}</span>
                <span className="text-cyan-400 font-bold px-2 py-0.5 bg-cyan-950/60 rounded border border-cyan-800/40">
                  {p.weight}
                </span>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Pedagogical Narrative */}
      <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300 space-y-2">
        <div className="text-cyan-400 font-bold">
          [AGGREGATION SUMMARY: ROUND {currentRound}]
        </div>
        <ul className="list-disc pl-5 space-y-1 text-zinc-400">
          <li>
            All 5 distributed edge plants trained on their local proprietary datasets for 2 epochs.
          </li>
          <li>
            Weight deltas aggregated using the canonical FedAvg formula:
            <code className="text-cyan-300 block bg-zinc-900 p-1.5 rounded mt-1 mb-1 border border-zinc-800">
              θ_global = (5k/32k)·θ_berlin + (12k/32k)·θ_austin + (3k/32k)·θ_tokyo + (8k/32k)·θ_munich + (4k/32k)·θ_london
            </code>
          </li>
          <li>
            Global loss converged to <strong className="text-white">{loss}</strong> with accuracy at <strong className="text-emerald-400">{accuracy}</strong> while guaranteeing strict compliance with GDPR, HIPAA, and proprietary industrial IP.
          </li>
        </ul>
      </div>
    </div>
  );
};
