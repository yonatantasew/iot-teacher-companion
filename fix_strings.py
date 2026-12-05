#!/usr/bin/env python3
import os
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "generate_app_js.py"), "r", encoding="utf-8") as f:
    text = f.read()

bad_mental = """      mentalModel: "The 6-Step Journey of a Physical Bit: Think of an IoT solution as a continuous physical signal that gets progressively compressed, packetized, and abstracted:
1. Physical Universe (Heat, Vibration, Pressure)
2. Transducer (Physics converts to 0-3.3V analog continuous voltage)
3. Microcontroller ADC (Analog-to-Digital Converter quantizes voltage into binary integers)
4. Local Bus Wires (GPIO, I2C, SPI, or RS-485 differential signals)
5. Radio Wave Modulation (Wi-Fi, BLE, LoRa CSS chirps, or Cellular QAM)
6. Distributed Cloud Pipeline (MQTT Broker, Stream Buffer, Time-Series TSDB, Grafana Pixel).","""

good_mental = """      mentalModel: "The 6-Step Journey of a Physical Bit: Think of an IoT solution as a continuous physical signal that gets progressively compressed, packetized, and abstracted: (1) Physical Universe (Heat, Vibration, Pressure) -> (2) Transducer (Converts to 0-3.3V analog continuous voltage) -> (3) Microcontroller ADC (Quantizes voltage into binary integers) -> (4) Local Bus Wires (GPIO, I2C, SPI, or RS-485 differential signals) -> (5) Radio Wave Modulation (Wi-Fi, BLE, LoRa CSS chirps, or Cellular QAM) -> (6) Distributed Cloud Pipeline (MQTT Broker, Stream Buffer, Time-Series TSDB, Grafana Pixel).","""

bad_trap = """      trap: "The 'Floating Pin' & 'Busy-Wait Polling' Traps: 
1. The Floating Pin: Novice developers leave an MCU input pin unconfigured without a pull-up or pull-down resistor. Electromagnetic noise in the room causes the pin voltage to float between 0 and 1, firing phantom alarms.
2. The Busy-Wait Sleep Trap: Putting `time.sleep(1000)` inside an embedded control loop blocks the CPU, missing critical external sensor interrupts and wasting battery. Always use hardware interrupt service routines (ISR) and low-power sleep timers.","""

good_trap = """      trap: "The 'Floating Pin' & 'Busy-Wait Polling' Traps: (1) The Floating Pin: Novice developers leave an MCU input pin unconfigured without a pull-up or pull-down resistor; electromagnetic noise in the room causes the pin voltage to float between 0 and 1, firing phantom alarms. (2) The Busy-Wait Sleep Trap: Putting time.sleep(1000) inside an embedded control loop blocks the CPU, missing critical external sensor interrupts and wasting battery. Always use hardware interrupt service routines (ISR) and low-power sleep timers.","""

text = text.replace(bad_mental, good_mental)
text = text.replace(bad_trap, good_trap)

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "generate_app_js.py"), "w", encoding="utf-8") as f:
    f.write(text)

print("Fixed strings in generate_app_js.py.")
