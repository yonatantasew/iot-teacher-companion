import React, { useState } from 'react';
import { ShieldCheck, HardDrive, AlertOctagon, RefreshCw, CheckCircle2, XCircle } from 'lucide-react';

export const OtaWatchdogSim: React.FC = () => {
  const [isTampered, setIsTampered] = useState<boolean>(false);
  const [bankAActive, setBankAActive] = useState<boolean>(true);
  const [bankAVersion] = useState<string>("v1.0.0-RELEASE (SHA-256 Validated)");
  const [bankBVersion, setBankBVersion] = useState<string>("Staging (Empty / Standby)");
  const [logs, setLogs] = useState<Array<{ text: string; color: string }>>([
    { text: "[BOOTLOADER READY] Active partition is Bank A (v1.0.0). Hardware watchdog enabled.", color: "text-zinc-400" }
  ]);

  const handleTamperToggle = (tampered: boolean) => {
    setIsTampered(tampered);
    setLogs((prev) => [
      ...prev,
      {
        text: tampered
          ? "[INTEGRITY CONFIG] Injected 1-byte bit-flip into firmware header. ECDSA signature hash mismatch will occur."
          : "[INTEGRITY CONFIG] Restored cryptographic signature: Signed with OEM Root CA ECDSA NIST P-256 private key.",
        color: tampered ? "text-amber-400" : "text-emerald-400"
      }
    ]);
  };

  const handleTriggerOta = (shouldConfirm: boolean) => {
    if (isTampered) {
      setLogs([
        { text: "[OTA RECV] Downloaded 512 KB firmware bundle to Flash Bank B.", color: "text-cyan-400" },
        { text: "[BOOTLOADER] Verifying ECDSA NIST P-256 digital signature against OTP eFuse key...", color: "text-amber-400" },
        { text: "[SECURITY FAULT] Signature verification FAILED! Hash mismatch (Avalanche effect).", color: "text-rose-400 font-bold" },
        { text: "[REJECTED] Erasing corrupted Bank B staging area. Boot pointer remains securely locked on Bank A (v1.0.0)!", color: "text-rose-300" }
      ]);
      setBankAActive(true);
      setBankBVersion("Staging (Corrupt image erased)");
      return;
    }

    if (shouldConfirm) {
      setBankAActive(false);
      setBankBVersion("v2.1.0-PRODUCTION (Active)");
      setLogs([
        { text: "[OTA RECV] Downloaded 512 KB firmware bundle to Flash Bank B.", color: "text-cyan-400" },
        { text: "[BOOTLOADER] ECDSA signature VERIFIED via burned OTP eFuse public key.", color: "text-emerald-400" },
        { text: "[TRIAL BOOT] Swapped boot pointer to Bank B. Starting 60s hardware watchdog countdown...", color: "text-cyan-300" },
        { text: "• Cellular LTE-M Connection Established (RSRP: -82 dBm, Band 20)", color: "text-zinc-300" },
        { text: "• mTLS Handshake Completed with EMQX Broker (Port 8883)", color: "text-zinc-300" },
        { text: "[SUCCESS] Application verified telemetry loop and called boot_confirm()!", color: "text-emerald-300 font-bold" },
        { text: "[PERMANENT COMMIT] Bank B marked primary. Bank A retained as fallback rollback slot.", color: "text-emerald-400" }
      ]);
    } else {
      setBankAActive(true);
      setBankBVersion("v2.1.0 (Unstable - Rolled back)");
      setLogs([
        { text: "[OTA RECV] Downloaded 512 KB firmware bundle to Flash Bank B.", color: "text-cyan-400" },
        { text: "[BOOTLOADER] ECDSA signature verified. Swapped boot pointer to Bank B.", color: "text-emerald-400" },
        { text: "[TRIAL BOOT] Rebooted into Bank B. Watchdog counting down (60s)...", color: "text-amber-300" },
        { text: "[KERNEL PANIC] Null pointer dereference in modem UART interrupt handler!", color: "text-rose-400 font-bold" },
        { text: "• Firmware failed to reach health state; boot_confirm() was NEVER called.", color: "text-rose-300" },
        { text: "[HARDWARE WATCHDOG EXPIRED] Countdown reached 0. Resetting microcontroller via RST pin...", color: "text-amber-400 font-bold" },
        { text: "[SAFE AUTONOMOUS RECOVERY] Bootloader reverted boot pointer back to Bank A (v1.0.0)! Zero device bricking.", color: "text-emerald-400 font-bold" }
      ]);
    }
  };

  const resetSim = () => {
    setBankAActive(true);
    setIsTampered(false);
    setBankBVersion("Staging (Empty / Standby)");
    setLogs([
      { text: "[BOOTLOADER READY] Flash partition Bank A is active (v1.0.0). System stable.", color: "text-zinc-400" }
    ]);
  };

  return (
    <div className="bg-zinc-900/80 border border-zinc-800 rounded-xl p-6 space-y-6">
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-2 border-b border-zinc-800/80 pb-4">
        <div>
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <HardDrive className="w-5 h-5 text-cyan-400" />
            <span>Dual-Bank A/B Flash & Hardware Watchdog Rollback Simulator</span>
            <span className="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 6 Sim</span>
          </h3>
          <p className="text-xs text-zinc-400 mt-1">
            Simulate over-the-air firmware updates with cryptographic ECDSA authentication, trial boot verification, and autonomous hardware watchdog rollback.
          </p>
        </div>
        <button
          onClick={resetSim}
          className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-zinc-800 hover:bg-zinc-700 text-zinc-200 border border-zinc-700 transition"
        >
          <RefreshCw className="w-3.5 h-3.5" />
          <span>Reset Flash</span>
        </button>
      </div>

      {/* Control Steps */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
        <div className="space-y-3">
          <label className="text-xs text-zinc-400 block font-semibold">
            Step 1: Firmware Image Cryptographic Integrity:
          </label>
          <div className="flex gap-2">
            <button
              onClick={() => handleTamperToggle(false)}
              className={`px-3 py-2 rounded text-xs font-semibold transition border flex items-center gap-1.5 ${
                !isTampered
                  ? 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40 shadow-sm'
                  : 'bg-zinc-900 text-zinc-400 border-zinc-800 hover:text-zinc-200'
              }`}
            >
              <CheckCircle2 className="w-3.5 h-3.5" />
              <span>Valid ECDSA Signature</span>
            </button>
            <button
              onClick={() => handleTamperToggle(true)}
              className={`px-3 py-2 rounded text-xs font-semibold transition border flex items-center gap-1.5 ${
                isTampered
                  ? 'bg-rose-500/20 text-rose-300 border-rose-500/40 shadow-sm'
                  : 'bg-zinc-900 text-zinc-400 border-zinc-800 hover:text-zinc-200'
              }`}
            >
              <XCircle className="w-3.5 h-3.5" />
              <span>Tampered Binary (Corrupt)</span>
            </button>
          </div>
        </div>

        <div className="space-y-3">
          <label className="text-xs text-zinc-400 block font-semibold">
            Step 2: Trial Boot Execution & Health Check:
          </label>
          <div className="flex flex-wrap gap-2">
            <button
              onClick={() => handleTriggerOta(true)}
              className="px-3 py-2 rounded text-xs font-semibold bg-cyan-600 hover:bg-cyan-500 text-white shadow-md transition flex items-center gap-1.5"
            >
              <ShieldCheck className="w-3.5 h-3.5" />
              <span>Healthy Update (calls boot_confirm)</span>
            </button>
            <button
              onClick={() => handleTriggerOta(false)}
              className="px-3 py-2 rounded text-xs font-semibold bg-rose-600 hover:bg-rose-500 text-white shadow-md transition flex items-center gap-1.5"
            >
              <AlertOctagon className="w-3.5 h-3.5" />
              <span>Crash / Watchdog Timeout</span>
            </button>
          </div>
        </div>
      </div>

      {/* Visual Flash Banks */}
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        {/* Flash Bank A */}
        <div
          className={`p-4 bg-zinc-950 rounded-xl space-y-2 border transition ${
            bankAActive
              ? 'border-cyan-500/50 shadow-md shadow-cyan-500/10'
              : 'border-zinc-800/80 opacity-70'
          }`}
        >
          <div className="flex justify-between items-center">
            <span className="text-xs font-bold text-cyan-400 uppercase font-mono flex items-center gap-1.5">
              <HardDrive className="w-3.5 h-3.5" />
              <span>FLASH BANK A (512 KB Internal Flash)</span>
            </span>
            <span
              className={`text-[10px] px-2 py-0.5 rounded font-bold ${
                bankAActive
                  ? 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/30'
                  : 'bg-zinc-800 text-zinc-500'
              }`}
            >
              {bankAActive ? 'ACTIVE BOOT' : 'PASSIVE BACKUP'}
            </span>
          </div>
          <p className="text-sm font-mono text-zinc-200">{bankAVersion}</p>
          <div className="text-[10px] text-zinc-500">
            Memory Offset: <code className="text-zinc-400">0x08000000 - 0x0807FFFF</code>
          </div>
        </div>

        {/* Flash Bank B */}
        <div
          className={`p-4 bg-zinc-950 rounded-xl space-y-2 border transition ${
            !bankAActive
              ? 'border-emerald-500/50 shadow-md shadow-emerald-500/10'
              : 'border-zinc-800/80'
          }`}
        >
          <div className="flex justify-between items-center">
            <span className="text-xs font-bold text-zinc-400 uppercase font-mono flex items-center gap-1.5">
              <HardDrive className="w-3.5 h-3.5" />
              <span>FLASH BANK B (512 KB Internal Flash)</span>
            </span>
            <span
              className={`text-[10px] px-2 py-0.5 rounded font-bold ${
                !bankAActive
                  ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/30'
                  : 'bg-zinc-800 text-zinc-400'
              }`}
            >
              {!bankAActive ? 'ACTIVE BOOT' : 'STAGING / PASSIVE'}
            </span>
          </div>
          <p className="text-sm font-mono text-zinc-300">{bankBVersion}</p>
          <div className="text-[10px] text-zinc-500">
            Memory Offset: <code className="text-zinc-400">0x08080000 - 0x080FFFFF</code>
          </div>
        </div>
      </div>

      {/* Bootloader Execution Log */}
      <div className="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono space-y-1.5 max-h-56 overflow-y-auto">
        <div className="text-zinc-500 uppercase text-[10px] tracking-wider mb-2 border-b border-zinc-800 pb-1">
          [Dual-Bank Hardware Bootloader Serial Console: 115200 Baud]
        </div>
        {logs.map((log, idx) => (
          <div key={idx} className={log.color}>
            {log.text}
          </div>
        ))}
      </div>
    </div>
  );
};
