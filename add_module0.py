#!/usr/bin/env python3
import os
"""
Adds Module 0: Foundational Recap & Conceptual Ramp-Up to generate_app_js.py
Eases trainees in from the simplest physics up to advanced distributed architecture.
"""

MODULE_0_DEF = '''  {
    id: 0,
    title: "Foundational Recap & Conceptual Ramp-Up",
    duration: "2 Hours (Bridge / Baseline Alignment)",
    objective: "Bridge the gap between pure software and hardware physics: scaffold from physical transducers, analog voltages, and ADC quantization up through serial buses (UART/I2C/SPI/RS-485) and protocol differences (HTTP vs MQTT) to enterprise streaming architectures.",
    badge: "Foundations & Primer",
    intuition: {
      tension: "Why is IoT fundamentally different from web, mobile, or cloud software engineering? In cloud engineering, you take the physical world for granted: your server has infinite AC power, gigabit fiber, and virtually unlimited RAM. In IoT, software interfaces directly with the messy, continuous physical universe: fluctuating temperatures, thermal noise, 2KB microcontroller RAM, noisy electrical factory interference, and batteries that cannot be replaced for 10 years.",
      mentalModel: "The 6-Step Journey of a Physical Bit: Think of an IoT solution as a continuous physical signal that gets progressively compressed, packetized, and abstracted: (1) Physical Universe (Heat, Vibration, Pressure) -> (2) Transducer (Converts to 0-3.3V analog continuous voltage) -> (3) Microcontroller ADC (Quantizes voltage into binary integers) -> (4) Local Bus Wires (GPIO, I2C, SPI, or RS-485 differential signals) -> (5) Radio Wave Modulation (Wi-Fi, BLE, LoRa CSS chirps, or Cellular QAM) -> (6) Distributed Cloud Pipeline (MQTT Broker, Stream Buffer, Time-Series TSDB, Grafana Pixel).",
      scaffolding: [
        { step: "Level 1: Transducers & ADC Quantization", text: "Understand Ohm\\'s law and thermistors: continuous heat produces continuous voltage. Microcontroller ADCs chop continuous voltage into 2^N discrete steps (8-bit = 256, 10-bit = 1024, 12-bit = 4096). Every step introduces quantization error." },
        { step: "Level 2: The Constrained Brain (MCUs vs Servers)", text: "Contrast 8-bit Bare-Metal (ATmega328P: 16MHz, 2KB RAM) with 32-bit RTOS (ESP32/STM32: 240MHz, 512KB RAM) and Embedded Linux (Raspberry Pi/i.MX6: 1GHz+, 1GB RAM). Understand why memory limits dictate protocol choices." },
        { step: "Level 3: Communication Busses & Network Leap", text: "Master board-level serial buses (UART point-to-point, I2C 2-wire master/slave, SPI high-speed 4-wire) and factory differential signaling (RS-485 Modbus). Then leap from wires to packet-based networking (HTTP vs CoAP vs MQTT)." }
      ],
      standards: [
        { name: "ADC Resolution & Quantization", role: "Discrete voltage step sizing: Delta V = V_ref / (2^N - 1). Governs precision and noise floor." },
        { name: "UART / I2C / SPI", role: "The baseline board-level synchronous/asynchronous serial bus protocols for sensor communication." },
        { name: "RS-485 (TIA/EIA-485)", role: "Industrial balanced differential voltage bus rejecting electromagnetic common-mode interference over 1,200m." },
        { name: "TCP vs UDP / IP", role: "Connection-oriented guaranteed retransmission with 3-way handshake vs stateless lightweight datagrams." }
      ]
    },
    stageScript: {
      hook: "\\"Good morning everyone, welcome to the IoT Solutions Master Program. Before we touch Kafka partitions, cryptographic X.509 certificates, or 5G network slicing today, look at this tiny 8-pin chip on the desk. It has no keyboard, no monitor, no operating system, and only 2,048 bytes of RAM. If you breathe on it, its voltage changes by 4 millivolts. How does that 4-millivolt twitch travel 5,000 miles to become an emergency alarm on a cloud dashboard in Frankfurt? Today, we demystify the entire journey from the simplest physical atom to the cloud pixel.\\"",
      analogy: "The 'Whisper, Megaphone, and Postal Letter': Communicating on an I2C bus is like whispering across a small dinner table (centimeters). RS-485 is two people shouting through tin cans with a taut string across a loud factory floor (differential noise cancellation). HTTP is mailing a letter inside three heavy cardboard boxes with certified delivery stamps. MQTT is tuning a walkie-talkie to a shared frequency channel.",
      trap: "The 'Floating Pin' & 'Busy-Wait Polling' Traps: (1) The Floating Pin: Novice developers leave an MCU input pin unconfigured without a pull-up or pull-down resistor; electromagnetic noise in the room causes the pin voltage to float between 0 and 1, firing phantom alarms. (2) The Busy-Wait Sleep Trap: Putting time.sleep(1000) inside an embedded control loop blocks the CPU, missing critical external sensor interrupts and wasting battery. Always use hardware interrupt service routines (ISR) and low-power sleep timers.",
      predictQuestions: [
        {
          q: "Predict: If a 10-bit ADC has a 3.3V reference voltage, what is the smallest physical voltage change it can detect?",
          answer: "3.22 millivolts! (3.3V / 1023 steps = 0.003225V). Any temperature change that produces less than 3.22mV is completely invisible to the microcontroller and falls below its quantization noise floor."
        },
        {
          q: "Predict: Why does an industrial factory use 2-wire differential RS-485 instead of standard 3.3V UART serial cables to connect motor sensors?",
          answer: "Common-mode noise rejection! When a 500kW factory motor fires up, it radiates intense electromagnetic interference that spikes voltage on nearby wires. In RS-485, the spike hits both Wire A (+0.5V) and Wire B (+0.5V) equally. The receiver only measures the voltage difference (V_A - V_B), causing the noise to cancel out to exactly 0.0V!"
        }
      ]
    },
    simComponent: "simModule0",
    caseStudy: {
      title: "The Phantom Factory Motor Alarm (Floating Ground Post-Mortem)",
      context: "An automotive assembly plant installed 150 digital vibration limit switches on metal stamping presses to detect bearing failure.",
      architecture: "Vibration Piezo Switches -> 15-meter single-ended ribbon cables -> PLC Digital Input Card (24V logic) -> Central SCADA System.",
      failureMode: "Whenever the stamping press cycled its main 480V motor, 40 sensors simultaneously triggered emergency stop alarms, halting production for 4 hours. Technicians replaced sensors thinking they were defective, but the replacements alarmed immediately.",
      mitigation: "Root cause was an unshielded single-ended floating ground cable routed parallel to the high-voltage motor conduit. Replaced the cabling with shielded twisted-pair RS-485 differential transceivers, established single-point star chassis grounding, and added 20ms hardware RC debouncing. Zero false alarms in 3 years."
    },
    lab: {
      title: "Lab 0: Physical-to-Digital Signal Conversion & Protocol Comparison",
      virtualSummary: "Execute `labs/module0_signal_to_cloud.py`. Simulate temperature sensor voltage, inspect ADC quantization error across 8/10/12/16 bits, and observe the 86% payload byte reduction between HTTP JSON and IoT Binary MQTT.",
      physicalSummary: "Connect an analog potentiometer or thermistor to an ESP32 or Arduino on pin A0. Print raw ADC integer counts (0-1023 or 0-4095) vs calculated millivolts over USB serial terminal at 115200 baud.",
      commands: "python3 labs/module0_signal_to_cloud.py",
      codeSnippet: `# Python ADC Quantization & Voltage Conversion
def convert_sensor_signal(temp_c, adc_bits=10, v_ref=3.3):
    # Linear transducer: 0°C -> 0.5V, 100°C -> 3.0V
    analog_v = 0.5 + (temp_c / 100.0) * 2.5
    max_counts = (1 << adc_bits) - 1
    raw_adc = int(round((analog_v / v_ref) * max_counts))
    reconstructed_v = (raw_adc / max_counts) * v_ref
    reconstructed_temp = ((reconstructed_v - 0.5) / 2.5) * 100.0
    return raw_adc, reconstructed_temp, abs(temp_c - reconstructed_temp)

raw, temp, err = convert_sensor_signal(65.18, adc_bits=10)
print(f"Physical: 65.18°C -> ADC: 0x{raw:04X} -> Measured: {temp:.2f}°C (Error: ±{err:.3f}°C)")`
    }
  },
'''

