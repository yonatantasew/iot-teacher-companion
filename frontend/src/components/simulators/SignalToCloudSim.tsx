import React, { useState } from 'react';

export const SignalToCloudSim: React.FC = () => {
  const [temp, setTemp] = useState<number>(65.0);
  const [bits, setBits] = useState<number>(10);
  const [bus, setBus] = useState<'i2c' | 'spi' | 'rs485'>('i2c');

  const analogV = 0.5 + (temp / 100.0) * 2.5;
  const maxCounts = (1 << bits) - 1;
  const rawCount = Math.round((analogV / 3.3) * maxCounts);
  const measV = (rawCount / maxCounts) * 3.3;
  const reconTemp = ((measV - 0.5) / 2.5) * 100.0;
  const tempErr = Math.abs(temp - reconTemp);

  const hexVal = rawCount.toString(16).toUpperCase().padStart(4, '0');
  const hiByte = hexVal.substring(0, 2);
  const loByte = hexVal.substring(2, 4);

  let busFrame = `[0x48][0x00][0x${hiByte}][0x${loByte}]`;
  let busDetail = 'I2C Dev 0x48 + Reg 0x00 + 2 Data Bytes';

  if (bus === 'spi') {
    busFrame = `[CS=0][0x01][0x${hiByte}][0x${loByte}][CS=1]`;
    busDetail = 'SPI ChipSelect + OpCode 0x01 + 16-bit word';
  } else if (bus === 'rs485') {
    busFrame = `[0x01][0x03][0x02][0x${hiByte}][0x${loByte}][CRC16]`;
    busDetail = 'Modbus RTU: Slave 1 + Read 3 + 2B + CRC';
  }

  return (
    <div className="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 sm:p-8 space-y-6 max-w-5xl">
      <div>
        <h3 className="text-base sm:text-lg font-bold text-white flex items-center gap-2">
          <span>Signal-to-Cloud: The Physical Bit Journey Simulator</span>
          <span className="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">
            Module 0 Sim
          </span>
        </h3>
        <p className="text-xs text-zinc-400 mt-1">
          Adjust temperature and ADC resolution. Observe continuous physics turn into discrete voltages, registers, bus frames, and cloud packets.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
        <div>
          <div className="flex justify-between text-xs mb-1.5">
            <span className="text-zinc-400">Physical Heat (°C):</span>
            <span className="text-cyan-400 font-mono font-bold">{temp.toFixed(1)} °C</span>
          </div>
          <input
            type="range"
            min="0"
            max="100"
            step="0.5"
            value={temp}
            onChange={(e) => setTemp(parseFloat(e.target.value))}
            className="w-full cursor-pointer"
          />
        </div>

        <div>
          <label className="text-xs text-zinc-400 block mb-1.5 font-medium">
            ADC Resolution (Quantization):
          </label>
          <select
            value={bits}
            onChange={(e) => setBits(parseInt(e.target.value))}
            className="w-full bg-zinc-900 border border-zinc-700 rounded p-2 text-xs text-zinc-200 cursor-pointer"
          >
            <option value="8">8-bit ADC (256 discrete steps)</option>
            <option value="10">10-bit ADC (1,024 steps - Arduino)</option>
            <option value="12">12-bit ADC (4,096 steps - ESP32/STM32)</option>
            <option value="16">16-bit ADC (65,536 steps - Industrial)</option>
          </select>
        </div>

        <div>
          <label className="text-xs text-zinc-400 block mb-1.5 font-medium">
            Local Serial Bus Protocol:
          </label>
          <select
            value={bus}
            onChange={(e) => setBus(e.target.value as 'i2c' | 'spi' | 'rs485')}
            className="w-full bg-zinc-900 border border-zinc-700 rounded p-2 text-xs text-zinc-200 cursor-pointer"
          >
            <option value="i2c">I2C (2-Wire Chip-to-Chip ~10cm)</option>
            <option value="spi">SPI (4-Wire High Speed ~20cm)</option>
            <option value="rs485">RS-485 Modbus RTU (Differential ~1200m)</option>
          </select>
        </div>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5">
        <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg space-y-1">
          <span className="text-[10px] uppercase font-bold text-indigo-400 block font-mono">
            Step 1: Analog Physics
          </span>
          <span className="text-lg font-mono font-bold text-white block">
            {analogV.toFixed(4)} V
          </span>
          <span className="text-[11px] text-zinc-400 block">
            Transducer Output (0.5V - 3.0V)
          </span>
        </div>

        <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg space-y-1">
          <span className="text-[10px] uppercase font-bold text-cyan-400 block font-mono">
            Step 2: Microcontroller ADC
          </span>
          <span className="text-lg font-mono font-bold text-cyan-300 block">
            0x{rawCount.toString(16).toUpperCase().padStart(bits > 8 ? 4 : 2, '0')} ({rawCount})
          </span>
          <span className="text-[11px] text-amber-400 block">
            Quantization Err: ±{tempErr.toFixed(3)} °C
          </span>
        </div>

        <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg space-y-1">
          <span className="text-[10px] uppercase font-bold text-emerald-400 block font-mono">
            Step 3: Board Bus Frame
          </span>
          <span className="text-xs font-mono font-bold text-emerald-300 block truncate">
            {busFrame}
          </span>
          <span className="text-[11px] text-zinc-400 block">{busDetail}</span>
        </div>

        <div className="p-4 bg-zinc-950 border border-purple-500/30 rounded-lg space-y-1">
          <span className="text-[10px] uppercase font-bold text-purple-400 block font-mono">
            Step 4: Cloud Wire Payload
          </span>
          <span className="text-lg font-mono font-bold text-purple-300 block">
            29 Bytes
          </span>
          <span className="text-[11px] text-zinc-400 block">
            MQTT Binary vs 208B HTTP (86% Saved)
          </span>
        </div>
      </div>

      <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300 leading-relaxed">
        <strong className="text-cyan-400">Classroom Insight for Trainees:</strong>
        <br />
        • At <strong>{temp.toFixed(1)}°C</strong>, the transducer produces a continuous analog voltage of <strong>{analogV.toFixed(4)}V</strong>.
        <br />
        • Your <strong>{bits}-bit ADC</strong> divides the 3.3V range into <strong>{maxCounts.toLocaleString()} discrete steps</strong>, resulting in a step resolution of <strong>{((3.3 / maxCounts) * 1000).toFixed(2)} mV/step</strong>.
        <br />
        • Notice how an 8-bit ADC introduces noticeable quantization error, while a 12-bit ADC provides sub-0.02°C precision.
        <br />
        • Binary MQTT transmits this in <strong>29 bytes</strong>, cutting cellular data consumption by <strong>86%</strong> compared to REST JSON (208 bytes)!
      </div>
    </div>
  );
};
