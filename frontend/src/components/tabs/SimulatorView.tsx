import React from 'react';
import type { ModuleData } from '@/types/curriculum';
import { SignalToCloudSim } from '@/components/simulators/SignalToCloudSim';
import { FleetTcoSim } from '@/components/simulators/FleetTcoSim';
import { DeadbandFilterSim } from '@/components/simulators/DeadbandFilterSim';
import { SerializationShootoutSim } from '@/components/simulators/SerializationShootoutSim';
import { KafkaPartitionSim } from '@/components/simulators/KafkaPartitionSim';
import { BearingRulSim } from '@/components/simulators/BearingRulSim';
import { OtaWatchdogSim } from '@/components/simulators/OtaWatchdogSim';
import { CanaryRolloutSim } from '@/components/simulators/CanaryRolloutSim';
import { FedAvgAggregatorSim } from '@/components/simulators/FedAvgAggregatorSim';
import { BatteryHarvesterSim } from '@/components/simulators/BatteryHarvesterSim';
import { PlayCircle } from 'lucide-react';

interface SimulatorViewProps {
  module: ModuleData;
}

export const SimulatorView: React.FC<SimulatorViewProps> = ({ module }) => {
  const renderSimulator = () => {
    switch (module.id) {
      case 0:
        return <SignalToCloudSim />;
      case 1:
        return <FleetTcoSim />;
      case 2:
        return <DeadbandFilterSim />;
      case 3:
        return <SerializationShootoutSim />;
      case 4:
        return <KafkaPartitionSim />;
      case 5:
        return <BearingRulSim />;
      case 6:
        return <OtaWatchdogSim />;
      case 7:
        return <CanaryRolloutSim />;
      case 8:
        return <FedAvgAggregatorSim />;
      case 9:
        return <BatteryHarvesterSim />;
      default:
        return (
          <div className="p-8 text-center bg-zinc-900 border border-zinc-800 rounded-xl text-zinc-400">
            <PlayCircle className="w-8 h-8 mx-auto text-cyan-400 mb-2 opacity-50" />
            <p>Interactive simulator is being initialized for this module.</p>
          </div>
        );
    }
  };

  return (
    <div className="space-y-6">
      <div className="bg-zinc-900/40 border border-zinc-800/60 rounded-xl p-4 flex items-center justify-between">
        <div>
          <h2 className="text-sm font-bold text-white flex items-center gap-2">
            <span className="w-2 h-2 rounded-full bg-cyan-400 animate-pulse"></span>
            <span>Interactive Simulator Studio</span>
            <span className="text-xs font-mono text-zinc-500">[MODULE 0{module.id}]</span>
          </h2>
          <p className="text-xs text-zinc-400 mt-0.5">
            Hands-on physics and architecture sandboxes designed to make complex distributed trade-offs tangible for trainees.
          </p>
        </div>
      </div>

      {renderSimulator()}
    </div>
  );
};