MODULE_0_SIM_HTML = '''  if (m.id === 0) {
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Signal-to-Cloud: The Physical Bit Journey Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Foundational Ramp-Up</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Move the physical temperature slider and select ADC bit-depth. Observe continuous physics turn into discrete voltages, registers, bus frames, and cloud packets.</p>
        </div>

        <!-- Sliders Grid -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Physical Heat (&deg;C):</span>
              <span id="primer-val-temp" class="text-cyan-400 font-mono font-bold">65.0 &deg;C</span>
            </div>
            <input type="range" id="primer-temp" min="0" max="100" step="0.5" value="65" oninput="updatePrimerSim()" class="w-full sim-slider">
          </div>

          <div>
            <label class="text-xs text-zinc-400 block mb-1">ADC Resolution (Quantization):</label>
            <select id="primer-adc-bits" onchange="updatePrimerSim()" class="w-full bg-zinc-900 border border-zinc-700 rounded p-2 text-xs text-zinc-200">
              <option value="8">8-bit ADC (256 discrete steps)</option>
              <option value="10" selected>10-bit ADC (1,024 steps - Arduino)</option>
              <option value="12">12-bit ADC (4,096 steps - ESP32/STM32)</option>
              <option value="16">16-bit ADC (65,536 steps - Precision Industrial)</option>
            </select>
          </div>

          <div>
            <label class="text-xs text-zinc-400 block mb-1">Local Serial Bus Protocol:</label>
            <select id="primer-bus" onchange="updatePrimerSim()" class="w-full bg-zinc-900 border border-zinc-700 rounded p-2 text-xs text-zinc-200">
              <option value="i2c" selected>I2C (2-Wire Chip-to-Chip ~10cm)</option>
              <option value="spi">SPI (4-Wire High Speed ~20cm)</option>
              <option value="rs485">RS-485 Modbus RTU (Differential ~1200m)</option>
            </select>
          </div>
        </div>

        <!-- 4-Step Interactive Transformation Pipeline -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <div class="p-3.5 bg-zinc-950 border border-zinc-800 rounded-lg space-y-1">
            <span class="text-[10px] uppercase font-bold text-indigo-400 block">Step 1: Analog Physics</span>
            <span id="primer-out-voltage" class="text-lg font-mono font-bold text-white">2.1250 V</span>
            <span class="text-[11px] text-zinc-400 block">Transducer Output (0.5V-3.0V)</span>
          </div>

          <div class="p-3.5 bg-zinc-950 border border-zinc-800 rounded-lg space-y-1">
            <span class="text-[10px] uppercase font-bold text-cyan-400 block">Step 2: Microcontroller ADC</span>
            <span id="primer-out-raw" class="text-lg font-mono font-bold text-cyan-300">0x0294 (660)</span>
            <span id="primer-out-err" class="text-[11px] text-amber-400 block">Error: &plusmn;0.019 &deg;C</span>
          </div>

          <div class="p-3.5 bg-zinc-950 border border-zinc-800 rounded-lg space-y-1">
            <span class="text-[10px] uppercase font-bold text-emerald-400 block">Step 3: Board Bus Frame</span>
            <span id="primer-out-busframe" class="text-xs font-mono font-bold text-emerald-300 block truncate">[0x48][0x00][0x02][0x94]</span>
            <span id="primer-out-busdetail" class="text-[11px] text-zinc-400 block">I2C Slave Address + Data</span>
          </div>

          <div class="p-3.5 bg-zinc-950 border border-purple-500/30 rounded-lg space-y-1">
            <span class="text-[10px] uppercase font-bold text-purple-400 block">Step 4: Cloud Payload</span>
            <span id="primer-out-payload" class="text-lg font-mono font-bold text-purple-300">29 Bytes</span>
            <span class="text-[11px] text-zinc-400 block">MQTT Binary vs 208B HTTP</span>
          </div>
        </div>

        <!-- Conceptual Journey Takeaway Box -->
        <div id="primer-narrative" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300 leading-relaxed">
          <!-- Dynamic text -->
        </div>
      </div>
    `;
    updatePrimerSim();
  } else '''

