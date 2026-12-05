import React, { useState } from 'react';
import { GitPullRequest, ShieldAlert, CheckCircle2, Play, RefreshCw, Layers } from 'lucide-react';

interface WaveState {
  name: string;
  share: string;
  devices: string;
  status: 'Pending' | 'Deploying...' | 'Passed (100% OK)' | 'Tripped (Circuit Breaker)' | 'Aborted (Halted)';
  statusClass: string;
}

export const CanaryRolloutSim: React.FC = () => {
  const [failRate, setFailRate] = useState<number>(0.08);
  const [isRunning, setIsRunning] = useState<boolean>(false);
  const [waves, setWaves] = useState<WaveState[]>([
    { name: "Wave 1: Canaries", share: "1%", devices: "100 Devices", status: "Pending", statusClass: "text-zinc-500" },
    { name: "Wave 2: Pioneers", share: "5%", devices: "500 Devices", status: "Pending", statusClass: "text-zinc-500" },
    { name: "Wave 3: Cohort", share: "25%", devices: "2,500 Devices", status: "Pending", statusClass: "text-zinc-500" },
    { name: "Wave 4: Global Fleet", share: "69%", devices: "6,900 Devices", status: "Pending", statusClass: "text-zinc-500" },
  ]);
  const [narrative, setNarrative] = useState<React.ReactNode>(
    <span className="text-zinc-400">
      Click <strong>'Launch Automated Canary Rollout'</strong> to observe how progressive delivery and Prometheus circuit breakers protect a 10,000-device edge fleet.
    </span>
  );

  const handleLaunch = () => {
    setIsRunning(true);
    setWaves([
      { name: "Wave 1: Canaries", share: "1%", devices: "100 Devices", status: "Deploying...", statusClass: "text-cyan-400 animate-pulse font-bold" },
      { name: "Wave 2: Pioneers", share: "5%", devices: "500 Devices", status: "Pending", statusClass: "text-zinc-500" },
      { name: "Wave 3: Cohort", share: "25%", devices: "2,500 Devices", status: "Pending", statusClass: "text-zinc-500" },
      { name: "Wave 4: Global Fleet", share: "69%", devices: "6,900 Devices", status: "Pending", statusClass: "text-zinc-500" },
    ]);
    setNarrative(<span className="text-cyan-400 font-mono">Deploying container image v2.2.0 to 100 canary edge gateways... monitoring Prometheus error SLIs...</span>);

    setTimeout(() => {
      if (failRate > 0.01) {
        setWaves([
          { name: "Wave 1: Canaries", share: "1%", devices: "100 Devices", status: "Tripped (Circuit Breaker)", statusClass: "text-rose-400 font-bold" },
          { name: "Wave 2: Pioneers", share: "5%", devices: "500 Devices", status: "Aborted (Halted)", statusClass: "text-zinc-600 line-through" },
          { name: "Wave 3: Cohort", share: "25%", devices: "2,500 Devices", status: "Aborted (Halted)", statusClass: "text-zinc-600 line-through" },
          { name: "Wave 4: Global Fleet", share: "69%", devices: "6,900 Devices", status: "Aborted (Halted)", statusClass: "text-zinc-600 line-through" },
        ]);
        setNarrative(
          <div className="space-y-1">
            <div className="text-rose-400 font-bold flex items-center gap-2">
              <ShieldAlert className="w-4 h-4" />
              <span>AUTOMATED ARGO-ROLLOUTS CIRCUIT BREAKER TRIPPED IN WAVE 1!</span>
            </div>
            <p className="text-zinc-300">
              • Prometheus detected an error rate of <strong className="text-rose-400">{(failRate * 100).toFixed(1)}%</strong> on 100 canary devices (threshold: 0.5%).
            </p>
            <p className="text-zinc-300">
              • Pipeline immediately halted further promotion. Waves 2, 3, and 4 were <strong>NEVER DEPLOYED</strong>.
            </p>
            <p className="text-zinc-300">
              • Autonomous rollback triggered: All 100 canaries returned to stable v2.1 in 38 seconds.
            </p>
            <p className="text-emerald-400 font-semibold">
              • Result: <strong>9,900 devices protected from outage</strong> (99.0% blast radius reduction)!
            </p>
          </div>
        );
      } else {
        setWaves([
          { name: "Wave 1: Canaries", share: "1%", devices: "100 Devices", status: "Passed (100% OK)", statusClass: "text-emerald-400 font-bold" },
          { name: "Wave 2: Pioneers", share: "5%", devices: "500 Devices", status: "Passed (100% OK)", statusClass: "text-emerald-400 font-bold" },
          { name: "Wave 3: Cohort", share: "25%", devices: "2,500 Devices", status: "Passed (100% OK)", statusClass: "text-emerald-400 font-bold" },
          { name: "Wave 4: Global Fleet", share: "69%", devices: "6,900 Devices", status: "Passed (100% OK)", statusClass: "text-emerald-400 font-bold" },
        ]);
        setNarrative(
          <div className="space-y-1">
            <div className="text-emerald-400 font-bold flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4" />
              <span>SUCCESSFUL FLEET-WIDE CANARY PROMOTION!</span>
            </div>
            <p className="text-zinc-300">
              • Wave 1 (100 nodes), Wave 2 (500 nodes), Wave 3 (2,500 nodes), and Wave 4 (6,900 nodes) passed Prometheus SLI health checks cleanly.
            </p>
            <p className="text-zinc-300">
              • Total Fleet: <strong>10,000 edge devices</strong> successfully running container image v2.2.0 with zero downtime.
            </p>
          </div>
        );
      }
      setIsRunning(false);
    }, 700);
  };

  const handleReset = () => {
    setWaves([
      { name: "Wave 1: Canaries", share: "1%", devices: "100 Devices", status: "Pending", statusClass: "text-zinc-500" },
      { name: "Wave 2: Pioneers", share: "5%", devices: "500 Devices", status: "Pending", statusClass: "text-zinc-500" },
      { name: "Wave 3: Cohort", share: "25%", devices: "2,500 Devices", status: "Pending", statusClass: "text-zinc-500" },
      { name: "Wave 4: Global Fleet", share: "69%", devices: "6,900 Devices", status: "Pending", statusClass: "text-zinc-500" },
    ]);
    setNarrative(
      <span className="text-zinc-400">
        Click <strong>'Launch Automated Canary Rollout'</strong> to observe how progressive delivery protects your fleet.
      </span>
    );
  };

  return (
    <div className="bg-zinc-900/80 border border-zinc-800 rounded-xl p-6 space-y-6">
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-2 border-b border-zinc-800/80 pb-4">
        <div>
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <GitPullRequest className="w-5 h-5 text-cyan-400" />
            <span>Fleet DevSecOps & Progressive Canary Rollout Simulator</span>
            <span className="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 7 Sim</span>
          </h3>
          <p className="text-xs text-zinc-400 mt-1">
            Simulate deploying an edge container update to a 10,000-device distributed fleet across progressive canary waves with automated SLI rollback.
          </p>
        </div>
        <button
          onClick={handleReset}
          className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-zinc-800 hover:bg-zinc-700 text-zinc-200 border border-zinc-700 transition"
        >
          <RefreshCw className="w-3.5 h-3.5" />
          <span>Reset Pipeline</span>
        </button>
      </div>

      {/* Control Inputs */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
        <div>
          <label className="text-xs text-zinc-400 block mb-1 font-semibold">
            Injected Failure Rate in Candidate Container:
          </label>
          <select
            value={failRate}
            onChange={(e) => setFailRate(parseFloat(e.target.value))}
            className="w-full bg-zinc-900 border border-zinc-700 rounded-lg p-2.5 text-xs text-zinc-200 focus:outline-none focus:border-cyan-500"
          >
            <option value={0.0}>0.0% (Clean Release - 100% Stable)</option>
            <option value={0.003}>0.3% (Normal Transient Noise - Below 0.5% Breaker)</option>
            <option value={0.08}>8.0% (Critical Bug - Trips Circuit Breaker!)</option>
          </select>
          <span className="text-[10px] text-zinc-500 block mt-1">
            Simulates container crashloops, network timeouts, or memory leaks.
          </span>
        </div>

        <div className="flex items-end">
          <button
            onClick={handleLaunch}
            disabled={isRunning}
            className="w-full py-2.5 px-4 rounded-lg bg-gradient-to-r from-cyan-600 to-indigo-600 hover:from-cyan-500 hover:to-indigo-500 disabled:opacity-50 text-white font-bold text-xs shadow-lg transition flex items-center justify-center gap-2 cursor-pointer"
          >
            <Play className="w-4 h-4 fill-current" />
            <span>{isRunning ? "Rollout In Progress..." : "Launch Automated Canary Rollout"}</span>
          </button>
        </div>
      </div>

      {/* 4 Canary Waves */}
      <div className="grid grid-cols-1 sm:grid-cols-4 gap-3">
        {waves.map((wave, idx) => (
          <div key={idx} className="p-3 bg-zinc-950 border border-zinc-800 rounded-lg space-y-1">
            <div className="flex items-center justify-between">
              <span className="text-[10px] uppercase font-bold text-cyan-400 flex items-center gap-1">
                <Layers className="w-3 h-3" />
                <span>{wave.name}</span>
              </span>
              <span className="text-[10px] text-zinc-500 font-mono">{wave.share}</span>
            </div>
            <div className="text-base font-bold font-mono text-white">{wave.devices}</div>
            <div className={`text-[11px] font-mono ${wave.statusClass}`}>{wave.status}</div>
          </div>
        ))}
      </div>

      {/* Execution Narrative */}
      <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono">
        {narrative}
      </div>
    </div>
  );
};
