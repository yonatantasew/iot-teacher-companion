import React, { useState } from 'react';

export const KafkaPartitionSim: React.FC = () => {
  const [ingress, setIngress] = useState<number>(20000);
  const [parts, setParts] = useState<number>(8);
  const [pods, setPods] = useState<number>(8);

  const workerCapacity = 2500; // 2,500 msgs/sec per worker pod
  const effectiveWorkers = Math.min(parts, pods);
  const idlePods = Math.max(0, pods - parts);
  const totalCapacity = effectiveWorkers * workerCapacity;
  const isHealthy = totalCapacity >= ingress;
  const lagRate = Math.max(0, ingress - totalCapacity);
  const headroom = isHealthy ? Math.round(((totalCapacity - ingress) / totalCapacity) * 100) : 0;

  return (
    <div className="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 sm:p-8 space-y-6 max-w-5xl">
      <div>
        <h3 className="text-base sm:text-lg font-bold text-white flex items-center gap-2">
          <span>Kafka Partition & Consumer Group Rebalancing Simulator</span>
          <span className="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">
            Module 4 Sim
          </span>
        </h3>
        <p className="text-xs text-zinc-400 mt-1">
          Adjust message ingress rate, number of Kafka partitions, and active consumer worker pods. Observe consumer lag and system throughput headroom.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
        <div>
          <div className="flex justify-between text-xs mb-1.5">
            <span className="text-zinc-400">Ingress Rate (msgs/sec):</span>
            <span className="text-cyan-400 font-mono font-bold">
              {ingress.toLocaleString()} msgs/s
            </span>
          </div>
          <input
            type="range"
            min="5000"
            max="100000"
            step="5000"
            value={ingress}
            onChange={(e) => setIngress(parseInt(e.target.value))}
            className="w-full cursor-pointer"
          />
        </div>

        <div>
          <div className="flex justify-between text-xs mb-1.5">
            <span className="text-zinc-400">Topic Partitions:</span>
            <span className="text-cyan-400 font-mono font-bold">{parts} Partitions</span>
          </div>
          <input
            type="range"
            min="2"
            max="32"
            step="2"
            value={parts}
            onChange={(e) => setParts(parseInt(e.target.value))}
            className="w-full cursor-pointer"
          />
        </div>

        <div>
          <div className="flex justify-between text-xs mb-1.5">
            <span className="text-zinc-400">Active Consumer Pods:</span>
            <span className="text-cyan-400 font-mono font-bold">{pods} Pods</span>
          </div>
          <input
            type="range"
            min="1"
            max="32"
            step="1"
            value={pods}
            onChange={(e) => setPods(parseInt(e.target.value))}
            className="w-full cursor-pointer"
          />
        </div>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <span className="text-[11px] text-zinc-500 uppercase block mb-1 font-mono">
            Total Processing Capacity
          </span>
          <span className="text-xl font-bold font-mono text-white block">
            {totalCapacity.toLocaleString()} msgs/s
          </span>
        </div>

        <div className="p-4 bg-zinc-950 border border-cyan-500/20 rounded-lg">
          <span className="text-[11px] text-cyan-400 uppercase block mb-1 font-mono">
            Effective Parallel Workers
          </span>
          <span className="text-xl font-bold font-mono text-cyan-300 block">
            {effectiveWorkers} Active ({idlePods} Idle)
          </span>
        </div>

        <div
          className={`p-4 bg-zinc-950 border rounded-lg ${
            isHealthy ? 'border-emerald-500/30' : 'border-rose-500/40'
          }`}
        >
          <span className="text-[11px] uppercase block mb-1 text-zinc-400 font-mono">
            Consumer Lag Status
          </span>
          <span
            className={`text-xl font-bold font-mono block ${
              isHealthy ? 'text-emerald-400' : 'text-rose-400'
            }`}
          >
            {isHealthy ? `STABLE (${headroom}% Headroom)` : `FALLING BEHIND (+${lagRate.toLocaleString()}/s)`}
          </span>
        </div>
      </div>

      <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300 leading-relaxed">
        {isHealthy ? (
          <div>
            <strong className="text-emerald-400">Cluster Health: OPTIMAL</strong>
            <br />
            • Ingress of {ingress.toLocaleString()} msgs/sec is fully handled by {effectiveWorkers} active consumer workers.
            <br />
            {idlePods > 0 ? (
              <span className="text-amber-400">
                • Warning: You deployed {pods} pods for {parts} partitions. {idlePods} pod(s) sit idle because a Kafka partition cannot be split across consumers in the same group.
              </span>
            ) : (
              '• All consumer pods are assigned exactly 1 partition with zero idle waste.'
            )}
          </div>
        ) : (
          <div>
            <strong className="text-rose-400">Cluster Alert: CRITICAL CONSUMER LAG DETECTED</strong>
            <br />
            • Workers can only process {totalCapacity.toLocaleString()} msgs/sec, but incoming ingress is {ingress.toLocaleString()} msgs/sec.
            <br />
            • Lag is accumulating at <strong>+{lagRate.toLocaleString()} records every second</strong>!
            <br />
            • Solution: Increase topic partitions to at least {Math.ceil(ingress / workerCapacity)} and scale consumer pods to match.
          </div>
        )}
      </div>
    </div>
  );
};