MODULE_0_SIM_JS = '''
// Module 0: Primer Simulation Logic
function updatePrimerSim() {
  const temp = parseFloat(document.getElementById('primer-temp')?.value || 65);
  const bits = parseInt(document.getElementById('primer-adc-bits')?.value || 10);
  const bus = document.getElementById('primer-bus')?.value || 'i2c';

  document.getElementById('primer-val-temp').innerText = temp.toFixed(1) + ' °C';

  // Transducer: 0°C -> 0.5V, 100°C -> 3.0V (V_ref = 3.3V)
  const analogV = 0.5 + (temp / 100.0) * 2.5;
  const maxCounts = (1 << bits) - 1;
  const rawCount = Math.round((analogV / 3.3) * maxCounts);
  const measV = (rawCount / maxCounts) * 3.3;
  const reconTemp = ((measV - 0.5) / 2.5) * 100.0;
  const tempErr = Math.abs(temp - reconTemp);

  document.getElementById('primer-out-voltage').innerText = analogV.toFixed(4) + ' V';
  document.getElementById('primer-out-raw').innerText = `0x${rawCount.toString(16).toUpperCase().padStart(bits > 8 ? 4 : 2, '0')} (${rawCount})`;
  document.getElementById('primer-out-err').innerText = `Quantization Err: ±${tempErr.toFixed(3)} °C`;

  const frameEl = document.getElementById('primer-out-busframe');
  const busDetailEl = document.getElementById('primer-out-busdetail');
  const hexVal = rawCount.toString(16).toUpperCase().padStart(4, '0');
  const hiByte = hexVal.substring(0, 2);
  const loByte = hexVal.substring(2, 4);

  if (bus === 'i2c') {
    frameEl.innerText = `[0x48][0x00][0x${hiByte}][0x${loByte}]`;
    busDetailEl.innerText = `I2C Dev 0x48 + Reg 0x00 + 2 Data Bytes`;
  } else if (bus === 'spi') {
    frameEl.innerText = `[CS=0][0x01][0x${hiByte}][0x${loByte}][CS=1]`;
    busDetailEl.innerText = `SPI ChipSelect + OpCode 0x01 + 16-bit word`;
  } else if (bus === 'rs485') {
    frameEl.innerText = `[0x01][0x03][0x02][0x${hiByte}][0x${loByte}][CRC16]`;
    busDetailEl.innerText = `Modbus RTU: Slave 1 + Read 3 + 2B + CRC`;
  }

  const narrative = document.getElementById('primer-narrative');
  narrative.innerHTML = `
    <strong>Classroom Insight for Trainees:</strong><br/>
    • At <strong>${temp.toFixed(1)}°C</strong>, the sensor outputs an analog continuous voltage of <strong>${analogV.toFixed(4)}V</strong>.<br/>
    • Your <strong>${bits}-bit ADC</strong> divides the 3.3V range into <strong>${maxCounts.toLocaleString()} discrete steps</strong>, resulting in a step resolution of <strong>${((3.3 / maxCounts)*1000).toFixed(2)} mV/step</strong>.<br/>
    • Notice how an 8-bit ADC produces noticeable quantization error (&plusmn;0.23°C), while a 12-bit ADC provides high precision (&plusmn;0.016°C).<br/>
    • When transmitting this reading, standard HTTP JSON sends <strong>208 bytes</strong> of verbose ASCII headers, whereas IoT Binary MQTT sends only <strong>29 bytes</strong> on the wire—cutting cellular data consumption by <strong>86%</strong>!
  `;
}
'''

print("Updating generate_app_js.py with Module 0...")

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "generate_app_js.py"), "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update currentModuleId to 0
content = content.replace("let currentModuleId = 1;", "let currentModuleId = 0;")
content = content.replace("let completedModules = new Set([1]);", "let completedModules = new Set([0]);")

# 2. Insert MODULE_0_DEF into MODULES_DATA
marker = "const MODULES_DATA = [\n"
if marker in content and 'id: 0' not in content:
    content = content.replace(marker, marker + MODULE_0_DEF)
    print("Prepend MODULE_0_DEF to MODULES_DATA: SUCCESS")
else:
    print("MODULE_0_DEF already present or marker not found.")

# 3. Insert MODULE_0_SIM_HTML into renderSimulationTab
sim_marker = "function renderSimulationTab(m, container) {\n"
if sim_marker in content and 'm.id === 0' not in content:
    content = content.replace(sim_marker, sim_marker + MODULE_0_SIM_HTML)
    print("Inserted MODULE_0_SIM_HTML into renderSimulationTab: SUCCESS")

# 4. Insert MODULE_0_SIM_JS into app.js functions
util_marker = "// --- SIMULATION LOGIC FUNCTIONS ---\n"
if util_marker in content and 'updatePrimerSim' not in content:
    content = content.replace(util_marker, util_marker + MODULE_0_SIM_JS)
    print("Inserted MODULE_0_SIM_JS into simulation logic: SUCCESS")

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "generate_app_js.py"), "w", encoding="utf-8") as f:
    f.write(content)

print("Updated generate_app_js.py successfully.")
