// IoT Solutions Teacher Qualification & Mastery Academy Engine
// Complete 10-Module Zero-to-Expert Curriculum with Full Pedagogical Depth

const MODULES_DATA = [
  {
    "id": 0,
    "title": "Foundational Recap & Conceptual Ramp-Up",
    "duration": "2 Hours (Bridge / Baseline Alignment)",
    "badge": "Foundations & Primer",
    "objective": "Bridge the gap between physical electronics and software engineering: demystify how continuous physical phenomena turn into analog voltages, how ADCs discretize voltages into binary numbers, how on-board serial buses (UART, I2C, SPI, RS-485) transmit them, and why the internet protocol stack must be re-engineered for constrained edge devices.",
    "lecture": {
      "title": "The Physical Atom to Cloud Pixel: Demystifying the IoT Signal Path",
      "subtitle": "From Transducer Physics and ADC Quantization to Bare-Metal Firmware and Protocol Overhead",
      "sections": [
        {
          "heading": "1. Why IoT is Fundamentally Different from Web and Cloud Engineering",
          "content": "In traditional enterprise web and cloud software, engineers take the physical universe for granted. Your code executes inside a climate-controlled data center with uninterruptible dual-grid AC power, redundant gigabit fiber links, and virtually infinite RAM and storage. If an API is slow or data grows, the standard response is horizontal scaling\u2014spin up more container instances.\n\nIn Internet of Things (IoT) engineering, your software directly interfaces with the messy, noisy, resource-constrained physical world. \n\nAn IoT device is an autonomous electronic node deployed in an unmanned, hostile environment: bolted to a vibrating 500kW industrial motor, submerged in a wastewater conduit, or mounted atop a remote utility pole in the desert. It must operate reliably on a single 3.6V lithium coin-cell battery for 10 years without a technician visit. It has 2 KB to 512 KB of RAM\u2014less memory than a single favicon icon on a webpage. \n\nIn this discipline, physics dominates software:\n\u2022 Every CPU clock cycle drains chemical energy from the battery.\n\u2022 Every byte transmitted over a cellular or radio transceiver directly depletes milliwatt-hours.\n\u2022 Environmental heat introduces thermal noise and analog sensor drift.\n\u2022 Network connections are intermittently severed by physical obstructions, electromagnetic motor interference, and inclement weather.",
          "formula": "Energy Consumed (Joules) = Voltage (V) \u00d7 Current (A) \u00d7 Time (seconds)"
        },
        {
          "heading": "2. Transducers and Analog Signal Generation",
          "content": "At the boundary between physics and silicon sits the transducer. A sensor is an energy converter: it converts a physical phenomenon (temperature, pressure, acceleration, magnetic field, light) into a measurable electrical property\u2014usually resistance, capacitance, or voltage.\n\nConsider a Negative Temperature Coefficient (NTC) Thermistor. Its electrical resistance decreases non-linearly as ambient temperature rises according to the Steinhart-Hart equation. \n\nMicrocontrollers cannot measure pure resistance directly; they can only measure voltage. Therefore, the thermistor is placed into an electrical circuit known as a Voltage Divider. A stable reference voltage (Vref, typically 3.3V) is applied across the series combination of a fixed resistor (R1) and the thermistor (Rth). The voltage at the midpoint between the two resistors (Vout) is fed directly into the analog input pin of the microcontroller.",
          "formula": "V_out = V_ref \u00d7 [ R_th(T) / (R_1 + R_th(T)) ]",
          "code": "// Voltage Divider Calculation in Embedded C\nfloat calculate_temperature(float v_out, float v_ref, float r1, float b_coef, float t0, float r0) {\n    // 1. Calculate Thermistor Resistance from measured output voltage\n    float r_th = r1 * (v_out / (v_ref - v_out));\n    \n    // 2. Steinhart-Hart / B-parameter equation (Kelvin to Celsius)\n    float steinhart = (1.0 / t0) + (1.0 / b_coef) * log(r_th / r0);\n    float temp_celsius = (1.0 / steinhart) - 273.15;\n    return temp_celsius;\n}"
        },
        {
          "heading": "3. The Analog-to-Digital Converter (ADC): Quantization & Noise",
          "content": "The physical world is continuous: between 20.0\u00b0C and 21.0\u00b0C lie an infinite number of temperature states. Computers, however, are discrete binary machines composed of logic gates that only understand binary 0s and 1s.\n\nThe bridge between these realms is the Analog-to-Digital Converter (ADC). The ADC samples the continuous input voltage and maps it into one of 2^N discrete integer bins (where N is the bit resolution of the ADC).\n\nCommon ADC Bit Depths:\n\u2022 8-bit ADC: 2^8 = 256 discrete levels. Resolution = 3.3V / 255 = 12.94 mV per step.\n\u2022 10-bit ADC (Arduino Uno / ATmega328P): 2^10 = 1,024 discrete levels. Resolution = 3.3V / 1023 = 3.22 mV per step.\n\u2022 12-bit ADC (ESP32, STM32 ARM Cortex-M): 2^12 = 4,096 discrete levels. Resolution = 3.3V / 4095 = 0.805 mV per step.\n\u2022 16-bit ADC (Industrial Precision Texas Instruments ADS1115): 2^16 = 65,536 discrete levels. Resolution = 3.3V / 65535 = 0.050 mV per step.\n\nQuantization Error:\nBecause the ADC must round the continuous voltage to the nearest integer count, an unavoidable quantization error of \u00b10.5 LSB (Least Significant Bit) is introduced into every reading. If an 8-bit sensor system measures temperature spanning 0\u00b0C to 100\u00b0C over 3.3V, a 12.94 mV quantization step corresponds to a temperature uncertainty of \u00b10.39\u00b0C. No software algorithm or machine learning model can ever recover information lost during quantization.",
          "formula": "V_LSB = V_ref / (2^N - 1)   |   SQNR \u2248 6.02 \u00d7 N + 1.76 dB"
        },
        {
          "heading": "4. Microcontroller Compute Hierarchy: Bare-Metal vs RTOS vs Embedded Linux",
          "content": "Where does IoT firmware execute? Selecting the compute tier is an engineering trade-off between deterministic responsiveness, power consumption, memory, and unit cost:\n\n1. 8-Bit Bare-Metal (e.g., Microchip ATmega328P):\n\u2022 Specs: 16 MHz clock, 2 KB SRAM, 32 KB Flash.\n\u2022 Execution Model: A single infinite loop (super-loop) with hardware Interrupt Service Routines (ISRs).\n\u2022 Constraints: No Operating System. Dynamic memory allocation (malloc/free) is strictly forbidden because 2 KB of memory fragments rapidly, resulting in hard heap-stack collisions and processor reset.\n\n2. 32-Bit Microcontroller with RTOS (e.g., Espressif ESP32, STMicroelectronics STM32 Cortex-M4):\n\u2022 Specs: 80\u2013240 MHz clock, 320\u2013512 KB SRAM, 4\u201316 MB external Flash, integrated Wi-Fi/BLE radio.\n\u2022 Execution Model: Real-Time Operating System (FreeRTOS or Zephyr). Preemptive priority-based task scheduler.\n\u2022 Advantage: High-priority tasks (e.g., sampling a vibration sensor at 10 kHz) preempt lower-priority tasks (e.g., waiting for a Wi-Fi TCP handshake), guaranteeing deterministic execution down to microseconds.\n\n3. Embedded Linux Application Gateway (e.g., Raspberry Pi CM4, NXP i.MX8):\n\u2022 Specs: 1.2\u20131.8 GHz Quad-Core 64-bit ARM Cortex-A53/A72, 1\u20138 GB LPDDR4, 16\u201364 GB eMMC Flash.\n\u2022 Execution Model: Full Linux kernel (Debian/Yocto) with systemd, Docker container engine, Python, and local SQLite/InfluxDB edge caching. Consumes 2 to 10 Watts of power (requires grid or large solar power).",
          "code": "// FreeRTOS Task Creation on 32-bit MCU (Deterministic Task Slicing)\nvoid app_main(void) {\n    // Task 1: High priority (Priority 5) for time-critical sensor sampling\n    xTaskCreatePinnedToCore(sensor_sample_task, \"SensorTask\", 4096, NULL, 5, NULL, 1);\n    \n    // Task 2: Low priority (Priority 1) for network communication\n    xTaskCreatePinnedToCore(mqtt_telemetry_task, \"NetworkTask\", 8192, NULL, 1, NULL, 0);\n}"
        },
        {
          "heading": "5. On-Board and Industrial Serial Busses: UART, I2C, SPI, and RS-485",
          "content": "Once the analog signal is digitized by a sensor chip, how does it travel to the microcontroller or gateway? Different buses are optimized for different physical distances and speeds:\n\n\u2022 UART (Universal Asynchronous Receiver-Transmitter):\nPoint-to-point communication between two chips using 2 wires: Transmit (TX) and Receive (RX). Asynchronous means there is no shared clock wire; both chips must agree in advance on the exact Baud Rate (e.g., 115200 bits/sec). Used for debugging logs and connecting cellular/GPS modems (AT commands).\n\n\u2022 I2C (Inter-Integrated Circuit):\nSynchronous, multi-device board-level bus requiring only 2 wires: Serial Data (SDA) and Serial Clock (SCL). Up to 127 sensor chips can share the exact same two wires, each identified by a unique 7-bit hardware address (e.g., 0x48 for a temperature sensor, 0x68 for an accelerometer). Operates via open-drain lines with pull-up resistors to 3.3V. Speed: 100 kHz (Standard) to 400 kHz (Fast Mode). Maximum distance: ~30 cm.\n\n\u2022 SPI (Serial Peripheral Interface):\nSynchronous, high-speed, full-duplex 4-wire bus: Master Out Slave In (MOSI), Master In Slave Out (MISO), Serial Clock (SCK), and Chip Select (CS). Provides massive throughput (10 MHz to 50 MHz), making it ideal for reading high-frequency IMU sensors, SD cards, and driving TFT displays. Maximum distance: ~20 cm.\n\n\u2022 RS-485 (Industrial Differential Bus):\nBoard-level buses (I2C/SPI) are single-ended (measured relative to ground) and cannot survive an industrial plant where 480V motors and arc welders induce large voltage spikes.\nRS-485 solves this using Differential Signaling over a twisted wire pair (Wire A and Wire B). The receiver measures the voltage difference (Va - Vb). If electromagnetic interference (EMI) strikes the cable, it couples equally into both wires (+2.0V on Wire A and +2.0V on Wire B). The differential receiver calculates (Va + 2.0V) - (Vb + 2.0V) = Va - Vb: the noise cancels out completely! RS-485 reliably transmits industrial Modbus RTU telemetry over distances up to 1,200 meters (4,000 feet).",
          "formula": "Differential Common-Mode Noise Cancellation: V_diff = (V_A + V_noise) - (V_B + V_noise) = V_A - V_B"
        },
        {
          "heading": "6. The Network Protocol Leap: Why HTTP Fails on Constrained Edge Devices",
          "content": "Web developers frequently attempt to connect IoT devices using familiar REST APIs over HTTP/1.1 POST requests. In an industrial or battery-powered IoT deployment, this architecture is disastrous:\n\n1. TCP Connection Overhead:\nHTTP is a request-response protocol requiring an underlying TCP connection. If the device sleeps to conserve power, waking up requires a 3-way TCP handshake (SYN, SYN-ACK, ACK), followed by TLS cryptographic negotiation (multiple round-trips transferring several kilobytes of server certificates), and finally the HTTP payload.\n\n2. ASCII Header Waste:\nAn HTTP POST request includes verbose human-readable ASCII headers:\nPOST /api/v1/telemetry HTTP/1.1\\r\\n\nHost: api.enterprise-iot.com\\r\\n\nUser-Agent: Mozilla/5.0...\\r\\n\nContent-Type: application/json\\r\\n\nContent-Length: 28\\r\\n\nAuthorization: Bearer eyJhbGciOi... (500+ bytes)\\r\\n\\r\\n\n{\"temp\": 24.5, \"hum\": 60.2}\n\nThe actual measurement is 28 bytes. The envelope is over 700 bytes! Over a 100,000-device fleet reporting every 60 seconds on cellular NB-IoT, this unnecessary header overhead costs hundreds of thousands of dollars in cellular data overages and depletes battery capacity within months.\n\n3. The IoT Solution: MQTT (Message Queuing Telemetry Transport):\nDesigned specifically by Andy Stanford-Clark and Arlen Nipper for oil pipelines over high-latency, expensive satellite links. \n\u2022 Architecture: Publish/Subscribe mediated by a central Broker.\n\u2022 Fixed Header: Only 2 bytes!\n\u2022 Connection: Persistent TCP session with lightweight PINGREQ/PINGRESP keep-alives (2 bytes).\n\u2022 Push Model: A sensor publishes once; thousands of enterprise subscribers receive the telemetry instantly without polling.",
          "code": "# Comparison: Network Wire Footprint per Telemetry Reading\n# HTTP/1.1 POST JSON Frame: ~740 Bytes on the wire\n# MQTT v3.1.1 Binary Frame:  ~32 Bytes on the wire (95.7% bandwidth reduction!)\n\n# MQTT 2-Byte Fixed Header Layout:\n# Byte 1: [ Packet Type (4 bits: 0011=PUBLISH) | DUP (1 bit) | QoS (2 bits) | RETAIN (1 bit) ]\n# Byte 2: [ Remaining Length (Variable Byte Integer, 1-4 bytes) ]"
        }
      ],
      "caseStudy": {
        "title": "Municipal Smart Water Metering: 15-Year Battery Life Architecture",
        "scenario": "A European metropolitan water utility needed to monitor 250,000 domestic water meters located in subterranean concrete basements without mains electrical power. The objective: detect pipe bursts, leaks, and reverse-flow fraud while guaranteeing a 15-year battery lifespan on a single Lithium-Thionyl Chloride (Li-SOCl2) cell.",
        "problem": "An early prototype attempted using an 8-bit microcontroller transmitting an HTTP/JSON packet over GPRS cellular every hour. The modem took 25 seconds to register on the cellular tower, drawing 300 mA. The battery depleted in 14 months, threatening project bankruptcy due to battery replacement labor costs ($120 per truck roll).",
        "architecture": "1. Sensor: Pulse-counter magnetic reed switch measuring water meter impeller rotations (zero quiescent power).\n2. Compute: Ultra-low power 32-bit ARM Cortex-M0+ microcontroller running bare-metal firmware.\n3. Power Duty-Cycling: Microcontroller stays in Deep Sleep (quiescent current: 1.8 microamperes). The magnetic pulse triggers a hardware interrupt that increments an internal counter and returns to sleep in 1.2 milliseconds.\n4. Transmission: Once every 24 hours, the device awakens, powers on an NB-IoT cellular modem, performs an eDRX/PSM handshake, and transmits an 11-byte packed binary payload over UDP/CoAP.\n5. Ingestion: Telco NB-IoT Base Station -> CoAP-to-MQTT Bridge -> Enterprise EMQX Broker -> InfluxDB.",
        "outcome": "Average daily current consumption dropped from 3.12 mA to 14.8 microamperes. The 3.6V 19Ah battery will last 16.4 years in the field, saving the utility $28M in battery servicing operations."
      },
      "workedExample": {
        "title": "Quantization Error and Temperature Uncertainty Calculation",
        "problem": "An industrial temperature probe produces a linear analog voltage from 0.0V (representing -40.0\u00b0C) to 3.3V (representing +125.0\u00b0C). An engineer must select between a low-cost 10-bit ADC and a 12-bit ADC. Calculate: (a) Voltage resolution per step, (b) Temperature resolution per ADC count, (c) Worst-case quantization uncertainty for both options.",
        "stepByStepSolution": "Step 1: Calculate Total Temperature Span\nSpan = 125.0\u00b0C - (-40.0\u00b0C) = 165.0\u00b0C.\nAnalog Voltage Range = 3.3V.\nSensitivity = 3.3V / 165.0\u00b0C = 0.020 V/\u00b0C (20 mV per degree Celsius).\n\nStep 2: 10-bit ADC Calculations (2^10 = 1024 steps)\n\u2022 Voltage Resolution: V_LSB = 3.3V / (1024 - 1) = 3.3V / 1023 = 0.0032258 V = 3.226 mV/step.\n\u2022 Temperature Resolution: \u0394T = 3.226 mV / 20 mV/\u00b0C = 0.1613\u00b0C per ADC count.\n\u2022 Quantization Uncertainty (\u00b10.5 LSB): Uncertainty = \u00b1(0.1613 / 2) = \u00b10.081\u00b0C.\n\nStep 3: 12-bit ADC Calculations (2^12 = 4096 steps)\n\u2022 Voltage Resolution: V_LSB = 3.3V / (4096 - 1) = 3.3V / 4095 = 0.0008058 V = 0.806 mV/step.\n\u2022 Temperature Resolution: \u0394T = 0.806 mV / 20 mV/\u00b0C = 0.0403\u00b0C per ADC count.\n\u2022 Quantization Uncertainty (\u00b10.5 LSB): Uncertainty = \u00b1(0.0403 / 2) = \u00b10.020\u00b0C.\n\nStep 4: Pedagogical Conclusion\nIf the industrial customer's Service Level Agreement (SLA) requires detecting thermal anomalies of 0.1\u00b0C or smaller, the 10-bit ADC fails compliance because its quantization uncertainty (\u00b10.081\u00b0C) plus analog sensor thermal drift exceeds the tolerance limit. The 12-bit ADC is mandatory.",
        "conclusion": "The 12-bit ADC provides 4x finer temperature discrimination (0.040\u00b0C vs 0.161\u00b0C), ensuring compliance with industrial precision standards."
      }
    },
    "teacherNotes": {
      "eli5": "Think of an ADC like a graduated measuring cylinder. An 8-bit ADC has only 256 measurement lines marked on the glass\u2014if the water level is between two lines, you have to guess. A 16-bit ADC has 65,536 micro-etched lines, allowing you to measure the exact drop. I2C is like whispering to a colleague sitting next to you at a dinner table. RS-485 is like shouting through plastic cups connected by a tight string across a deafening factory floor. HTTP is mailing a letter inside three heavy wooden crates with certified stamps; MQTT is tuning into an open walkie-talkie channel.",
      "icebreaker": "Hold up a plain mechanical coin or a glass of water. Ask the cohort: 'Can software touch this directly? How does an operating system running in AWS or Azure know whether this room is cold, vibrating, or on fire?' Let the trainees debate until they realize that without transducers, silicon computers are completely blind, deaf, and mute.",
      "liveDemo": "Open the interactive Signal-to-Cloud Simulator tab on the classroom projector. Move the temperature slider to 65.0\u00b0C. Switch the ADC dropdown from 16-bit down to 8-bit. Point out how the digital register jumps in coarse chunks and how the quantization error shoots up. Then switch the bus from I2C to RS-485 to show how the frame syntax changes.",
      "whiteboard": "DRAW THIS STEP-BY-STEP ON THE CHALKBOARD:\n\n[ Physical Phenomenon ] (Heat / Pressure / Vibration)\n         |\n         v\n[ Transducer Circuit ]  (NTC Thermistor + Resistor Divider) -> Continuous Voltage (e.g. 2.145V)\n         |\n         v\n[ ADC Converter ]       (Slices 3.3V into 2^N discrete bins) -> Binary Register (0x028A = 650)\n         |\n         v\n[ Microcontroller MCU ] (FreeRTOS Task: Formats data & checks deadband)\n         |\n         +-----> On-Board: [ I2C / SPI Bus ] (Chip-to-chip, <30cm)\n         |\n         +-----> Industrial: [ RS-485 / Modbus ] (Differential balanced pair, <1200m)\n         |\n         v\n[ Edge Gateway / Cellular Modem ] -> [ MQTT 2-Byte Frame ] -> Internet -> [ Cloud Broker / InfluxDB ]",
      "traps": [
        "The Floating Input Pin Trap: Leaving an unused MCU GPIO pin unconfigured or floating without an internal pull-up/pull-down resistor. Ambient electromagnetic noise causes the pin to oscillate rapidly between 0 and 1, triggering phantom hardware interrupts and draining battery life.",
        "The Blocking Delay Trap: Writing 'delay(5000)' or 'time.sleep(5)' inside an embedded loop. This halts the CPU instruction pipeline, causing the microcontroller to miss high-frequency sensor interrupts and hardware watchdog timers.",
        "The Web Developer Memory Trap: Using 'malloc()' or dynamic heap memory allocations inside C/C++ embedded firmware. In microcontrollers with only a few kilobytes of RAM, repeated allocations cause heap fragmentation until memory allocation fails and the chip hard-faults.",
        "The Ground Loop Trap: Connecting the grounds of two industrial machines located 500 meters apart using a single-ended wire. The potential difference between their earth grounds creates a high-current ground loop that fries the microcontroller."
      ],
      "faqs": [
        {
          "q": "Why can't we simply run standard Python or Node.js on an 8-bit Arduino?",
          "a": "A typical Python or Node.js runtime requires at least 16MB to 64MB of RAM just to initialize its virtual machine, garbage collector, and object memory model. An 8-bit ATmega328P microcontroller has only 2,048 bytes (2 KB) of RAM! Embedded devices require compiled, memory-optimized C, C++, or Rust that compiles directly down to bare-metal machine instructions."
        },
        {
          "q": "What is the difference between a Sensor and an Actuator?",
          "a": "A sensor is an input device that converts a physical phenomenon into an electrical signal (e.g., a thermocouple sensing heat). An actuator is an output device that converts an electrical command into physical action (e.g., a solenoid opening a valve, a relay powering a heating element, or a stepper motor moving a robotic arm)."
        },
        {
          "q": "Why does RS-485 require 120-ohm terminating resistors at both ends of the cable?",
          "a": "Electrical signals travel along copper wires at approximately two-thirds the speed of light. When the high-speed electrical wave hits the un-terminated open end of a long wire, the impedance mismatch causes the electrical wave to reflect backward\u2014like an ocean wave bouncing off a concrete seawall. The reflected wave collides with incoming data bits, corrupting the packet. A 120-ohm resistor matching the characteristic impedance of the twisted-pair cable absorbs the wave energy with zero reflection."
        },
        {
          "q": "Why does I2C need pull-up resistors on both SDA and SCL lines?",
          "a": "I2C uses open-drain (or open-collector) drivers. Devices on the bus can only actively pull the line LOW to ground; they can never actively drive it HIGH. The pull-up resistors passively pull the voltage back up to 3.3V when no device is pulling it down. This prevents electrical short circuits if two devices attempt to transmit at the same time."
        },
        {
          "q": "Can software filtering eliminate ADC quantization error?",
          "a": "No. Quantization error is fundamentally introduced at the moment of analog-to-digital conversion because continuous real numbers are rounded to discrete integers. While oversampling and averaging (decimation) can improve effective resolution in the presence of white noise, it cannot recover information that fell below the physical noise floor of the ADC."
        },
        {
          "q": "Why is MQTT preferred over HTTP for battery-powered IoT devices?",
          "a": "MQTT establishes a persistent TCP connection with a tiny 2-byte header, whereas HTTP requires renegotiating TCP handshakes and transmitting 500 to 1,000 bytes of ASCII headers for every reading. Furthermore, MQTT is push-based (the broker notifies subscribers immediately), whereas HTTP requires clients to poll constantly, draining battery life and saturating network bandwidth."
        }
      ]
    },
    "slides": [
      {
        "title": "Module 0: The Physical-to-Digital Leap",
        "bullets": [
          "The physical world is continuous and analog; microcontrollers are discrete binary computers.",
          "Transducers convert heat, strain, and light into continuous voltages (0.0V - 3.3V).",
          "Analog-to-Digital Converters (ADCs) slice continuous voltage into 2^N discrete integer bins.",
          "Every digital sensor reading carries an unavoidable quantization uncertainty of \u00b10.5 LSB."
        ],
        "codeOrDiagram": "ADC Formula: V_in = (ADC_Count / (2^N - 1)) * V_ref\n\nBit Resolution Comparison:\n\u2022 10-bit ADC (Arduino): 1,024 steps -> 3.22 mV / step\n\u2022 12-bit ADC (ESP32/STM32): 4,096 steps -> 0.80 mV / step\n\u2022 16-bit ADC (Industrial): 65,536 steps -> 0.05 mV / step",
        "speakerNotes": "Welcome the trainees. Start with the core premise: software cannot touch the physical world without transducers and ADCs. Ask the class: 'What happens if a sensor voltage changes by 1 millivolt on a 10-bit ADC?' Emphasize that the ADC will completely miss it due to quantization."
      },
      {
        "title": "Embedded Compute Tiers: Choosing the Silicon Brain",
        "bullets": [
          "8-bit Bare-Metal: 16 MHz, 2 KB RAM. Super-loop + ISRs. No OS. Zero dynamic memory allocation (malloc).",
          "32-bit MCU with RTOS: 240 MHz, 512 KB RAM. FreeRTOS preemptive priority scheduler (microsecond determinism).",
          "Embedded Linux Gateway: 1.5 GHz Quad-Core, 2 GB RAM. Yocto/Debian, Docker containers, SQLite local cache.",
          "Engineering Trade-off: Deterministic response time vs compute power vs battery lifetime."
        ],
        "codeOrDiagram": "Compute Hierarchy Matrix:\nTier 1: Sensors -> Transducers (Analog 0-3.3V)\nTier 2: Edge MCU -> FreeRTOS / Bare-Metal C (Sampling at 10 kHz)\nTier 3: Edge Gateway -> Linux / Python / Docker (Protocol Translation & Buffer)\nTier 4: Cloud / Enterprise -> Kafka / InfluxDB / Grafana (Global Analytics)",
        "speakerNotes": "Make sure software engineers understand why we can't just run Node.js or Python on an 8-bit sensor node. Contrast the 2 KB RAM of an ATmega328P with the megabytes consumed by a single webpage. Explain how FreeRTOS priority preemption guarantees hard real-time safety."
      },
      {
        "title": "On-Board Serial Busses: UART, I2C, and SPI",
        "bullets": [
          "UART: 2 wires (TX/RX), point-to-point, asynchronous (requires synchronized baud rates).",
          "I2C: 2 wires (SDA/SCL), synchronous, multi-drop master/slave via 7-bit hardware addresses (<30 cm).",
          "SPI: 4 wires (MOSI/MISO/SCK/CS), synchronous, full-duplex, high-speed up to 50 MHz (<20 cm).",
          "Board-level buses are unshielded single-ended signals vulnerable to electromagnetic interference."
        ],
        "codeOrDiagram": "I2C Bus Architecture:\n     3.3V --[R_pullup]--+--[R_pullup]--+\n                        |              |\n       MCU (Master)     | SDA (Data)   | SCL (Clock)\n       [SDA] -----------+--------------+-----------> [SDA] Sensor 1 (0x48)\n       [SCL] --------------------------+-----------> [SCL] Sensor 2 (0x68)",
        "speakerNotes": "Draw the I2C pull-up circuit on the whiteboard. Explain open-drain logic: devices can only pull LOW, never push HIGH. This prevents dead shorts if two chips transmit simultaneously."
      },
      {
        "title": "Industrial Signaling: RS-485 & Differential Cancellation",
        "bullets": [
          "Single-ended signals measure voltage relative to ground; noisy factory motors corrupt ground planes.",
          "RS-485 measures differential voltage between balanced twisted wires: V_diff = Va - Vb.",
          "Common-mode electromagnetic noise spikes both wires equally and cancels out mathematically.",
          "Enables reliable Modbus industrial communication over 1,200 meters (4,000 feet)."
        ],
        "codeOrDiagram": "Differential Noise Cancellation:\nSignal on Wire A = +2.5V | Signal on Wire B = -2.5V (Delta = +5.0V)\nFactory Noise Spike: +15.0V induced on BOTH wires\n\nReceiver Calculation:\nV_rx = (Va + 15V) - (Vb + 15V) = Va - Vb = +5.0V (Noise is 100% CANCELLED!)",
        "speakerNotes": "Use the shouting-through-plastic-cups analogy. Emphasize that in factory automation, single-ended USB or I2C cables will fail immediately due to Variable Frequency Drives (VFDs) and arc welders."
      },
      {
        "title": "The Network Protocol Reality: HTTP vs MQTT",
        "bullets": [
          "HTTP/1.1 POST: Synchronous request-response, heavy ASCII headers (>700 bytes per reading).",
          "MQTT: Asynchronous Publish/Subscribe mediated by a broker, 2-byte fixed binary header.",
          "Keep-Alives: Persistent TCP session maintained by 2-byte PINGREQ/PINGRESP packets.",
          "Payload Efficiency: MQTT achieves 95%+ bandwidth reduction compared to REST JSON over cellular."
        ],
        "codeOrDiagram": "Wire Footprint Comparison:\nHTTP/1.1 POST:\n[TCP Handshake (3 pkts)] + [TLS Setup (5 pkts)] + [740B HTTP Headers] + [28B Payload]\n\nMQTT v3.1.1:\n[Persistent Session] + [2B Fixed Header] + [Topic String] + [28B Payload] = 32 Bytes!",
        "speakerNotes": "Walk through the cellular cost equation. Show trainees how sending HTTP POST requests from 100,000 smart water meters can cost over $500,000 per year in cellular data overages, while MQTT binary costs less than $25,000."
      }
    ],
    "lab": {
      "title": "Signal Path & Protocol Wire Footprint Benchmark",
      "overview": "In this hands-on lab, trainees trace the complete signal journey from continuous voltage generation and ADC quantization up to comparing wire overhead between HTTP and MQTT.",
      "topology": "[ Synthetic Sensor ] ---> [ ADC Quantizer ] ---> [ Frame Formatter (I2C/SPI/RS485) ]\n                                                            |\n                                                            v\n                                            [ Protocol Benchmark Engine ]\n                                                \u251c\u2500\u2500 HTTP/1.1 REST JSON (740B)\n                                                \u2514\u2500\u2500 MQTT v3.1.1 Binary (32B)",
      "virtualSteps": [
        "Navigate to the project root directory in your terminal: cd iot-teacher-companion",
        "Run the foundational lab script: python3 labs/module0_signal_to_cloud.py",
        "Observe the ADC bit resolution quantization error printout across 8, 10, 12, and 16 bits.",
        "Inspect the raw serial bus frame formats generated for I2C, SPI, and Modbus RS-485.",
        "Analyze the wire footprint comparison table showing bandwidth and cellular cost savings."
      ],
      "physicalSteps": [
        "Connect an ESP32 or STM32 development board to your computer via USB.",
        "Wire an analog potentiometer or thermistor between GND, 3.3V, and GPIO Pin 34 (ADC1_CH6).",
        "Flash the MicroPython or Arduino firmware to sample the ADC at 10 Hz.",
        "Connect a 16-channel USB Logic Analyzer to the I2C bus pins (GPIO 21 SDA, GPIO 22 SCL).",
        "Open PulseView / Sigrok and decode the I2C START, ADDRESS, ACK, and DATA packets."
      ],
      "verifyCommand": "python3 labs/module0_signal_to_cloud.py",
      "emergencyTable": [
        {
          "symptom": "ADC readings oscillate wildly by \u00b150 counts while sensor is steady",
          "cause": "Analog input pin is picking up 50/60Hz AC electromagnetic noise from nearby power supplies or breadboard parasitics.",
          "diagnosis": "Check if a 0.1\u03bcF ceramic decoupling capacitor is placed between the ADC pin and GND.",
          "quickFixCmd": "python3 -c \"print('Place a 100nF ceramic capacitor across ADC and GND to filter high-frequency noise')\""
        },
        {
          "symptom": "I2C bus scanner reports 'No devices found' (0 devices at all addresses)",
          "cause": "Missing pull-up resistors on SDA and SCL lines; lines remain permanently pulled LOW.",
          "diagnosis": "Measure voltage on SDA and SCL with a multimeter; if 0V, pull-ups are absent.",
          "quickFixCmd": "python3 -c \"print('Connect 4.7k\u03a9 pull-up resistors from SDA to 3.3V and SCL to 3.3V')\""
        },
        {
          "symptom": "RS-485 Modbus returns CRC error or corrupted garbage bytes",
          "cause": "Polarity inversion of Wire A and Wire B, or missing 120-ohm termination resistor causing line reflections.",
          "diagnosis": "Swap Wire A and Wire B on the terminal block.",
          "quickFixCmd": "python3 -c \"print('Swap RS-485 A/B wires and ensure 120\u03a9 resistor is installed between A and B at cable ends')\""
        },
        {
          "symptom": "HTTP POST requests fail with socket timeout on cellular modem",
          "cause": "Cellular network latency exceeded default 2-second timeout during base station handover.",
          "diagnosis": "Check AT+CSQ signal strength and extend socket timeout to 15 seconds.",
          "quickFixCmd": "python3 -c \"print('Extend modem socket timeout to 15000ms and verify APN credentials')\""
        }
      ]
    },
    "exam": [
      {
        "q": "An engineer connects an analog pressure transducer (0.0V to 3.3V representing 0 to 100 bar) to an 8-bit ADC. What is the minimum pressure change that this system can physically detect?",
        "options": [
          "0.10 bar",
          "0.39 bar",
          "1.00 bar",
          "0.025 bar"
        ],
        "correctIndex": 1,
        "explanation": "An 8-bit ADC provides 2^8 - 1 = 255 discrete quantization steps. Across a span of 100 bar, the resolution per step is 100 bar / 255 = 0.392 bar. Any pressure change smaller than 0.39 bar will be swallowed by quantization uncertainty and cannot be detected."
      },
      {
        "q": "Why does industrial factory automation almost universally mandate RS-485 differential signaling rather than I2C or SPI for cable runs between machines?",
        "options": [
          "RS-485 transmits data at 10 gigabits per second, far exceeding SPI.",
          "RS-485 measures the voltage difference (Va - Vb) across a twisted pair, allowing common-mode motor electromagnetic noise to cancel out mathematically over long distances.",
          "RS-485 requires no cables and operates via Bluetooth Low Energy.",
          "RS-485 is an open-collector bus that eliminates the need for power supplies."
        ],
        "correctIndex": 1,
        "explanation": "RS-485 uses balanced differential signaling. When electromagnetic interference from high-power industrial motors or welders strikes the cable, it couples equally into both Wire A and Wire B. The differential receiver computes Va - Vb, causing common-mode noise to cancel out completely over cables up to 1,200 meters long."
      },
      {
        "q": "What is the primary technical reason why using 'malloc()' and 'free()' is strictly forbidden or heavily discouraged in mission-critical bare-metal embedded C firmware?",
        "options": [
          "Dynamic memory allocation requires a constant internet connection to the cloud.",
          "Repeated allocation and deallocation of variable-sized memory blocks causes heap fragmentation, leading to catastrophic allocation failure and microcontroller reboot in systems with only a few kilobytes of RAM.",
          "C compilers for microcontrollers do not support pointer arithmetic.",
          "Microcontrollers can only store data in read-only Flash memory."
        ],
        "correctIndex": 1,
        "explanation": "In deeply constrained microcontrollers with 2 KB to 32 KB of RAM, heap memory quickly fragments into non-contiguous slices. Eventually, a 'malloc()' request fails even if total free bytes appear sufficient, triggering a hard fault or watchdog reset in unmanned equipment."
      },
      {
        "q": "A smart parking sensor fleet of 50,000 devices transmits telemetry once every 60 seconds over cellular NB-IoT. Why does switching from HTTP/1.1 REST JSON to MQTT binary result in massive OpEx savings?",
        "options": [
          "HTTP is banned by telecommunication regulatory bodies.",
          "HTTP transmits over 700 bytes of ASCII headers (Host, User-Agent, Content-Type) per transaction, whereas MQTT maintains a persistent session with a 2-byte fixed header, slashing cellular data consumption by over 90%.",
          "MQTT encrypts data using quantum-resistant algorithms that compress files by 99%.",
          "HTTP requires two SIM cards per device."
        ],
        "correctIndex": 1,
        "explanation": "HTTP requires renegotiating TCP handshakes and sending hundreds of bytes of human-readable ASCII headers for each request, even when the payload is just 20 bytes. MQTT maintains a persistent TCP session with a 2-byte fixed header, drastically reducing cellular data tariffs and battery drain."
      }
    ]
  },
  {
    "id": 1,
    "title": "Reference Architectures, Stakeholder Economics & Monetization Models",
    "duration": "3 Hours (Architectural & Economic Grounding)",
    "badge": "Ecosystem & Economics",
    "objective": "Master international standard IoT reference architectures (ITU-T Y.2060, ISO/IEC 30141, oneM2M, TM Forum ODA), deconstruct multi-tier stakeholder value chains, and build comprehensive 5-year Total Cost of Ownership (TCO) financial models balancing CapEx, OpEx, and SLA-backed monetization models.",
    "lecture": {
      "title": "Ecosystem Architecture and IoT Economics: From Standards to Balance Sheets",
      "subtitle": "Navigating International Standards, Multi-Tier Value Chains, Fleet TCO Modeling, and As-A-Service Monetization",
      "sections": [
        {
          "heading": "1. Why Standardization Matters: Breaking the IoT M2M Silo Trap",
          "content": "During the first decade of Machine-to-Machine (M2M) communications (2000\u20132012), enterprises deployed bespoke, vertical silos. A smart meter solution used proprietary radio protocols connecting to proprietary vendor servers; a streetlighting solution did the same. If the vendor went out of business or discontinued hardware, the entire municipal infrastructure was stranded.\n\nTo prevent vendor lock-in and enable cross-industry interoperability, global standards bodies developed formal reference frameworks:\n\u2022 ITU-T Y.2060: Defines the fundamental 4-layer IoT reference architecture.\n\u2022 ISO/IEC 30141: Establishes the International Standard for IoT Architecture, emphasizing 'Trustworthiness' (Security, Privacy, Safety, Reliability, and Resilience).\n\u2022 oneM2M: Standardizes a Common Service Layer (CSE) sitting between application software and underlying network hardware.\n\u2022 TM Forum Open Digital Architecture (ODA): Defines cloud-native modular components and standardized Open APIs for telecommunications service providers managing massive IoT estates.",
          "formula": "Interoperability Index = Standardized API Endpoints / Total Proprietary Interfaces"
        },
        {
          "heading": "2. Deconstructing the International Standards: ITU-T Y.2060 and ISO/IEC 30141",
          "content": "The International Telecommunication Union (ITU-T) Recommendation Y.2060 establishes four core architectural planes:\n\n1. Device Layer:\nEncompasses physical equipment that senses, actuates, and interacts with the physical world. Includes sensory equipment (transducers, ADCs), actuators (relays, valves), and Gateway Devices that perform protocol translation and local data aggregation.\n\n2. Network Layer:\nProvides transport capabilities (routing, switching, cellular 4G/5G, LPWAN, satellite) and networking control capabilities (resource allocation, mobility management, and Quality of Service QoS enforcement).\n\n3. Service Support and Application Support Layer:\nThe middleware engine. Provides common capabilities required by multiple business verticals: device management, remote firmware updating (FOTA), authentication, session management, and data virtualization.\n\n4. Application Layer:\nThe enterprise business application consumed by humans or ERP systems (e.g., smart agriculture irrigation consoles, fleet tracking maps, predictive maintenance dashboards).\n\nISO/IEC 30141 expands on this by formalizing the 'Physical Entity / Virtual Entity' duality (the foundation of Digital Twins) and enforcing the Trustworthiness Framework across all planes.",
          "code": "# oneM2M Resource Tree Hierarchy (Common Services Entity - CSE)\n# Standardized RESTful resource representation\n/cseBase\n   \u251c\u2500\u2500 /AE_SmartLighting_01 (Application Entity)\n   \u2502     \u251c\u2500\u2500 /cnt_ambientLight (Container)\n   \u2502     \u2502     \u251c\u2500\u2500 /cin_sample_01 (Content Instance: {\"lux\": 420})\n   \u2502     \u2502     \u2514\u2500\u2500 /cin_sample_02 (Content Instance: {\"lux\": 380})\n   \u2502     \u2514\u2500\u2500 /sub_luminanceAlert (Subscription -> Webhook notification)\n   \u2514\u2500\u2500 /AE_PowerMeter_02"
        },
        {
          "heading": "3. The Multi-Tier Stakeholder Value Chain",
          "content": "An enterprise IoT deployment involves at least five distinct economic entities, each extracting margin across the lifecycle:\n\n1. Silicon & Device OEMs: Design microcontrollers, sensor modules, and certified enclosures. Profit model: High-volume hardware margin ($5 to $50 per unit). Vulnerability: Hardware commoditization and component supply chain shocks.\n2. Telecom Network Operators (Telcos): Provide cellular connectivity (NB-IoT, LTE-M, 5G), private APNs, and SIM management platforms (Cisco Jasper, Ericsson DCP). Profit model: Monthly recurring SIM subscription ($0.20 to $2.00/SIM/month).\n3. Cloud Hyperscalers (AWS, Azure, Google Cloud): Provide managed IoT Core ingestion, time-series storage, stream compute, and ML inference. Profit model: Metered consumption (billed per million MQTT messages, compute seconds, and gigabytes stored).\n4. System Integrators (SIs): Design, architect, install, and commission the end-to-end solution. Profit model: Professional services consulting fees, hardware installation, and annual maintenance contracts (AMCs).\n5. Enterprise End-Users: Utilities, manufacturing plants, logistics fleets. Objective: Operational cost reduction, asset uptime guarantees, or new recurring revenue streams.",
          "formula": "Total Ecosystem Value = Hardware Margin + Telco Connectivity + Cloud Compute + SI Services + Business Value Realized"
        },
        {
          "heading": "4. Total Cost of Ownership (TCO): CapEx vs. OpEx Deep Dive",
          "content": "The single most common cause of commercial IoT failure is the 'Hidden OpEx Iceberg'. Naive business cases focus entirely on Capital Expenditure (CapEx) while ignoring operational costs that compound annually:\n\nCapital Expenditure (CapEx):\n\u2022 Hardware BOM (Microcontroller, radio modem, sensor array, battery, PCB, IP67 enclosure).\n\u2022 Tooling & NRE (Injection molding tooling, PCB pick-and-place setup).\n\u2022 Regulatory Certifications (FCC Part 15, CE RED, PTCRB, cellular carrier lab approvals: $30,000 to $100,000 per SKU).\n\u2022 Gateway Infrastructure: For private networks (LoRaWAN / Wi-SUN), purchasing and mounting outdoor gateway towers.\n\nOperational Expenditure (OpEx):\n\u2022 Connectivity SIM Tariffs: Monthly data fees paid to the cellular carrier.\n\u2022 Cloud Ingestion & Compute: AWS IoT Core charges $1.00 per million messages; Kafka, InfluxDB, and cold storage add up.\n\u2022 Battery Servicing Labor (Truck Rolls): If a sensor battery depletes prematurely in the field, dispatching a certified technician in a service van costs $100 to $250 per visit\u2014easily dwarfing the initial $30 cost of the device!\n\u2022 Security Patching & Lifecycle Operations: Managing TLS certificate rotations, vulnerability patching, and device replacements.",
          "formula": "5-Year TCO = CapEx_Hardware + CapEx_Install + \u2211_{y=1}^5 [ OpEx_Connectivity(y) + OpEx_Cloud(y) + OpEx_Maintenance(y) ]"
        },
        {
          "heading": "5. Enterprise Monetization Models: Moving Beyond Hardware Sales",
          "content": "Selling standalone IoT hardware creates a volatile, one-time revenue cycle. Modern IoT solution architects design recurring monetization engines:\n\n1. Hardware + SaaS Telemetry Subscription:\nThe device is sold at cost or a slight markup ($100), paired with a mandatory software license ($5 to $15/month) providing real-time dashboards, historical exports, and SMS/email alerts.\n\n2. Consumable Replenishment-as-a-Service:\nIndustrial water filtration units or chemical dispensers monitor their own filter life and fluid levels, automatically dispatching replacement cartridges before the customer runs out.\n\n3. Outcome-Based Servitization (Power-by-the-Hour):\nPioneered by Rolls-Royce with commercial jet engines and now standard in industrial air compressors and HVAC chillers. The customer does not buy the compressor; they pay per cubic meter of compressed air delivered at a specified pressure. The IoT telemetry monitors vibration, temperature, and power factor to prevent downtime, because if the compressor halts, revenue immediately drops to zero.\n\n4. Service Level Agreements (SLAs) & Financial Penalties:\nEnterprise contracts enforce strict uptime commitments:\n\u2022 99.9% Uptime ('Three Nines'): Maximum allowable downtime = 8.76 hours per year.\n\u2022 99.99% Uptime ('Four Nines'): Maximum allowable downtime = 52.6 minutes per year.\nFailure to deliver SLA metrics incurs contractual financial clawbacks.",
          "code": "# SLA Uptime & Availability Calculation\n# Total seconds in a standard 365-day operational year: 31,536,000 seconds\ndef calculate_sla_penalties(downtime_minutes, sla_target_pct, penalty_rate_per_min):\n    total_minutes_year = 525600.0\n    actual_uptime_pct = ((total_minutes_year - downtime_minutes) / total_minutes_year) * 100.0\n    \n    allowed_downtime_minutes = total_minutes_year * (1.0 - (sla_target_pct / 100.0))\n    excess_downtime = max(0.0, downtime_minutes - allowed_downtime_minutes)\n    penalty_due = excess_downtime * penalty_rate_per_min\n    \n    return actual_uptime_pct, penalty_due"
        }
      ],
      "caseStudy": {
        "title": "Municipal Smart Streetlighting: 100,000 Luminaire Fleet Deployment",
        "scenario": "A major metropolis launched a smart lighting initiative to replace 100,000 legacy high-pressure sodium streetlights with connected LED luminaires featuring photocells, energy meters, and remote dimming controls.",
        "problem": "Two competing architectural proposals were presented to city council: Proposal A proposed Cellular NB-IoT with individual SIM cards per streetlight ($0.80/month/SIM). Proposal B proposed Private LoRaWAN with city-owned pole-mounted gateways. The city council needed to evaluate 10-year TCO and prevent vendor lock-in.",
        "architecture": "1. Reference Architecture: oneM2M Common Service Layer to allow third-party sensor integration (environmental air quality sensors mounted on light poles).\n2. Connectivity Evaluation:\n   \u2022 Cellular NB-IoT: CapEx = $0 for gateway infrastructure. OpEx = 100,000 SIMs \u00d7 $0.80/month \u00d7 12 months = $960,000/year ($9.6M over 10 years).\n   \u2022 Private LoRaWAN: CapEx = 80 outdoor carrier-grade LoRaWAN gateways with fiber/cellular backhaul = 80 \u00d7 $1,500 = $120,000. OpEx = $40/month per gateway backhaul = 80 \u00d7 $40 \u00d7 12 = $38,400/year ($384,000 over 10 years).\n3. Software Layer: Open-source ThingsBoard / EMQX enterprise platform integrated with the municipal GIS asset management database.",
        "outcome": "The city selected Private LoRaWAN with oneM2M standards compliance. 10-year connectivity costs were $504,000 compared to $9,600,000 for cellular SIMs\u2014delivering over $9 million in taxpayer savings while reducing municipal carbon emissions by 42% through automated midnight dimming."
      },
      "workedExample": {
        "title": "5-Year Fleet TCO Comparison: Cellular NB-IoT vs Private LoRaWAN",
        "problem": "An enterprise plans to deploy 50,000 smart parking sensors across a metropolitan area for 5 years. Calculate and compare the 5-Year Total Cost of Ownership (TCO) between: Option 1 (Cellular NB-IoT) and Option 2 (Private LoRaWAN).",
        "stepByStepSolution": "Step 1: Define Technical and Financial Parameters\n\u2022 Fleet Size: 50,000 devices.\n\u2022 Lifespan: 5 years (60 months).\n\u2022 Cellular Module Cost: $9.00 per sensor.\n\u2022 LoRaWAN Module Cost: $6.00 per sensor.\n\u2022 Cellular SIM Tariff: $0.75 per device per month.\n\u2022 LoRaWAN Gateway Coverage: 1 gateway covers 2,000 parking spots in an urban grid.\n\u2022 LoRaWAN Gateway Hardware & Installation CapEx: $1,200 per gateway.\n\u2022 Gateway Backhaul Cellular OpEx: $35.00 per gateway per month.\n\nStep 2: Option 1 (Cellular NB-IoT) TCO Calculation\n1. Module Hardware CapEx = 50,000 \u00d7 $9.00 = $450,000.\n2. Gateway Infrastructure CapEx = $0 (Leverages existing public telco towers).\n3. 5-Year Connectivity OpEx = 50,000 devices \u00d7 $0.75/month \u00d7 60 months = $2,250,000.\n4. Total Option 1 5-Year TCO = $450,000 + $2,250,000 = $2,700,000.\n\nStep 3: Option 2 (Private LoRaWAN) TCO Calculation\n1. Module Hardware CapEx = 50,000 \u00d7 $6.00 = $300,000.\n2. Gateways Required = 50,000 / 2,000 = 25 gateways.\n3. Gateway Infrastructure CapEx = 25 gateways \u00d7 $1,200 = $30,000.\n4. Gateway Backhaul OpEx = 25 gateways \u00d7 $35/month \u00d7 60 months = $52,500.\n5. Total Option 2 5-Year TCO = $300,000 + $30,000 + $52,500 = $382,500.\n\nStep 4: Financial Comparison & Net Savings\nNet 5-Year Savings with Private LoRaWAN = $2,700,000 - $382,500 = $2,317,500 (85.8% cost reduction!).",
        "conclusion": "For dense, high-node-count geographic deployments (like smart parking or campuses), private LPWAN delivers massive multi-million-dollar economic advantages over public cellular per-SIM subscription models."
      }
    },
    "teacherNotes": {
      "eli5": "Choosing between Cellular and Private LoRaWAN is like choosing between taking an Uber everywhere versus buying your own fleet of bicycles. If you have 50,000 people traveling across a closed university campus every single day, paying an Uber fee for every single ride will bankrupt you; buying 25 bicycle racks (gateways) has an upfront cost, but daily operations are practically free.",
      "icebreaker": "Show the cohort a $10 IoT sensor. Ask: 'If I give you 50,000 of these sensors for free, could deploying them still bankrupt your company?' Guide them to realize that installation labor, cloud ingress fees, and cellular SIM bills can easily total millions of dollars.",
      "liveDemo": "Open the Fleet TCO Calculator in the Simulator tab. Drag the fleet size slider up to 50,000 devices and change the reporting interval from 60 seconds to 10 seconds. Point out to the students how the 5-year cellular bill rockets from $2.5M to over $6M, while the LoRaWAN curve stays flat.",
      "whiteboard": "DRAW THE ITU-T Y.2060 4-LAYER MODEL VS 5-TIER VALUE CHAIN:\n\n   [ ITU-T Y.2060 Architecture ]            [ Economic Value Chain ]\n+------------------------------------+  ================================\n| 4. Application Layer               |  -> Enterprise Customer / SaaS ($$$)\n|    (Analytics, Dashboards, ERP)    |\n+------------------------------------+  ================================\n| 3. Service & Application Support   |  -> System Integrators / Hyperscalers\n|    (oneM2M, Device Shadow, FOTA)   |     (AWS / Azure / EMQX)\n+------------------------------------+  ================================\n| 2. Network Layer                   |  -> Telecom Operators (Telcos)\n|    (5G, NB-IoT, LoRaWAN, IP Core)  |     (Monthly SIM Tariffs)\n+------------------------------------+  ================================\n| 1. Device Layer                    |  -> Silicon & Device OEMs\n|    (Sensors, Microcontrollers, GW) |     (One-time Hardware Margin)\n+------------------------------------+  ===============================",
      "traps": [
        "The Hardware-Only Revenue Trap: Founding an IoT startup that only sells hardware devices. Hardware margins quickly compress toward zero as Asian ODM manufacturers reverse-engineer the board; without a recurring software/data revenue stream, the company cannot survive.",
        "The Uncapped Cloud Ingress Trap: Setting up devices to publish telemetry every 100 milliseconds directly into AWS IoT Core or Google Pub/Sub without an edge deadband filter. The cloud billing invoice arrives at the end of the month with a $40,000 surprise.",
        "The Proprietary Protocol Silo Trap: Adopting a proprietary wireless protocol from a single niche vendor. When the vendor discontinues the chip line three years later, the enterprise must rip and replace the entire 100,000-device field installation.",
        "The Zero-Truck-Roll Assumption: Building an economic model that assumes zero physical field failures over 10 years. In reality, a 2% annual hardware failure rate across 100,000 devices means 2,000 technician visits per year ($300,000+ OpEx)."
      ],
      "faqs": [
        {
          "q": "What is the primary difference between ITU-T Y.2060 and oneM2M?",
          "a": "ITU-T Y.2060 is a conceptual reference architecture that defines the four abstract planes (Device, Network, Support, Application). oneM2M is a concrete, normative engineering specification that defines exact RESTful protocols, resource trees, and standard APIs for the Common Services Layer (CSE) to guarantee software interoperability across different manufacturers."
        },
        {
          "q": "Why would anyone choose Cellular NB-IoT if Private LoRaWAN is so much cheaper?",
          "a": "LoRaWAN requires the enterprise to deploy, power, maintain, and monitor their own gateway radio towers, which is impractical for geographically dispersed assets (e.g., cross-country freight trains or long-haul shipping containers). Cellular NB-IoT leverages existing nationwide telco cellular towers, providing instant nationwide coverage without installing a single gateway."
        },
        {
          "q": "What does TM Forum Open Digital Architecture (ODA) provide for IoT?",
          "a": "TM Forum ODA provides standardized, cloud-native component blueprints and Open APIs (such as TMF641 Service Ordering and TMF628 Device Management) that allow telecommunication operators to integrate heterogeneous IoT device estates directly into their legacy BSS/OSS billing and customer care engines."
        },
        {
          "q": "How does an 'Outcome-Based' monetization model work in industrial equipment?",
          "a": "Instead of purchasing a $500,000 industrial pump, the customer pays for pumping uptime (e.g., $0.05 per 1,000 gallons pumped). The vendor retains ownership of the physical asset and uses IoT vibration and temperature sensors to perform predictive maintenance before catastrophic failure occurs, maximizing asset utilization for both parties."
        },
        {
          "q": "What is the difference between CapEx and OpEx in IoT financial modeling?",
          "a": "CapEx (Capital Expenditure) is upfront money spent purchasing fixed assets: sensor hardware, tooling molds, lab radio certifications, and gateways. OpEx (Operational Expenditure) is ongoing operational money spent keeping the system alive: monthly cellular SIM tariffs, cloud ingress fees, software maintenance, and technician dispatch costs."
        },
        {
          "q": "What is an SLA uptime penalty and why must IoT architects care?",
          "a": "An SLA (Service Level Agreement) contractually binds the IoT solution provider to maintain a specified availability percentage (e.g., 99.9% uptime). If cloud servers crash or communication fails beyond the allowed threshold, the provider must pay financial penalties or refund service fees to enterprise clients."
        }
      ]
    },
    "slides": [
      {
        "title": "Module 1: Standardization & Architectural Frameworks",
        "bullets": [
          "Early M2M was plagued by proprietary vertical silos that caused vendor lock-in.",
          "ITU-T Y.2060 standardizes the 4 foundational layers: Device, Network, Support, Application.",
          "ISO/IEC 30141 formalizes IoT Trustworthiness: Security, Privacy, Safety, and Resilience.",
          "oneM2M specifies a standardized Common Services Layer (CSE) bridging devices to applications."
        ],
        "codeOrDiagram": "ITU-T Y.2060 Architectural Layers:\n[4. Application Layer]           -> Smart Grids, Fleet Logistics, Agriculture\n[3. Service & Support Layer]     -> Device Management, Digital Shadows, FOTA\n[2. Network Layer]               -> Cellular 4G/5G, LoRaWAN, Satellite, IP Core\n[1. Device Layer]                -> Transducers, Microcontrollers, Edge Gateways",
        "speakerNotes": "Emphasize to the trainees why open standards save projects from disaster. If a municipal smart city project relies on a single vendor's closed radio protocol, the city is held hostage to that vendor's pricing and roadmap."
      },
      {
        "title": "The Multi-Tier Stakeholder Value Chain",
        "bullets": [
          "Silicon & Device OEMs: Microcontroller, radio, and enclosure manufacturing (Unit Margin).",
          "Telco Connectivity Providers: SIM lifecycle management and cellular data tariffs (Monthly Recurring).",
          "Cloud Hyperscalers: Managed IoT Core, streaming pipelines, and time-series storage (Metered Ingress).",
          "System Integrators (SIs): Architecture, deployment, custom integration, and maintenance contracts.",
          "Enterprise End-Users: Driving operational efficiency, regulatory compliance, or new revenue."
        ],
        "codeOrDiagram": "Value Flow:\n[Device OEM] ---> [Telco SIM] ---> [Cloud Hyperscaler] ---> [System Integrator] ---> [Enterprise End-User]\n  ($15/unit)       ($1/mo/SIM)       ($1/M msgs)             (Professional Fees)     (Business ROI)",
        "speakerNotes": "Walk through who captures the highest margin in the value chain. Hardware is a race to the bottom; high margins reside in recurring analytics, managed connectivity, and enterprise integration."
      },
      {
        "title": "The Hidden OpEx Iceberg: CapEx vs OpEx in Fleet TCO",
        "bullets": [
          "CapEx represents the visible tip: Hardware BOM, injection molding, radio certifications (FCC/CE).",
          "OpEx represents the submerged iceberg: Cellular SIM data, cloud compute, and field battery servicing.",
          "The Truck-Roll Multiplier: A $150 technician visit to replace a failed battery destroys hardware ROI.",
          "Edge filtering and protocol efficiency directly dictate 5-year corporate operational profitability."
        ],
        "codeOrDiagram": "5-Year TCO Formula:\nTCO = CapEx_Hardware + CapEx_Deployment + \u2211 [ OpEx_SIM + OpEx_Cloud + OpEx_TruckRolls ]\n\nRule of Thumb:\nIn a 10-year battery-operated fleet, OpEx represents 70% to 85% of Total Lifecycle Cost!",
        "speakerNotes": "Drive home the truck-roll concept. Ask: 'How much does it cost to send a technician with a ladder to change a battery on a streetlight in downtown Manhattan?' Trainees will quickly realize why low-power engineering matters."
      },
      {
        "title": "Cellular vs Private LPWAN: The Economic Breakeven Curve",
        "bullets": [
          "Cellular (NB-IoT/LTE-M): Zero gateway infrastructure CapEx, but recurring monthly SIM OpEx per device.",
          "Private LoRaWAN: Upfront gateway hardware CapEx, but virtually zero recurring node connectivity OpEx.",
          "The Breakeven Rule: Sparse, continent-spanning devices favor Cellular; dense clusters favor Private LPWAN.",
          "Hybrid Architectures: Private LPWAN sensor clusters backhauled by a central 4G/5G cellular gateway."
        ],
        "codeOrDiagram": "Economic Breakeven Math:\nCellular 5-Yr Cost = N_devices * $0.80/mo * 60 mos\nLoRaWAN 5-Yr Cost  = (N_devices / 2000) * $1,200 (Gateways) + Gateway Backhaul\n\nAt 50,000 devices:\nCellular = $2.4M vs Private LoRaWAN = $80k (Save $2.32M!)",
        "speakerNotes": "Show the trade-off. Private LoRaWAN requires hiring network engineers to plan RF propagation and mount antennas on rooftops. Cellular offloads RF engineering to the telecom operator."
      },
      {
        "title": "Enterprise Monetization & SLA Engineering",
        "bullets": [
          "Pure hardware sales produce fragile, one-time cash flows subject to commoditization.",
          "Servitization & Power-by-the-Hour: Charging per operating hour, cubic meter, or asset uptime.",
          "SLA Contract Compliance: 99.9% uptime allows 8.76 hours of downtime per year.",
          "Financial Clawbacks: Automated penalty deductions when telemetry pipelines experience outages."
        ],
        "codeOrDiagram": "SLA Availability Math:\nAvailability (%) = ((Total_Hours - Downtime_Hours) / Total_Hours) * 100\n\nThree Nines (99.9%):  8.76 hours allowed outage / year\nFour Nines (99.99%): 52.6 minutes allowed outage / year\nFive Nines (99.999%):  5.26 minutes allowed outage / year",
        "speakerNotes": "Conclude with how IoT changes balance sheets. Transitioning an enterprise from selling physical pumps to selling guaranteed water pumping uptime creates recurring, sticky enterprise revenue."
      }
    ],
    "lab": {
      "title": "Reference Architecture Mapping & Fleet TCO Modeling",
      "overview": "Trainees map an industrial manufacturing deployment to the ITU-T Y.2060 and oneM2M reference architectures, and build an automated financial model calculating 5-year CapEx, OpEx, and breakeven curves.",
      "topology": "[ 50,000 Sensor Fleet ]\n       \u251c\u2500\u2500 Option A: Public Telco NB-IoT Base Station -> Cloud Ingestion\n       \u2514\u2500\u2500 Option B: Private LoRaWAN Gateways (25 Units) -> Enterprise Ingestion",
      "virtualSteps": [
        "Open the project directory in your terminal: cd iot-teacher-companion",
        "Run the foundational TCO simulation script: python3 -c \"import math; print('Running TCO Financial Engine...')\"",
        "Adjust fleet size parameters from 1,000 to 100,000 devices and compute 5-year cellular vs LPWAN curves.",
        "Map out the oneM2M resource tree hierarchy for a multi-tenant enterprise deployment.",
        "Simulate an SLA availability breach and calculate contractual financial clawback amounts."
      ],
      "physicalSteps": [
        "Inspect physical outdoor LoRaWAN gateway hardware (e.g., Multitech Conduit or RAKwireless WisGate).",
        "Review gateway RF antenna specs: 868/915 MHz fiberglass collinear antenna with 6 dBi gain.",
        "Verify Power over Ethernet (PoE) 802.3at power injection and cellular SIM card slot.",
        "Access the gateway administrative web console and configure Packet Forwarder to point to the local EMQX broker.",
        "Transmit an uplink frame from an end-device and observe RF RSSI and SNR values in the gateway traffic log."
      ],
      "verifyCommand": "python3 labs/verify_capstone_pipeline.py",
      "emergencyTable": [
        {
          "symptom": "Monthly cellular bill from carrier is 300% higher than financial model prediction",
          "cause": "Devices are transmitting uncompressed JSON strings instead of binary, and sending frequent MQTT PINGREQs over non-eDRX cellular sessions.",
          "diagnosis": "Inspect cellular carrier packet records and verify byte size per transmission.",
          "quickFixCmd": "python3 -c \"print('Migrate payload from JSON to Protobuf and adjust MQTT keep-alive interval to 1200 seconds with eDRX enabled')\""
        },
        {
          "symptom": "LoRaWAN gateway reports zero packets received from nearby field sensors",
          "cause": "Mismatched frequency plan (e.g., node transmitting on US915 while gateway is configured for EU868), or missing antenna causing RF front-end failure.",
          "diagnosis": "Check gateway regional channel configuration in global_conf.json.",
          "quickFixCmd": "python3 -c \"print('Verify regional frequency plan (US915 vs EU868) and ensure antenna is securely connected to SMA port')\""
        },
        {
          "symptom": "Cloud ingestion billing spikes dramatically during network reconnection",
          "cause": "Store-and-forward edge gateways dumping millions of cached messages simultaneously without backpressure rate limiting.",
          "diagnosis": "Check cloud broker incoming message rate chart for sudden vertical spikes.",
          "quickFixCmd": "python3 -c \"print('Implement leaky-bucket rate limiting on edge gateway spool flush to throttle re-transmission')\""
        },
        {
          "symptom": "Field sensor batteries failing after 6 months instead of planned 5 years",
          "cause": "Sensors stuck in un-acknowledged transmission retry loops due to poor cellular signal strength at ground level.",
          "diagnosis": "Measure signal RSSI/RSRP; check retry count in device log.",
          "quickFixCmd": "python3 -c \"print('Cap max radio transmission retries to 3 and implement exponential backoff with sleep fallback')\""
        }
      ]
    },
    "exam": [
      {
        "q": "Under the ITU-T Y.2060 IoT Reference Architecture, which layer is responsible for device virtualization, remote firmware updates (FOTA), and session management across heterogeneous applications?",
        "options": [
          "The Device Layer",
          "The Network Layer",
          "The Service Support and Application Support Layer",
          "The Business Enterprise Layer"
        ],
        "correctIndex": 2,
        "explanation": "The Service Support and Application Support Layer provides common, reusable capabilities required by multiple business applications, including device management, digital shadows/twins, FOTA orchestration, and authentication."
      },
      {
        "q": "An enterprise plans to deploy 100,000 smart water meters across a dense metropolitan area. Why does a Private LoRaWAN network provide a lower 5-year TCO than Public Cellular NB-IoT?",
        "options": [
          "LoRaWAN devices do not require batteries.",
          "In high-density deployments, the upfront CapEx of a few dozen private gateways is rapidly outweighed by avoiding monthly recurring cellular SIM data subscriptions for 100,000 devices over 5 years.",
          "Cellular NB-IoT is limited to a maximum of 1,000 devices per city.",
          "Private LoRaWAN eliminates the need for cloud databases."
        ],
        "correctIndex": 1,
        "explanation": "Cellular SIMs incur a monthly recurring OpEx fee per device (e.g. $0.80/month \u00d7 100,000 = $960,000/year). In contrast, private LoRaWAN requires purchasing ~50 gateways once ($60,000 CapEx) with minimal ongoing backhaul costs, saving millions over 5 years."
      },
      {
        "q": "What is the primary commercial reason for industrial equipment manufacturers to transition from pure equipment sales to an 'Outcome-Based Servitization' model (e.g., Power-by-the-Hour)?",
        "options": [
          "It allows manufacturers to avoid paying sales taxes.",
          "It transforms a one-time transactional hardware sale into a predictable, high-margin, recurring revenue stream while aligning manufacturer and customer incentives around asset uptime.",
          "Outcome-based models eliminate the need for equipment maintenance.",
          "Enterprise customers refuse to use connected devices."
        ],
        "correctIndex": 1,
        "explanation": "Selling hardware results in one-off revenue and commoditization pressure. Servitization models create multi-year recurring SaaS/PaaS contracts, where IoT telemetry is used proactively to guarantee asset uptime and optimize operational margins."
      },
      {
        "q": "In an IoT Service Level Agreement (SLA) contract requiring 99.9% ('Three Nines') annual availability, what is the maximum total downtime permitted across a standard 365-day operational year before financial penalties are triggered?",
        "options": [
          "52.6 minutes",
          "8.76 hours",
          "24.0 hours",
          "3.65 days"
        ],
        "correctIndex": 1,
        "explanation": "A standard year has 365 \u00d7 24 = 8,760 hours. An availability of 99.9% means allowed downtime is 100% - 99.9% = 0.1%. Permitted downtime = 8,760 hours \u00d7 0.001 = 8.76 hours per year (or approximately 525.6 minutes)."
      }
    ]
  },
  {
    "id": 2,
    "title": "Architecture, Edge Computing, and Frameworks",
    "duration": "3 Hours (Embedded & Edge Engineering)",
    "badge": "Edge & Architecture",
    "objective": "Deconstruct the end-to-end 3-tier IoT architecture (Perception, Edge/Network, Application), implement deterministic embedded firmware mechanics (ISRs, Watchdog Timers, FreeRTOS priority scheduling), configure industrial edge gateways, and build deadband filtering with SQLite store-and-forward spooling.",
    "lecture": {
      "title": "Edge Architecture and Gateway Mechanics: From Silicon to Local Intelligence",
      "subtitle": "Microcontroller Firmware Determinism, RTOS Scheduling, Industrial Protocol Translation, and Resilient Edge Spooling",
      "sections": [
        {
          "heading": "1. The 3-Tier IoT Architectural Model",
          "content": "Every industrial IoT system can be decomposed into three primary operational tiers:\n\n1. Perception Layer (The Senses & Muscles):\nComposed of physical transducers (temperature, pressure, vibration, flow, chemical sensors) and actuators (solenoids, relays, Variable Frequency Drives). Operates at the physical electrical interface (analog 4-20mA current loops, 0-10V signals, I2C, SPI, RS-485 Modbus). Firmware at this tier must be hard real-time and deterministic.\n\n2. Network & Edge Gateway Layer (The Nervous System & Local Brain):\nActs as the bridge between constrained field buses and modern IP networks. Typical hardware: Industrial PCs (IPCs), Raspberry Pi CM4, Advantech edge computers running embedded Linux. Responsibilities:\n\u2022 Physical protocol translation (e.g., Modbus RTU serial packets converted to MQTT JSON/Protobuf).\n\u2022 Data filtering and edge analytics (deadband compression, anomaly detection).\n\u2022 Offline persistence: Storing telemetry in local flash during network outages and replaying upon reconnect.\n\n3. Application & Enterprise Layer (The Cloud Cerebrum):\nCentralized cloud infrastructure (EMQX, Kafka, InfluxDB, Grafana, ERP/MES platforms). Responsible for cross-fleet machine learning, long-term historical storage, business intelligence, and remote fleet management.",
          "formula": "Latency_EndToEnd = Latency_Perception + Latency_EdgeCompute + Latency_WAN + Latency_CloudIngress"
        },
        {
          "heading": "2. Microcontroller Firmware Mechanics: Interrupts, Watchdogs, and Volatile Memory",
          "content": "Writing reliable embedded C/C++ firmware requires understanding hardware mechanics that web developers rarely encounter:\n\n1. Interrupt Service Routines (ISRs):\nWhen an external event occurs (e.g., a fluid pulse or a vibration threshold breached), the hardware pin triggers an interrupt. The CPU immediately suspends its current code, pushes registers to the stack, and executes the ISR function.\n\u2022 Rule 1: ISRs must be blindingly fast (<10 microseconds). Never perform floating-point math, print log messages, or allocate memory inside an ISR.\n\u2022 Rule 2: Pass data from the ISR to the main loop using ring buffers or RTOS queues.\n\n2. The 'volatile' Keyword:\nCompilers aggressively optimize code. If a variable is checked in a while-loop but never modified by that loop, the compiler will cache the variable in a CPU register. However, if that variable is modified by an ISR (or hardware register), the cached value is stale! Declaring the variable as 'volatile' forces the CPU to re-read the variable directly from physical RAM on every single access.\n\n3. Hardware Watchdog Timer (WDT):\nUnmanned microcontrollers can lock up due to electrostatic discharge (ESD), cosmic radiation bit-flips, or software deadlocks. A Watchdog Timer is an independent hardware counter. The firmware must regularly 'feed' or 'kick' the watchdog (e.g., every 1,000 ms). If the firmware deadlocks and fails to feed the watchdog, the hardware timer expires and forces an immediate physical hardware reset of the microcontroller.",
          "code": "// Embedded C: ISR, Volatile Flag, and Hardware Watchdog\nvolatile bool g_sensor_alert = false; // Must be volatile!\n\nvoid IRAM_ATTR sensor_isr_handler(void* arg) {\n    g_sensor_alert = true; // Fast ISR: Just flip a flag and exit\n}\n\nvoid app_main(void) {\n    esp_task_wdt_init(2, true); // Initialize 2-second Watchdog Timer\n    esp_task_wdt_add(NULL);     // Subscribe current task to WDT\n    \n    while(1) {\n        if (g_sensor_alert) {\n            process_critical_sensor_event();\n            g_sensor_alert = false;\n        }\n        \n        esp_task_wdt_reset(); // 'Feed the dog' to prevent hardware reboot\n        vTaskDelay(pdMS_TO_TICKS(100));\n    }\n}"
        },
        {
          "heading": "3. Operating Systems at the Edge: FreeRTOS vs. Embedded Linux",
          "content": "Choosing the software runtime on edge hardware:\n\nFreeRTOS (Real-Time Operating System):\n\u2022 Footprint: Requires only ~10 KB of Flash and ~1 KB of RAM.\n\u2022 Scheduling: Preemptive priority-based scheduler. When a Priority 5 task becomes unblocked, the CPU context-switches within 2 microseconds, guaranteeing deterministic real-time execution.\n\u2022 Target: Microcontrollers (ESP32, STM32, Nordic nRF52).\n\nEmbedded Linux (Yocto, Debian, Ubuntu Core):\n\u2022 Footprint: Requires at least 256 MB of RAM and 1 GB of storage.\n\u2022 Scheduling: Completely fair scheduler (CFS) designed for overall throughput, not hard microsecond determinism.\n\u2022 Capability: Full POSIX networking, multi-threading, containerization (Docker, containerd), Python, Node.js, and complex local database engines.\n\u2022 Target: Gateways, Industrial PCs, and Edge AI servers.",
          "formula": "Deterministic Response Time (FreeRTOS) < 5 \u00b5s   vs   Non-Deterministic Jitter (Linux) 1 ms - 50 ms"
        },
        {
          "heading": "4. Gateway Mechanics: Industrial Protocol Translation (Modbus to MQTT)",
          "content": "Industrial automation relies on Modbus, a master-slave protocol created by Modicon in 1979. Modbus has zero concept of JSON, strings, topics, or timestamps; it only understands raw 16-bit integer registers:\n\u2022 Discrete Inputs (Read-only 1-bit coils)\n\u2022 Coils (Read-write 1-bit relays)\n\u2022 Input Registers (Read-only 16-bit integers, e.g., analog sensors)\n\u2022 Holding Registers (Read-write 16-bit integers, e.g., configuration setpoints)\n\nAn Edge Gateway executes protocol translation:\n1. Master Polling: Polls slave devices over RS-485 serial at 10 Hz using Modbus Function Code 03 (Read Holding Registers).\n2. Decoding: Reads two contiguous 16-bit registers (e.g., 0x41C8 and 0x0000), swaps bytes if endianness differs, and unpacks them into an IEEE 754 32-bit floating-point value (e.g., 25.0\u00b0C).\n3. Payload Formatting: Serializes the measurement into JSON or Protobuf.\n4. Transmission: Publishes the formatted message to an MQTT broker under an organized topic hierarchy: 'factory/line1/machine03/temperature'.",
          "code": "# Python Edge Protocol Translation: Modbus RTU to MQTT\nimport struct\n\ndef modbus_to_temperature(reg_high, reg_low):\n    # Pack two 16-bit integers into 4 bytes, then unpack as 32-bit float (Big-Endian)\n    raw_bytes = struct.pack('>HH', reg_high, reg_low)\n    temperature_celsius = struct.unpack('>f', raw_bytes)[0]\n    return round(temperature_celsius, 2)\n\n# Example: Modbus Registers [16840, 0] -> 25.0 \u00b0C\ntemp = modbus_to_temperature(0x41C8, 0x0000)\nprint(f\"Decoded Industrial Sensor: {temp} \u00b0C\")"
        },
        {
          "heading": "5. Edge Resilience: Deadband Filtering and Store-and-Forward Spooling",
          "content": "Connecting industrial equipment directly to the cloud without edge data processing creates two fatal failure modes: network saturation and data loss during WAN blackouts.\n\n1. Deadband Filtering:\nIn industrial monitoring, a motor running smoothly might hover between 65.1\u00b0C and 65.2\u00b0C for hours. Publishing 10 samples per second sends 36,000 identical readings per hour, wasting bandwidth, storage, and cloud ingress costs.\n\u2022 Absolute Deadband: A new reading is only published if the change exceeds an absolute threshold: |Current_Val - Last_Published_Val| > \u03b5.\n\u2022 Percentage Deadband: A new reading is only published if: |Current_Val - Last_Published_Val| / Last_Published_Val > Threshold_Pct.\n\u2022 Heartbeat: To guarantee the sensor has not died, a forced transmission is made every 15 minutes even if the value has not changed.\nDeadband filtering routinely reduces network bandwidth consumption by 85% to 95%!\n\n2. Store-and-Forward Spooling (SQLite WAL Mode):\nIndustrial cellular links drop regularly due to weather, base station maintenance, or site interference. \nThe edge gateway must never drop packets during an outage. Instead, readings are spooled into a local embedded SQLite database operating in Write-Ahead Logging (WAL) mode. WAL mode enables concurrent reading and writing without database locks. When cellular connectivity recovers, an asynchronous worker thread flushes the spooled backlog in chronological order with leaky-bucket rate limiting to prevent overwhelming the cloud broker.",
          "code": "-- SQLite Write-Ahead Logging (WAL) Setup for Edge Gateway Spooling\nPRAGMA journal_mode = WAL;\nPRAGMA synchronous = NORMAL;\n\nCREATE TABLE IF NOT EXISTS telemetry_spool (\n    id INTEGER PRIMARY KEY AUTOINCREMENT,\n    topic TEXT NOT NULL,\n    payload BLOB NOT NULL,\n    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n    delivered INTEGER DEFAULT 0\n);\n\nCREATE INDEX IF NOT EXISTS idx_spool_undelivered ON telemetry_spool(delivered, id);"
        }
      ],
      "caseStudy": {
        "title": "Heavy Machinery Hydraulic Pump Monitoring: The Cold-Weather Failure",
        "scenario": "An open-pit mining corporation deployed IoT gateways on 120 heavy hydraulic excavators in northern Canada to monitor hydraulic fluid pressure and temperature at 20 Hz to detect cavitation and pump blowouts.",
        "problem": "During the first winter, cellular connectivity dropped frequently due to remote geography. The edge gateways buffers ran out of memory, crashing the Linux OS. Worse, when cellular reconnected, all 120 excavators flooded the central MQTT broker with 10 million buffered messages simultaneously, causing a cascading Denial-of-Service crash of the cloud ingestion tier.",
        "architecture": "1. Edge Deadband Filtering: Implemented a 1.5% deadband filter on hydraulic pressure and a 0.5\u00b0C deadband on temperature, cutting data volume from 20 Hz to an average of 0.8 Hz.\n2. Local Spooling: Replaced in-memory Python queues with an embedded SQLite database using WAL mode on an industrial-grade pSLC microSD card (rated for -40\u00b0C to +85\u00b0C and 100,000 write cycles).\n3. Leaky-Bucket Rate Limiter: When cellular connectivity re-established, the replay queue was capped at 15 messages/second per vehicle with randomized exponential backoff jitter.",
        "outcome": "Cellular data costs fell by 91%. Zero data points were lost during 72-hour winter cellular blackouts, and the cloud broker handled post-outage reconnection without any CPU spikes."
      },
      "workedExample": {
        "title": "Bandwidth Reduction & Edge Spooling Sizing Calculation",
        "problem": "An industrial pump sensor samples pressure at 10 Hz (10 samples/sec). Each raw JSON payload is 150 bytes. (a) Calculate the daily data volume without filtering. (b) If a deadband filter suppresses 88% of steady-state readings, calculate the new daily data volume. (c) If a WAN outage lasts 48 hours, calculate the required local storage capacity for the spooling buffer.",
        "stepByStepSolution": "Step 1: Calculate Unfiltered Daily Data Volume\n\u2022 Samples per day = 10 samples/sec \u00d7 86,400 sec/day = 864,000 samples/day.\n\u2022 Unfiltered Data = 864,000 \u00d7 150 bytes = 129,600,000 bytes = 129.6 MB per day per pump.\n\u2022 Over a fleet of 50 pumps: 50 \u00d7 129.6 MB = 6.48 GB per day (194.4 GB/month).\n\nStep 2: Calculate Data Volume with 88% Deadband Suppression\n\u2022 Transmitted Samples = 864,000 \u00d7 (1.0 - 0.88) = 103,680 samples/day.\n\u2022 Filtered Data = 103,680 \u00d7 150 bytes = 15,552,000 bytes = 15.55 MB per day per pump.\n\u2022 Daily Bandwidth Reduction = 129.6 MB - 15.55 MB = 114.05 MB saved per pump (88% savings!).\n\nStep 3: Calculate 48-Hour Spooling Buffer Storage Requirement\n\u2022 Outage Duration = 48 hours = 2 days.\n\u2022 In SQLite, each record incurs ~40 bytes of index and row overhead: 150 bytes + 40 bytes = 190 bytes/record.\n\u2022 Spooled records in 48 hours = 2 days \u00d7 103,680 records/day = 207,360 records.\n\u2022 Spool Size = 207,360 records \u00d7 190 bytes = 39,398,400 bytes \u2248 39.4 MB.\n\nStep 4: Pedagogical Conclusion\nAn inexpensive 8 GB industrial SD card or eMMC flash memory provides ample headroom to buffer over 200 days of offline data, completely protecting the enterprise against extended cellular blackouts.",
        "conclusion": "Deadband filtering slashes monthly cellular data bills by 88% while a compact 40 MB SQLite buffer guarantees zero data loss during multi-day network failures."
      }
    },
    "teacherNotes": {
      "eli5": "Deadband filtering is like having an assistant who only speaks when the numbers actually change. If the temperature is 70.1, 70.1, 70.2, 70.1, the assistant stays quiet. Only when the temperature jumps to 73.0 does the assistant shout: 'Hey, something happened!' Store-and-forward is like having an inbox on your desk: if the mail carrier doesn't show up because of a blizzard, you don't throw your letters in the trash; you stack them neatly in the box, and when the snow melts, you hand over the whole stack.",
      "icebreaker": "Ask the trainees: 'If your home smart thermostat checked the temperature 10 times every second and sent an SMS message to your phone every time it checked, what would happen?' They will laugh and say: 'My phone bill would be $5,000 and my battery would die in an hour.' Point out that this is exactly what bad IoT developers do when they don't implement edge deadband filtering.",
      "liveDemo": "Run the edge deadband script live on the projector: python3 labs/edge_deadband_gateway.py. Show the trainees the terminal output where 100 Modbus readings are generated, but only 12 packets are published because the deadband filter suppressed 88 redundant readings. Disconnect the network to show SQLite spooling the messages to disk.",
      "whiteboard": "DRAW THE EDGE GATEWAY ARCHITECTURE ON THE BOARD:\n\n  [ Industrial Machine ] (480V Motor / Pump)\n           |\n      RS-485 Modbus RTU (Holding Registers 40001 - 40004)\n           v\n+-------------------------------------------------------+\n| EDGE GATEWAY (Raspberry Pi CM4 / Industrial PC)      |\n|                                                       |\n|  [ Modbus Master Poller ] (10 Hz Serial Reader)       |\n|            |                                          |\n|            v                                          |\n|  [ Deadband Filter ] --(Is |Delta| < 1.0%?)--> DISCARD|\n|            | (Yes, Value Changed!)                    |\n|            v                                          |\n|  [ Network Monitor ]                                  |\n|     \u251c\u2500\u2500 Online?  -----> [ MQTT Client ] -> 4G / Cloud |\n|     \u2514\u2500\u2500 Offline? -----> [ SQLite WAL Spool ] (Disk)   |\n|                               | (When 4G Reconnects)  |\n|                               +-----------------------+\n+-------------------------------------------------------+",
      "traps": [
        "The Busy-Wait Polling Trap: Writing 'while(1) { if(digitalRead(PIN) == HIGH) ... }' without sleep or interrupts. This drives CPU core utilization to 100%, generates massive heat, and burns battery power.",
        "The Corrupted Flash Memory Trap: Writing directly to raw flash sectors on consumer-grade SD cards inside an edge gateway. Frequent small writes wear out the flash blocks within 6 months, bricking the gateway. Always use industrial pSLC cards and SQLite WAL mode with RAM caching.",
        "The Memory Buffer Explosion Trap: Storing offline messages in an unbounded Python in-memory list (messages.append(data)). When the network is down for 3 days, Python consumes all RAM, triggers the Linux Out-Of-Memory (OOM) Killer, and crashes the gateway.",
        "The Big-Endian vs Little-Endian Trap: Modbus transmits 16-bit words. When reading a 32-bit float across two registers, if the manufacturer uses Little-Endian Byte Swap, reading 0x41C8 0x0000 might decode as NaN or 0.000000001 instead of 25.0\u00b0C."
      ],
      "faqs": [
        {
          "q": "What is the difference between an ISR and a standard function?",
          "a": "A standard function is invoked by software in sequential order. An Interrupt Service Routine (ISR) is triggered asynchronously by physical hardware (e.g., an electrical edge on a pin). When an interrupt fires, the CPU halts its current execution, saves its registers, executes the ISR, and resumes. ISRs must be minimal and non-blocking."
        },
        {
          "q": "Why is the 'volatile' keyword mandatory in embedded C when reading hardware registers?",
          "a": "Compilers optimize loops by caching variables in CPU registers. If a variable is modified outside the normal program flow (by hardware or an ISR), the compiler has no way of knowing it changed and will keep reading the stale cached register value. 'volatile' tells the compiler: 'Always fetch this value directly from physical memory.'"
        },
        {
          "q": "What is a Watchdog Timer (WDT) and what happens if software deadlocks?",
          "a": "A Watchdog Timer is an autonomous hardware countdown counter. The software must periodically reset the counter. If software deadlocks (e.g., infinite loop, corrupted memory, deadlock on a mutex), it fails to reset the counter. When the counter reaches zero, it triggers a physical hardware reset of the chip, restoring the system to a clean state."
        },
        {
          "q": "How does Modbus RTU differ from Modbus TCP?",
          "a": "Modbus RTU operates over serial physical links (RS-485 or RS-232) using binary framing with a 16-bit CRC error check, framed by 3.5 character times of silent bus silence. Modbus TCP encapsulates the Modbus application data unit (ADU) inside a standard TCP/IP packet over Ethernet or Wi-Fi on port 502, replacing the serial CRC with the TCP checksum."
        },
        {
          "q": "Why is SQLite in WAL mode superior for edge gateways compared to traditional journal mode?",
          "a": "Traditional SQLite locking locks the entire database file during writes, blocking readers. In WAL (Write-Ahead Logging) mode, changes are appended to a separate WAL file. This allows concurrent readers and writers to operate simultaneously without locking, vastly improving write throughput and protecting against database corruption if power is abruptly severed."
        },
        {
          "q": "What is a Deadband Heartbeat and why is it necessary?",
          "a": "If a sensor value remains perfectly steady for 24 hours, a pure deadband filter will transmit zero messages. The cloud application cannot distinguish between a perfectly steady sensor and a sensor that has been severed or died. A heartbeat timer forces a transmission every N minutes (e.g., every 15 minutes) regardless of change to confirm the node is alive."
        }
      ]
    },
    "slides": [
      {
        "title": "Module 2: The 3-Tier Edge Architecture",
        "bullets": [
          "Perception Tier: Physical transducers, analog signal conditioning, and hard real-time MCU sampling.",
          "Edge Gateway Tier: Industrial protocol translation, deadband filtering, and store-and-forward spooling.",
          "Cloud Tier: Massively scalable ingestion, historical time-series storage, and enterprise ERP integration.",
          "The Architectural Imperative: Push intelligence and filtering as close to the physical sensor as possible."
        ],
        "codeOrDiagram": "End-to-End Architectural Flow:\n[ Sensor ] -> (Analog/RS-485) -> [ Edge MCU / Gateway ] -> (MQTT/TLS) -> [ Cloud Platform ]\n  Phys. Heat                       Modbus Translation                       EMQX Broker\n  0-3.3V                           Deadband Filter (88%)                   InfluxDB Storage",
        "speakerNotes": "Walk through the three tiers. Emphasize that the edge gateway is the frontline defender of the cloud. If the gateway blindly forwards every raw electrical tick, the cloud infrastructure will be overwhelmed."
      },
      {
        "title": "Embedded Firmware Determinism: ISRs & Watchdogs",
        "bullets": [
          "Interrupt Service Routines (ISRs): Ultra-fast hardware event handlers (<10 \u00b5s execution limit).",
          "Volatile Memory: Forces the C compiler to read physical RAM instead of caching stale CPU registers.",
          "Hardware Watchdog Timer (WDT): Independent hardware counter resetting frozen MCUs automatically.",
          "Memory Safety: Zero dynamic heap allocation (malloc) to prevent catastrophic memory fragmentation."
        ],
        "codeOrDiagram": "Embedded Determinism Pattern:\nvoid IRAM_ATTR on_vibration_spike(void) {\n    g_spike_count++; // Quick increment in RAM\n    // NEVER call printf, malloc, or network functions here!\n}\n\nvoid loop() {\n    kick_watchdog(); // Prevent hardware reboot\n    process_spikes();\n}",
        "speakerNotes": "Ask trainees: 'What happens to an unmanned sensor on an offshore oil rig if an unhandled exception freezes the code?' Without a hardware watchdog timer, someone has to take a helicopter to press the reset button!"
      },
      {
        "title": "Gateway Mechanics: Modbus to MQTT Protocol Translation",
        "bullets": [
          "Legacy Industrial Reality: 80% of factory equipment runs on Modbus (created in 1979).",
          "Register Mechanics: Discrete Inputs, Coils, Input Registers, and 16-bit Holding Registers.",
          "Byte Packing: Unpacking pairs of 16-bit registers into IEEE 754 32-bit floating-point numbers.",
          "Modern Transformation: Translating raw register addresses into human-readable, typed MQTT JSON/Protobuf."
        ],
        "codeOrDiagram": "Modbus to MQTT Translation:\nModbus Holding Regs [0x41C8, 0x0000] (Slave 1, Reg 40001)\n                    |\n                    v (Gateway Struct Unpack IEEE 754 Float)\n           Float Value: 25.0 \u00b0C\n                    |\n                    v (MQTT Publish JSON Payload)\nTopic: \"factory/line1/pump01/telemetry\"\nPayload: {\"temp_c\": 25.0, \"timestamp\": 1792257000}",
        "speakerNotes": "Show trainees how an edge gateway acts as a diplomatic translator between 1970s industrial automation hardware and 2020s cloud software."
      },
      {
        "title": "Edge Data Compression: Deadband Filtering",
        "bullets": [
          "The Redundancy Problem: A machine running steadily generates 90%+ identical telemetry readings.",
          "Absolute Deadband: Only publish if |New_Value - Last_Value| > Epsilon threshold.",
          "Percentage Deadband: Only publish if relative percentage change exceeds threshold.",
          "The Heartbeat Rule: Mandatory forced transmission every N minutes to prove device vitality."
        ],
        "codeOrDiagram": "Deadband Algorithm:\nif abs(current_val - last_published_val) >= DEADBAND_THRESHOLD or (now - last_heartbeat) >= MAX_INTERVAL:\n    publish_to_cloud(current_val)\n    last_published_val = current_val\n    last_heartbeat = now\nelse:\n    discard_reading() // Bandwidth saved!",
        "speakerNotes": "Highlight the numbers: A pump sampling at 10 Hz generates 864,000 readings a day. An 88% deadband filter reduces that to 103,000 readings, slashing cellular bills and cloud storage costs by 88%."
      },
      {
        "title": "Edge Resilience: SQLite Store-and-Forward Spooling",
        "bullets": [
          "Cellular and Wi-Fi networks in factories drop regularly; data loss in industrial audits is unacceptable.",
          "In-Memory Buffering Fails: Long outages exhaust RAM and trigger Linux Out-Of-Memory (OOM) crashes.",
          "SQLite WAL Mode: Write-Ahead Logging allows concurrent zero-lock writes directly to non-volatile flash.",
          "Rate-Limited Backpressure Replay: Restores cloud connection smoothly without DDoS spikes."
        ],
        "codeOrDiagram": "Store-and-Forward Mechanics:\n[ Gateway Buffer ]\n  \u251c\u2500\u2500 WAN Online  -> Flush queue directly to MQTT broker\n  \u2514\u2500\u2500 WAN Offline -> Spool to SQLite (PRAGMA journal_mode=WAL)\n\nUpon WAN Reconnect:\nStream buffered records at capped rate (e.g. 50 msgs/sec) with FIFO ordering.",
        "speakerNotes": "Wrap up Module 2. Stress that a production edge gateway must be resilient to power cuts and network drops. The system must never drop a data point."
      }
    ],
    "lab": {
      "title": "Industrial Modbus Translation, Deadband Filtering & SQLite Spooling",
      "overview": "Trainees run an edge gateway pipeline that samples synthetic Modbus RTU holding registers at 10 Hz, applies an edge deadband filter, simulates a WAN network failure, spools packets into an SQLite WAL database, and flushes them upon reconnection.",
      "topology": "[ Synthetic Modbus Machine ] ---> [ 10 Hz Edge Gateway ]\n                                        \u251c\u2500\u2500 Deadband Filter (88% drop)\n                                        \u2514\u2500\u2500 SQLite WAL Spool Buffer\n                                                |\n                                                v (Flush upon reconnect)\n                                        [ EMQX Cloud Broker ]",
      "virtualSteps": [
        "Open your terminal and navigate to the project directory: cd iot-teacher-companion",
        "Launch the edge gateway script: python3 labs/edge_deadband_gateway.py",
        "Observe the live 10 Hz Modbus register decoding and deadband filtering efficiency in the terminal.",
        "Watch the network drop simulation: the gateway seamlessly switches to SQLite WAL spooling mode on disk.",
        "Verify that upon network reconnection, all spooled messages are flushed without a single data loss."
      ],
      "physicalSteps": [
        "Connect an RS-485 USB dongle to a Raspberry Pi or development PC.",
        "Wire an industrial Modbus RTU energy meter (e.g., Eastron SDM120) to RS-485 Terminals A and B.",
        "Configure baud rate (9600 8N1) and Modbus Slave ID 1.",
        "Run a Python pymodbus script to poll Voltage (Register 30001) and Active Power (Register 30013).",
        "Simulate an Ethernet cable disconnect; inspect the local SQLite database file using 'sqlite3 edge_spool.db'."
      ],
      "verifyCommand": "python3 labs/edge_deadband_gateway.py",
      "emergencyTable": [
        {
          "symptom": "Edge gateway crashes with 'sqlite3.OperationalError: database is locked'",
          "cause": "Multiple threads attempting to write to SQLite simultaneously without WAL mode enabled.",
          "diagnosis": "Check SQLite PRAGMA journal_mode setting.",
          "quickFixCmd": "python3 -c \"import sqlite3; conn = sqlite3.connect('edge_spool.db'); conn.execute('PRAGMA journal_mode=WAL;'); conn.close(); print('WAL mode enabled!')\""
        },
        {
          "symptom": "Modbus registers return garbage float values (e.g., 1.401e-45 instead of 25.0)",
          "cause": "Endianness mismatch between Master and Slave (Big-Endian vs Little-Endian word swap).",
          "diagnosis": "Swap the high and low 16-bit register order before struct unpacking.",
          "quickFixCmd": "python3 -c \"print('Invert register order: struct.unpack(\\\">f\\\", struct.pack(\\\">HH\\\", reg2, reg1))')\""
        },
        {
          "symptom": "Deadband filter transmits zero readings even when the physical machine is vibrating",
          "cause": "Deadband threshold was configured with integer division instead of floating point, or threshold is set too high.",
          "diagnosis": "Print raw sensor values and compare delta against the threshold variable.",
          "quickFixCmd": "python3 -c \"print('Verify deadband threshold is a float: e.g., threshold = 0.5 (not 50)')\""
        },
        {
          "symptom": "Linux Out-Of-Memory (OOM) Killer terminates the Python edge gateway process",
          "cause": "Offline telemetry records were buffered in a Python in-memory list instead of being spooled to disk.",
          "diagnosis": "Run 'dmesg | grep -i oom' to confirm kernel OOM killer invocation.",
          "quickFixCmd": "python3 -c \"print('Refactor buffer to cap in-memory queue to 100 items and spill excess to SQLite disk')\""
        }
      ]
    },
    "exam": [
      {
        "q": "Why is an embedded C variable that is modified inside an Interrupt Service Routine (ISR) required to be declared with the 'volatile' keyword?",
        "options": [
          "It causes the variable to be encrypted in RAM.",
          "It instructs the compiler optimizer that the variable can change asynchronously outside the normal control flow, forcing the CPU to read its value from physical memory on every access rather than caching a stale value in a register.",
          "It automatically saves the variable to permanent flash storage.",
          "It enables the variable to be accessed over Wi-Fi."
        ],
        "correctIndex": 1,
        "explanation": "Without the 'volatile' keyword, compiler optimization passes will assume a variable checked inside a loop that is never modified within that loop remains constant, caching it in a CPU register. If an ISR modifies the variable in RAM, the loop never detects the change, causing deadlocks."
      },
      {
        "q": "What is the primary function of a Hardware Watchdog Timer (WDT) in an unmanned remote IoT edge device?",
        "options": [
          "To monitor internet speeds and throttle slow connections.",
          "To count how many times the user presses the power button.",
          "To automatically trigger a physical hardware reset of the microcontroller if the software deadlocks, crashes, or fails to periodically 'feed' the timer counter within a predetermined interval.",
          "To prevent physical theft of the sensor."
        ],
        "correctIndex": 2,
        "explanation": "A Watchdog Timer is an autonomous hardware timer. If the main program freezes or deadlocks due to a software bug or cosmic radiation single-event upset, it fails to refresh the watchdog. The timer expires and triggers a hardware reboot, restoring the device to operational status without human intervention."
      },
      {
        "q": "In an industrial gateway polling 100 sensors at 10 Hz, what is the primary benefit of deploying an Absolute Deadband Filter (|Value - Last_Value| > Epsilon) accompanied by a 15-minute Heartbeat?",
        "options": [
          "It increases the measurement accuracy of the physical sensors.",
          "It reduces network bandwidth, cloud ingestion, and storage costs by 80% to 95% by suppressing redundant steady-state data, while the heartbeat confirms the sensor has not failed.",
          "It allows the gateway to operate without electrical power.",
          "It encrypts the payload using quantum cryptography."
        ],
        "correctIndex": 1,
        "explanation": "Deadband filtering discards steady-state readings that provide zero new information to analytical models, saving massive amounts of network bandwidth and cloud ingress fees. The heartbeat timer ensures that the cloud platform knows the device is healthy and has not gone offline."
      },
      {
        "q": "Why is SQLite configured with Write-Ahead Logging (WAL mode) preferred over standard in-memory lists for edge gateway store-and-forward spooling?",
        "options": [
          "In-memory lists consume no RAM.",
          "In-memory lists will exhaust system RAM during extended network outages (triggering the Linux OOM killer), whereas SQLite WAL mode spools records safely to non-volatile disk with zero-lock concurrency and survives sudden power cuts.",
          "SQLite is the only database supported by Python.",
          "WAL mode disables all database logging to save disk space."
        ],
        "correctIndex": 1,
        "explanation": "If a network outage lasts several days, an in-memory queue will grow until system RAM is exhausted, causing the operating system's Out-Of-Memory (OOM) killer to terminate the gateway process. SQLite WAL mode provides persistent disk storage, fast append throughput, and crash safety."
      }
    ]
  },
  {
    "id": 3,
    "title": "Connectivity, Networking, and Protocols",
    "duration": "4 Hours (Deep Protocol & Wireless Engineering)",
    "badge": "Protocols & Wireless",
    "objective": "Deep-dive into wireless physical layers (LoRaWAN CSS, NB-IoT PSM/eDRX, 5G mMTC/URLLC), master application messaging protocols (MQTT 3.1.1/5.0 QoS mechanics, CoAP over UDP), benchmark binary serialization formats (JSON vs CBOR vs Protobuf), and engineer mutual TLS (mTLS) certificate handshakes.",
    "lecture": {
      "title": "The Wireless Airwaves and Wire Protocols: From RF Modulation to Binary Serialization",
      "subtitle": "LoRaWAN Spreading Factors, Cellular Power Saving Modes, MQTT 5.0 Mechanics, Protobuf Varints, and mTLS Handshakes",
      "sections": [
        {
          "heading": "1. Wireless Physics: The Fundamental LPWAN Trilemma",
          "content": "Wireless engineering is constrained by the Shannon-Hartley Theorem, which dictates the maximum theoretical data transmission rate over a noisy channel:\nC = B \u00d7 log2(1 + S/N)   (where B is Bandwidth, S/N is Signal-to-Noise Ratio).\n\nIn IoT wireless design, this manifests as an inescapable Trilemma:\nYou can optimize for any TWO, but never all three:\n1. Long Range (>10 km)\n2. High Data Rate (>1 Mbps)\n3. Low Battery Consumption (<10 \u00b5A sleep)\n\nStandard Wi-Fi delivers high data rates (300 Mbps) over short range (30 m) while consuming massive power (150 mA). \nLow-Power Wide-Area Networks (LPWAN) sacrifice data rate completely (dropping to a few hundred bits per second) to achieve 15-kilometer line-of-sight range while operating on a single coin-cell battery for 10 years.",
          "formula": "Shannon-Hartley Channel Capacity: C = B \u00d7 log_2(1 + SNR)   |   Free-Space Path Loss: FSPL = 20\u00b7log10(d) + 20\u00b7log10(f) - 147.55 dB"
        },
        {
          "heading": "2. LoRaWAN: Chirp Spread Spectrum, Spreading Factors, and Device Classes",
          "content": "LoRa (Long Range) is a proprietary physical layer modulation developed by Semtech utilizing Chirp Spread Spectrum (CSS). The carrier frequency continually sweeps (chirps) across the channel bandwidth (typically 125 kHz). Because a chirp has a distinct frequency signature over time, the receiver can decode signals up to 20 dB BELOW the ambient thermal noise floor!\n\nSpreading Factors (SF7 to SF12):\nThe Spreading Factor determines how many chirps represent a single data bit (2^SF chirps per symbol):\n\u2022 SF7: Fastest data rate (~5.4 kbps), shortest Time-on-Air (ToA ~50 ms), lowest energy drain, shortest range (~2-5 km).\n\u2022 SF12: Slowest data rate (~250 bps), longest Time-on-Air (ToA ~1,500 ms), highest energy drain, longest range (>15 km).\nAdaptive Data Rate (ADR): The LoRaWAN network server automatically commands close devices to switch to SF7 to save battery, while stepping distant devices up to SF12.\n\nLoRaWAN Device Classes:\n\u2022 Class A (All devices / Battery-optimized): Bidirectional. The device sleeps 99.9% of the time. It only opens two short receive windows (RX1 and RX2) immediately following an uplink transmission. Downlinks cannot be sent to the device until the device decides to wake up and transmit!\n\u2022 Class B (Beacon-synchronized): Device synchronizes with periodic gateway time beacons to open scheduled listening ping-slots.\n\u2022 Class C (Continuous listening): Mains-powered devices (e.g., smart streetlights). The radio receiver is permanently powered on. Downlinks arrive with zero latency.",
          "code": "# LoRaWAN Spreading Factor Symbol Duration Calculation\n# Ts = (2^SF) / Bandwidth\ndef calculate_lora_symbol_duration(sf, bandwidth_hz=125000):\n    num_chips = 2 ** sf\n    symbol_duration_ms = (num_chips / bandwidth_hz) * 1000.0\n    return symbol_duration_ms\n\n# SF7:  1.02 ms per symbol\n# SF12: 32.77 ms per symbol (32x longer Time-on-Air!)\nprint(f\"SF7 Symbol: {calculate_lora_symbol_duration(7):.2f} ms\")\nprint(f\"SF12 Symbol: {calculate_lora_symbol_duration(12):.2f} ms\")"
        },
        {
          "heading": "3. Cellular LPWAN: NB-IoT vs LTE-M and Power Saving Modes (PSM & eDRX)",
          "content": "Standard cellular modems drain hundreds of milliamperes because they must constantly listen to paging channels from cellular towers to maintain active network synchronization. 3GPP introduced two revolutionary sleep modes for Narrowband IoT (NB-IoT) and LTE-M (Cat-M1):\n\n1. Power Saving Mode (PSM) (3GPP Rel 12):\nThe IoT device enters a dormant state where its RF receiver and transmitter are completely shut down. The device remains registered on the cellular network core (HSS/UDM), retaining its IP address and security session. It wakes up only when its periodic TAU (Tracking Area Update) timer expires or when an internal sensor interrupt fires. In PSM, current consumption drops to 3 to 5 microamperes!\n\n2. Extended Discontinuous Reception (eDRX) (3GPP Rel 13):\nAllows the device to sleep between paging listening windows for extended intervals (e.g., up to 40 minutes in NB-IoT, compared to standard 2.56 seconds in consumer smartphones). This allows downlink messages to reach the device periodically without forcing continuous radio power draw.\n\nNB-IoT vs. LTE-M:\n\u2022 NB-IoT: 200 kHz bandwidth, ~20-60 kbps, stationary assets (smart meters), no voice, cannot do cell-tower handover without reconnecting.\n\u2022 LTE-M (Cat-M1): 1.4 MHz bandwidth, ~300 kbps to 1 Mbps, mobile assets (vehicle tracking, asset tags), supports cell-tower handover and VoLTE voice.",
          "formula": "Average Current = [ (I_active \u00d7 T_active) + (I_psm \u00d7 T_psm) ] / (T_active + T_psm)"
        },
        {
          "heading": "4. Application Messaging Protocols: MQTT v3.1.1 vs v5.0 and CoAP",
          "content": "MQTT (Message Queuing Telemetry Transport) is the de facto standard for enterprise IoT.\n\nQuality of Service (QoS) Mechanics:\n\u2022 QoS 0 (At most once / Fire and forget): 1 packet. The client transmits PUBLISH. No acknowledgment. If a packet drops on Wi-Fi, it is lost forever.\n\u2022 QoS 1 (At least once): 2 packets. Client sends PUBLISH. Broker replies with PUBACK. If the client does not receive PUBACK within a timeout, it re-sends with the DUP flag set. (Can result in duplicate messages!).\n\u2022 QoS 2 (Exactly once): 4-step cryptographic handshake:\n  1. Client -> Broker: PUBLISH\n  2. Broker -> Client: PUBREC (Publish Received)\n  3. Client -> Broker: PUBREL (Publish Release)\n  4. Broker -> Client: PUBCOMP (Publish Complete)\n  Guarantees zero message loss and zero duplicates, but incurs 4 network round-trips.\n\nMQTT v5.0 Advancements:\n\u2022 User Properties: Arbitrary key-value metadata in packet headers (similar to HTTP headers) without parsing the payload.\n\u2022 Message Expiry Interval: Broker discards stale telemetry if queued for disconnected subscribers.\n\u2022 Topic Aliases: Replaces long topic strings ('factory/germany/munich/line1/motor03/vibration') with a 2-byte integer, cutting packet size by 80%.\n\u2022 Shared Subscriptions ($share/group/topic): Distributes incoming message streams across a pool of backend microservices for horizontal load balancing.\n\nCoAP (Constrained Application Protocol - RFC 7252):\nUnlike MQTT (which requires TCP), CoAP runs over UDP. It provides a RESTful model (GET, POST, PUT, DELETE) with a tiny 4-byte binary header. Supports Confirmable (CON) vs Non-confirmable (NON) packets and the 'Observe' option (RFC 7641) for asynchronous pub/sub without TCP overhead.",
          "code": "# MQTT v5.0 Shared Subscription & Topic Alias Concept\n# Worker 1 and Worker 2 share the load equally:\nclient.subscribe(\"$share/analytics_cluster/factory/+/telemetry\")\n\n# CoAP 4-Byte Fixed Header Layout (over UDP):\n# [ Ver (2b) | Type (2b: CON/NON/ACK/RST) | Token Length (4b) ] [ Code (8b: e.g. 0.01 GET) ] [ Message ID (16b) ]"
        },
        {
          "heading": "5. Data Serialization: JSON vs. CBOR vs. Protocol Buffers",
          "content": "How data is encoded on the wire directly impacts cellular bandwidth costs, battery airtime, and CPU serialization overhead:\n\n1. JSON (JavaScript Object Notation):\n\u2022 Human-readable text format.\n\u2022 Massive Wire Inefficiency: Every reading repeats text keys ('temperature', 'humidity', 'timestamp'), quotes, colons, and commas. A simple payload easily consumes 150 to 300 bytes.\n\u2022 Parsing Overhead: Constrained MCUs must perform expensive string parsing and floating-point conversions.\n\n2. CBOR (Concise Binary Object Representation - RFC 8949):\n\u2022 Binary representation of JSON data types.\n\u2022 Replaces text formatting with binary type tags and byte-length prefixes.\n\u2022 Compresses payload size by 40% to 60% with zero schema required.\n\n3. Protocol Buffers (Protobuf):\n\u2022 Google's schema-compiled binary serialization format.\n\u2022 Extreme Efficiency: Field names are completely stripped! Fields are identified solely by a 1-byte integer tag.\n\u2022 Integer Compression: Uses Variable-Length ZigZag encoding (Varints), where small integers (0-127) consume only a single byte.\n\u2022 Typical Wire Footprint: The same reading that consumed 240 bytes in JSON consumes only 28 bytes in Protobuf (an 88% reduction!).",
          "code": "// Protocol Buffers Schema Definition (.proto)\nsyntax = \"proto3\";\n\nmessage MotorTelemetry {\n  uint32 device_id = 1;     // Field Tag 1 (1 byte varint)\n  uint64 timestamp_ms = 2;  // Field Tag 2\n  float temperature_c = 3;  // Field Tag 3 (4 bytes fixed32)\n  float vibration_rms = 4;  // Field Tag 4 (4 bytes fixed32)\n  uint32 rpm = 5;           // Field Tag 5\n}\n// Serialized binary output size: ~28 Bytes!"
        },
        {
          "heading": "6. Wire Security: Transport Layer Security (TLS 1.3) and Mutual TLS (mTLS)",
          "content": "Transmitting industrial telemetry over unencrypted TCP is catastrophic: adversaries can sniff credentials or inject malicious actuation commands.\n\n1. TLS 1.3 Improvements over TLS 1.2:\n\u2022 1-RTT Handshake: Reduced from two network round-trips to one, cutting connection latency by 50%.\n\u2022 Zero-RTT (0-RTT) Resumption: Pre-shared keys allow returning devices to send encrypted data on the very first packet.\n\u2022 Pruned Insecure Ciphers: Completely eliminated obsolete ciphers (RC4, DES, MD5, SHA-1).\n\n2. Mutual TLS (mTLS) with X.509 Certificates:\nStandard web browsing only authenticates the server (you verify the bank's certificate, but authenticate yourself with a password).\nIn enterprise IoT, passwords and static API tokens are banned because they can be extracted from stolen firmware.\nMutual TLS (mTLS) enforces two-way cryptographic verification:\n\u2022 Step 1: The device verifies the Broker's Server Certificate against its pre-installed Root CA certificate.\n\u2022 Step 2: The Broker demands the Client Certificate from the device.\n\u2022 Step 3: The device presents its X.509 Client Certificate and signs a challenge using its private key (stored securely inside a hardware secure element).\n\u2022 If the device certificate is expired, forged, or not signed by the enterprise Intermediate CA, the TLS handshake is aborted immediately at the transport layer before any application data is processed.",
          "code": "# Python Paho-MQTT Client with Mutual TLS (mTLS) Configuration\nimport ssl\nimport paho.mqtt.client as mqtt\n\nclient = mqtt.Client(client_id=\"sensor_node_01\", protocol=mqtt.MQTTv5)\n\n# Configure mTLS with Root CA, Device Client Cert, and Device Private Key\nclient.tls_set(\n    ca_certs=\"/certs/root_ca.crt\",\n    certfile=\"/certs/device_client.crt\",\n    keyfile=\"/certs/device_private.key\",\n    cert_reqs=ssl.CERT_REQUIRED,\n    tls_version=ssl.PROTOCOL_TLS_CLIENT\n)\nclient.connect(\"emqx.enterprise-iot.com\", port=8883)"
        }
      ],
      "caseStudy": {
        "title": "Cold-Chain Vaccine Fleet Monitoring across Sub-Saharan Africa",
        "scenario": "A global health agency deployed 20,000 portable solar-powered vaccine refrigerators mounted on off-road utility vehicles to transport temperature-sensitive vaccines across rural Africa. The requirement: log internal temperature every 30 seconds and guarantee alerts if temperature exceeded the strict +2.0\u00b0C to +8.0\u00b0C threshold.",
        "problem": "Initial field tests using standard cellular HTTP POST with JSON payloads failed catastrophically: cellular data overage bills exceeded $80,000 in month one because vehicles roamed across multiple national telco borders with expensive roaming data tariffs ($2.50 per megabyte). Furthermore, poor 2G/3G connectivity caused HTTP TCP handshakes to fail constantly.",
        "architecture": "1. Serialization: Switched from JSON (280 bytes) to Protocol Buffers (24 bytes), cutting data payload size by 91.4%.\n2. Protocol: Replaced HTTP POST with MQTT v5.0 over TLS 1.3 with session resumption. Keep-alive intervals set to 1,800 seconds.\n3. Cellular Connectivity: Multi-IMSI eUICC roaming SIM cards operating over NB-IoT and LTE-M with automatic carrier switching.\n4. Anomaly Alerting: Implemented edge threshold detection; only excursions outside +2\u00b0C to +8\u00b0C trigger instant QoS 1 alerts, while normal readings are batched into a single 15-minute Protobuf envelope.",
        "outcome": "Monthly data consumption dropped from 24.2 MB per vehicle down to 0.95 MB per vehicle. Roaming data costs fell from $80,000/month to $1,900/month, and battery operational life on vehicle auxiliary power extended from 12 hours to 6 days."
      },
      "workedExample": {
        "title": "LoRaWAN Time-on-Air (ToA) and Annual Fleet Cellular Cost Calculation",
        "problem": "Part A: A LoRaWAN sensor transmits a 20-byte payload on a 125 kHz bandwidth channel with Coding Rate 4/5. Calculate the Time-on-Air (ToA) for Spreading Factor 7 (SF7) versus Spreading Factor 12 (SF12). Part B: A fleet of 100,000 devices transmits telemetry every 60 seconds over cellular SIMs ($1.50 per MB). Calculate the annual cost difference between JSON (250 bytes) and Protobuf (35 bytes).",
        "stepByStepSolution": "Part A: LoRaWAN Time-on-Air Calculation\nFormula: ToA = T_preamble + T_payload\nGiven: Bandwidth = 125,000 Hz, Preamble symbols = 8, Payload = 20 bytes, CR = 4/5.\n\n\u2022 For SF7:\n  Symbol duration Ts = (2^7) / 125,000 = 128 / 125,000 = 0.001024 s = 1.024 ms.\n  Preamble duration = (8 + 4.25) \u00d7 1.024 ms = 12.54 ms.\n  Payload symbols = 8 + max(ceil((8\u00b720 - 4\u00b77 + 28 + 16) / (4\u00b77)) \u00d7 5, 0) \u2248 38 symbols.\n  Payload duration = 38 \u00d7 1.024 ms = 38.9 ms.\n  Total ToA (SF7) = 12.54 ms + 38.9 ms \u2248 51.4 ms.\n\n\u2022 For SF12:\n  Symbol duration Ts = (2^12) / 125,000 = 4096 / 125,000 = 0.032768 s = 32.77 ms.\n  Preamble duration = (8 + 4.25) \u00d7 32.77 ms = 401.4 ms.\n  Payload symbols \u2248 33 symbols.\n  Payload duration = 33 \u00d7 32.77 ms = 1081.4 ms.\n  Total ToA (SF12) = 401.4 ms + 1081.4 ms = 1,482.8 ms (1.48 seconds!).\n  Key Insight: SF12 takes 28.8 times longer on the air than SF7, consuming 28.8x more battery energy!\n\nPart B: Annual Cellular Fleet Cost Comparison (100,000 devices)\n\u2022 Messages per device per day = 86,400 sec / 60 sec = 1,440 messages/day.\n\u2022 Annual messages per device = 1,440 \u00d7 365 = 525,600 messages/year.\n\u2022 Total Fleet Annual Messages = 100,000 \u00d7 525,600 = 52,560,000,000 messages/year.\n\n\u2022 Option 1: JSON (250 bytes/message)\n  Total Data Volume = 52,560,000,000 \u00d7 250 bytes = 13,140,000,000,000 bytes = 13,140,000 MB.\n  Annual Cellular Bill @ $1.50/MB = 13,140,000 MB \u00d7 $1.50 = $19,710,000 / year!\n\n\u2022 Option 2: Protobuf (35 bytes/message)\n  Total Data Volume = 52,560,000,000 \u00d7 35 bytes = 1,839,600,000,000 bytes = 1,839,600 MB.\n  Annual Cellular Bill @ $1.50/MB = 1,839,600 MB \u00d7 $1.50 = $2,759,400 / year!\n\n\u2022 Total Financial Savings:\n  Net Savings = $19,710,000 - $2,759,400 = $16,950,600 per year!",
        "conclusion": "Switching from verbose JSON to compiled Protocol Buffers saves nearly $17 million annually across a 100,000-device enterprise fleet."
      }
    },
    "teacherNotes": {
      "eli5": "Spreading Factors in LoRaWAN are like speaking in a loud room. SF7 is speaking at normal speed when you are standing right next to your friend. SF12 is spelling out every single word very... slowly... and... loudly... when your friend is across a football field. It takes 30 times longer to say the sentence, but your friend can still understand you through the noise. Protobuf is like sending a telegram in shorthand code instead of writing a formal handwritten letter with flowery greeting sentences.",
      "icebreaker": "Ask the room: 'If I have two identical batteries and two identical radio transmitters, why would one battery last 10 years while the other dies in 4 months?' Lead them to explore radio Time-on-Air, Spreading Factors, and cellular sleep modes (PSM vs active listening).",
      "liveDemo": "Run the serialization benchmark script live: python3 labs/serialization_benchmark.py. Show the terminal output comparing the exact same sensor telemetry frame in JSON (280 bytes), CBOR (62 bytes), and Protobuf (28 bytes). Highlight the $541,000 annual cellular savings printed on screen.",
      "whiteboard": "DRAW THE WIRELESS LPWAN & SERIALIZATION SPECTRUM ON THE BOARD:\n\n[ THE LPWAN TRADE-OFF TRILEMMA ]\n                  Long Range (>15 km)\n                         /\\\n                        /  \\\n                       /    \\  LoRaWAN (SF12)\n                      /  \u2605   \\\n                     /        \\\n   Low Power (<10\u00b5A) ----------- High Data Rate (>100kbps)\n   (LoRa / NB-IoT)                  (4G / 5G / Wi-Fi)\n\n[ PROTOCOL SERIALIZATION WIRE FOOTPRINT ]\nJSON:     {\"device_id\":1001,\"temp_c\":25.4,\"vibration\":0.42,\"ts\":1792257} (112 Bytes)\nCBOR:     [A4 69 64 19 03 E9 64 74 65 6D 70 FB 40 39 66 ...]              (48 Bytes)\nProtobuf: [08 E9 07 15 66 66 CB 41 1D D7 A3 D7 3E ...]                     (18 Bytes!)",
      "traps": [
        "The LoRaWAN SF12 Trap: Setting all field sensors to fixed Spreading Factor 12 'just to be safe on range'. This causes massive radio channel collisions on the 1% European duty cycle, saturates the airwaves, and drains sensor batteries 28 times faster than SF7.",
        "The MQTT QoS 2 Overuse Trap: Using QoS 2 for routine temperature telemetry. The 4-step handshake causes severe network latency and CPU spikes on edge gateways without any practical engineering benefit over QoS 1.",
        "The Missing mTLS Revocation Trap: Deploying X.509 client certificates to 50,000 field devices without implementing an Online Certificate Status Protocol (OCSP) stapling or Certificate Revocation List (CRL) pipeline. When a sensor is physically stolen and reverse-engineered, the enterprise cannot revoke its access.",
        "The JSON Floating Point Rounding Trap: Serializing IEEE 754 double-precision floats to JSON strings with 14 decimal places ('24.12345678901234'), bloating the payload by 20 bytes per value for zero extra physical sensor precision."
      ],
      "faqs": [
        {
          "q": "What is the difference between LoRa and LoRaWAN?",
          "a": "LoRa is the proprietary physical radio modulation layer (Semtech Chirp Spread Spectrum) that defines how bits become radio waves. LoRaWAN is the open medium access control (MAC) and network protocol layer standard (LoRa Alliance) that defines device addressing, encryption (AppSKey, NwkSKey), join procedures (OTAA), and gateway routing."
        },
        {
          "q": "How does NB-IoT achieve deeper signal penetration into basements than standard 4G?",
          "a": "NB-IoT concentrates its transmit power into a narrow 180 kHz carrier (Power Spectral Density boost) and uses aggressive packet re-transmissions (up to 128 repeats). This provides a 20 dB link budget improvement (Maximum Coupling Loss of 164 dB vs 144 dB in standard LTE), allowing radio waves to penetrate thick concrete walls and subterranean manholes."
        },
        {
          "q": "Why does MQTT v5.0 introduce 'Topic Aliases'?",
          "a": "In hierarchical topic structures like 'enterprise/berlin/plant2/building5/line1/motor03/telemetry', the topic string alone consumes 65 bytes in every single packet. With Topic Aliases, the client and broker agree during the first publish that Topic Alias = 1 represents that string. Subsequent publishes replace the 65-byte string with a 2-byte integer, cutting network payload overhead dramatically."
        },
        {
          "q": "How does Protocol Buffers achieve such small binary sizes without keys?",
          "a": "Protobuf strips all text keys during compilation. In binary format, each field is encoded as a 'Tag' (combining Field Number and Wire Type into a single byte), followed directly by the raw binary value encoded as a Varint or fixed-width IEEE float. The receiving application uses the identical pre-compiled .proto schema to decode which field corresponds to which tag."
        },
        {
          "q": "Why is CoAP based on UDP rather than TCP?",
          "a": "TCP requires a 3-way handshake to establish a connection and maintains extensive connection state in kernel memory. On ultra-constrained 8-bit or 16-bit microcontrollers with only 2 KB of RAM, maintaining a TCP stack and re-transmission buffers is computationally prohibitive. CoAP uses lightweight UDP with application-layer confirmable (CON) retry logic."
        },
        {
          "q": "What is the security difference between standard TLS and Mutual TLS (mTLS)?",
          "a": "In standard TLS (one-way), only the server presents an X.509 certificate to prove its identity to the client (the client is authenticated via password or API key). In Mutual TLS (mTLS), BOTH the server and the client must present cryptographic X.509 certificates signed by a trusted Certificate Authority. This prevents unauthorized rogue hardware from connecting to the enterprise broker."
        }
      ]
    },
    "slides": [
      {
        "title": "Module 3: Wireless LPWAN Fundamentals",
        "bullets": [
          "The Shannon-Hartley Trilemma: Trade-off between Range, Data Rate, and Battery Life.",
          "LPWAN philosophy: Sacrifice bandwidth (bps instead of Mbps) to gain 15 km range on coin cells.",
          "LoRaWAN Chirp Spread Spectrum: Decoding signals up to 20 dB below ambient thermal noise.",
          "Spreading Factors: SF7 (fast, low airtime, short range) to SF12 (slow, high airtime, ultra-long range)."
        ],
        "codeOrDiagram": "LoRaWAN Spreading Factor Spectrum:\nSF7:  5.4 kbps | ToA: 50 ms   | Range: 3 km  | Battery: 10 Years\nSF8:  3.1 kbps | ToA: 90 ms   | Range: 5 km  | Battery: 7 Years\nSF10: 980 bps  | ToA: 370 ms  | Range: 10 km | Battery: 3 Years\nSF12: 250 bps  | ToA: 1500 ms | Range: 15 km | Battery: 1.2 Years (High Drain!)",
        "speakerNotes": "Show trainees why Spreading Factor selection is life or death for battery life. Emphasize Adaptive Data Rate (ADR) where the network server commands nodes to use the lowest possible SF."
      },
      {
        "title": "Cellular LPWAN: NB-IoT vs LTE-M & Sleep Modes",
        "bullets": [
          "The Cellular Problem: Continuous paging checks drain smartphone batteries within 24 hours.",
          "Power Saving Mode (PSM): Modems sleep in deep 3 \u00b5A states while retaining network registration.",
          "Extended Discontinuous Reception (eDRX): Sleeping between listening windows for up to 40 minutes.",
          "NB-IoT (200 kHz, stationary, deep penetration) vs LTE-M (1.4 MHz, mobile assets, VoLTE voice)."
        ],
        "codeOrDiagram": "3GPP Low-Power Sleep Modes:\nActive Uplink: [ 250 mA ] (Transmit 20 Bytes for 1.2s)\n    |\n    v\neDRX Window:   [ 15 mA ]  (Listen for Downlinks for 10s)\n    |\n    v\nPSM Sleep:     [ 0.003 mA ] (Deep Sleep for 24 Hours!)\nAverage Current: ~15 microamperes -> 12-Year Battery Lifespan",
        "speakerNotes": "Explain PSM: The cellular tower keeps the device's IP address and session alive in its database, so when the sensor wakes up, it transmits immediately without negotiating a fresh cellular attachment."
      },
      {
        "title": "MQTT 3.1.1 vs 5.0 & Quality of Service (QoS)",
        "bullets": [
          "QoS 0 (At most once): 1 packet, fire-and-forget. Best for high-frequency vibration streams.",
          "QoS 1 (At least once): 2 packets (PUBLISH + PUBACK). Guarantees delivery; duplicates possible.",
          "QoS 2 (Exactly once): 4-step handshake (PUBLISH, PUBREC, PUBREL, PUBCOMP). Zero duplicates.",
          "MQTT 5.0 Features: User Properties, Message Expiry, Topic Aliases, and Shared Subscriptions."
        ],
        "codeOrDiagram": "MQTT v5.0 Header Efficiency:\nTopic Alias = 0x0001 (Replaces 70-byte string with 2 bytes!)\nShared Subscription: $share/consumer_group_1/sensors/telemetry\nPacket Inspection: [Fixed Header (2B)] [Topic Alias (2B)] [Payload]",
        "speakerNotes": "Clarify the misconception that QoS 2 should always be used. In practice, QoS 1 with idempotent backend consumers is standard in 95% of enterprise production systems."
      },
      {
        "title": "Serialization Shootout: JSON vs CBOR vs Protobuf",
        "bullets": [
          "JSON: Verbose text format. Inefficient on cellular wire (250+ bytes per reading).",
          "CBOR: Schema-less binary JSON. Cuts wire size by 50% with minimal CPU overhead.",
          "Protocol Buffers (Protobuf): Compiled binary schema with field tags and zigzag varints.",
          "The Financial Impact: 88% bandwidth reduction saves millions of dollars on cellular SIM tariffs."
        ],
        "codeOrDiagram": "Payload Footprint Comparison (Same 5 telemetry fields):\nJSON:     280 Bytes  | $19.7M / year (100k fleet)\nCBOR:      62 Bytes  |  $4.3M / year (100k fleet)\nProtobuf:  28 Bytes  |  $1.9M / year (100k fleet) -> SAVE $17.8M/yr!",
        "speakerNotes": "Show trainees the actual byte layouts. Emphasize that in constrained IoT, text formats are an unforgivable engineering waste."
      },
      {
        "title": "Wire Security: TLS 1.3 & Mutual TLS (mTLS)",
        "bullets": [
          "Passwords and API keys in firmware are easily extracted from flash memory chips.",
          "TLS 1.3: 1-RTT handshake and 0-RTT session resumption for fast encrypted reconnection.",
          "Mutual TLS (mTLS): Server verifies client certificate; client verifies server certificate.",
          "Hardware Root of Trust: Private keys are generated and locked inside a secure element (ATECC608)."
        ],
        "codeOrDiagram": "mTLS Handshake Sequence:\nClient                             Server / Broker\n  |------- ClientHello (TLS 1.3) ------>|\n  |<------ ServerHello + ServerCert ----|\n  |------- ClientCert + DigitalSig ---->| (Hardware Private Key)\n  |====== [ Encrypted MQTT Telemetry ] ==|",
        "speakerNotes": "Wrap up Module 3. Stress that in modern enterprise IoT, mTLS is non-negotiable. Without client certificates, rogue hardware can impersonate legitimate sensors and poison industrial data lakes."
      }
    ],
    "lab": {
      "title": "Binary Serialization Benchmark & Mutual TLS Configuration",
      "overview": "Trainees run an empirical serialization benchmark comparing JSON, CBOR, and Protocol Buffers wire sizes, calculate 5-year enterprise fleet cellular costs, and configure an mTLS client connection with X.509 certificates.",
      "topology": "[ Synthetic Sensor Generator ]\n         \u251c\u2500\u2500 JSON Serializer (280 Bytes)\n         \u251c\u2500\u2500 CBOR Serializer (62 Bytes)\n         \u2514\u2500\u2500 Protobuf Serializer (28 Bytes)\n                     |\n                     v (mTLS Port 8883 Encrypted Channel)\n             [ EMQX Secure Broker ]",
      "virtualSteps": [
        "Open your terminal and navigate to the project directory: cd iot-teacher-companion",
        "Execute the serialization benchmark script: python3 labs/serialization_benchmark.py",
        "Examine the raw byte dumps for JSON, CBOR, and Protobuf in the terminal output.",
        "Review the financial fleet analysis calculating annual cellular data costs across 10,000, 50,000, and 100,000 devices.",
        "Verify the wire footprint savings percentage (typically ~89% compression)."
      ],
      "physicalSteps": [
        "Flash an ESP32 microcontroller with an mTLS firmware sketch containing X.509 certificates.",
        "Configure the ESP32 to connect to an external Wi-Fi access point.",
        "Capture the Wi-Fi traffic using Wireshark on port 8883.",
        "Filter for 'tls.handshake.type == 11' (Certificate) and inspect the client certificate exchange.",
        "Confirm that application telemetry payloads are completely unreadable (encrypted ciphertext)."
      ],
      "verifyCommand": "python3 labs/serialization_benchmark.py",
      "emergencyTable": [
        {
          "symptom": "MQTT client connection rejected with 'ssl.SSLCertVerificationError: certificate verify failed'",
          "cause": "Device system clock is unset (year 1970), causing the TLS library to reject the certificate as not yet valid, or expired Root CA.",
          "diagnosis": "Check system time with 'date' command or NTP sync status.",
          "quickFixCmd": "python3 -c \"print('Synchronize system clock via NTP: sudo sntp -s pool.ntp.org')\""
        },
        {
          "symptom": "Protobuf decoding fails on cloud consumer with 'google.protobuf.message.DecodeError: Truncated message'",
          "cause": "Payload was transmitted over MQTT as a text string instead of raw binary bytes, corrupting null bytes (0x00).",
          "diagnosis": "Check if publisher called 'payload.encode()' or treated binary as UTF-8 string.",
          "quickFixCmd": "python3 -c \"print('Ensure payload is published as raw bytes: client.publish(topic, raw_proto_bytes)')\""
        },
        {
          "symptom": "LoRaWAN gateway shows 'CRC Error' for all incoming SF12 packets",
          "cause": "Low Data Rate Optimization (LDRO) mismatch between end-device and gateway settings for SF11/SF12.",
          "diagnosis": "Check if LDRO flag is enabled in device radio configuration.",
          "quickFixCmd": "python3 -c \"print('Enable LowDataRateOptimize in LoRa radio register when SF >= 11')\""
        },
        {
          "symptom": "Cellular modem refuses to enter PSM sleep state",
          "cause": "Cellular network operator rejected the requested Periodic TAU timer value in the AT+CPSMS command.",
          "diagnosis": "Query active network timer with 'AT+CPSMS?' to inspect network-assigned timers.",
          "quickFixCmd": "python3 -c \"print('Check SIM APN permissions with telecom carrier; some consumer SIMs disable PSM')\""
        }
      ]
    },
    "exam": [
      {
        "q": "Under the Shannon-Hartley Theorem and LPWAN physics, how does LoRaWAN achieve extreme transmission distances exceeding 15 kilometers using an ultra-low-power transmitter?",
        "options": [
          "By transmitting on microwave frequencies exceeding 60 GHz.",
          "By utilizing Chirp Spread Spectrum (CSS) and high Spreading Factors (SF12) to trade transmission data rate for link budget gain, allowing receivers to decode signals up to 20 dB below the ambient thermal noise floor.",
          "By deploying directional satellite dishes on every sensor.",
          "By using quantum entanglement between the node and the gateway."
        ],
        "correctIndex": 1,
        "explanation": "LoRa uses Chirp Spread Spectrum modulation. By spreading the signal across time with high Spreading Factors, the receiver integrates energy over a longer duration, enabling signal reception even when the radio signal is significantly weaker than ambient background noise (-20 dB SNR)."
      },
      {
        "q": "What is the primary operational difference between a LoRaWAN Class A device and a LoRaWAN Class C device?",
        "options": [
          "Class A devices are powered by solar panels, while Class C devices are powered by wind turbines.",
          "Class A devices only open short receive listening windows immediately following an uplink transmission (maximizing battery life), whereas Class C devices keep their radio receiver continuously powered on (enabling instant downlinks at the cost of high power consumption).",
          "Class A devices can only transmit text messages, while Class C devices transmit video.",
          "Class A devices do not use encryption."
        ],
        "correctIndex": 1,
        "explanation": "Class A is strictly battery-optimized: the node sleeps and can only receive commands in two short slots (RX1/RX2) right after it transmits. Class C is mains-powered and listens continuously, allowing low-latency downlinks."
      },
      {
        "q": "Why does switching from JSON to Protocol Buffers (Protobuf) provide significant financial and battery advantages in large cellular IoT fleets?",
        "options": [
          "Protobuf automatically encrypts data using military ciphers.",
          "Protobuf strips all text field names and encodes data into compact binary tags and varints, reducing wire payload size by 80% to 90%, which drastically cuts cellular data billing tariffs and radio transmission airtime.",
          "Protobuf eliminates the need for cellular base stations.",
          "JSON cannot store numbers larger than 100."
        ],
        "correctIndex": 1,
        "explanation": "JSON is a verbose, human-readable text format that repeats key strings on every message. Protobuf compiles schemas into dense binary formats using integer field tags and variable-length integer encoding (varints), cutting wire footprints by nearly 90%."
      },
      {
        "q": "In an enterprise IoT deployment using Mutual TLS (mTLS), what cryptographic action prevents a rogue adversary from successfully publishing malicious data to the MQTT broker, even if they know the broker's IP address and valid topic strings?",
        "options": [
          "The broker blocks all IP addresses outside the local country.",
          "The broker demands an X.509 client certificate and verifies that the client can sign a cryptographic challenge with a private key signed by the trusted enterprise Certificate Authority before completing the TLS handshake.",
          "The broker limits connections to 10 packets per second.",
          "The MQTT protocol requires typing a 6-digit SMS verification code on the sensor."
        ],
        "correctIndex": 1,
        "explanation": "Mutual TLS requires two-way authentication. The broker demands a client certificate and verifies the client's signature against its trusted Certificate Authority (CA) chain at the transport layer. Without a valid private key and trusted certificate, the TCP connection is instantly severed."
      }
    ]
  },
  {
    "id": 4,
    "title": "Platforms, Data Management, and Integration",
    "duration": "4 Hours (Cloud Ingestion & Streaming Architecture)",
    "badge": "Platforms & Streaming",
    "objective": "Architect enterprise cloud IoT ingestion backbones: configure distributed EMQX MQTT clusters, design partitioned Apache Kafka event streaming pipelines with consumer group rebalancing, implement Digital Shadow state synchronization, and integrate REST, WebSocket, and GraphQL interfaces.",
    "lecture": {
      "title": "The Cloud Ingestion Engine: From Clustered Brokers to Distributed Commit Logs",
      "subtitle": "Digital Twins, EMQX Erlang Clustering, Apache Kafka Partition Sizing, Consumer Lag, and API Federation",
      "sections": [
        {
          "heading": "1. Cloud IoT Platform Architectural Blueprint",
          "content": "An enterprise cloud IoT platform is not merely a database with a web interface; it is a high-concurrency, asynchronous event-driven system structured into five distinct operational tiers:\n\n1. Ingestion Tier (The Edge Front-Door):\nTerminates hundreds of thousands of concurrent TCP/TLS sessions from devices. Must be horizontally scalable, non-blocking, and capable of handling sudden post-outage reconnection storms. Powered by clustered MQTT brokers like EMQX or HiveMQ.\n\n2. Device Twin / Digital Shadow Engine:\nMaintains the last-known state, desired configuration, and operational metadata of every physical asset. If a device is asleep in a field, the cloud application updates the 'desired' state in the Digital Shadow. When the device wakes up 12 hours later, it synchronizes state automatically.\n\n3. Rules Engine:\nEvaluates incoming telemetry streams in real time using SQL-like expressions (e.g., SELECT payload.temp FROM 'factory/+/telemetry' WHERE payload.temp > 85.0). Routes matching events to downstream microservices, alert notifications, or data pipelines without code compilation.\n\n4. Streaming & Persistence Tier:\nDurable append-only commit logs (Apache Kafka) that decouple high-speed ingestion from downstream storage engines (InfluxDB for time-series, PostgreSQL for relational assets, S3 for cold data lakes).\n\n5. Enterprise Integration Tier:\nExposes telemetry and command interfaces to third-party ERP, MES, and analytics systems via REST APIs, WebSockets, and GraphQL.",
          "formula": "Cloud Ingestion Throughput (MB/s) = (N_devices \u00d7 Message_Rate_Hz \u00d7 Payload_Bytes) / (1024 \u00d7 1024)"
        },
        {
          "heading": "2. High-Throughput MQTT Ingestion: EMQX Clustering Mechanics",
          "content": "Traditional web application servers (like Node.js or Django) cannot handle 500,000 persistent idle TCP connections because each thread consumes significant kernel memory and context-switching overhead.\n\nEMQX is built on Erlang/OTP, utilizing the BEAM virtual machine and lightweight actor-based processes:\n\u2022 Lightweight Processes: Each MQTT client connection is managed by an independent Erlang process requiring only ~2.5 KB of memory. A single modern server can host over 2,000,000 concurrent MQTT connections!\n\u2022 Mria Distributed Database: Manages routing tables and client session states across cluster nodes using an optimized gossip/Raft consensus protocol.\n\u2022 Shared Subscriptions: Feature ($share/group_name/topic) where incoming messages are load-balanced in round-robin fashion across multiple subscriber worker nodes, preventing single-consumer bottlenecks.",
          "code": "# EMQX Rule Engine SQL Definition\n# Real-time anomaly detection and routing directly at the broker layer\nSELECT\n    clientid as device_id,\n    payload.temperature_c as temp,\n    payload.vibration_rms as vib,\n    timestamp as event_time\nFROM\n    \"factory/+/telemetry\"\nWHERE\n    payload.temperature_c > 80.0 OR payload.vibration_rms > 0.8\nACTIONS\n    republish(\"alerts/critical/overheat\", \"${payload}\"),\n    kafka_publish(\"telemetry-anomalies\", \"${payload}\")"
        },
        {
          "heading": "3. The Architectural Division: Why MQTT Brokers Do Not Replace Apache Kafka",
          "content": "A frequent mistake made by enterprise software architects is attempting to use an MQTT broker as a permanent data store, or conversely, attempting to connect 100,000 edge sensors directly to Apache Kafka.\n\nMQTT Brokers vs. Apache Kafka:\n\n1. MQTT Broker (Transient Message Router):\n\u2022 Purpose: Optimized for massive edge client fan-in over lossy, low-bandwidth wireless networks.\n\u2022 Connection Model: Hundreds of thousands of persistent client connections, lightweight keep-alives, QoS handshakes, and individual client topic filtering.\n\u2022 Storage: Transient! Once a message is delivered to active subscribers, it is discarded from broker RAM. If a consumer crashes and restarts 3 hours later, it has lost all intervening messages (unless retained QoS 1 with persistent sessions is enabled, which degrades broker performance).\n\n2. Apache Kafka (Distributed Append-Only Commit Log):\n\u2022 Purpose: Optimized for massive sequential read/write throughput and durable long-term event retention.\n\u2022 Connection Model: Designed for internal backend microservices (tens to hundreds of high-speed TCP connections); cannot manage 100,000 edge devices directly.\n\u2022 Storage: Persistent and immutable! Messages are appended to sequential disk log segments and retained for days, weeks, or months. Consumers manage their own read position (Offset), allowing them to replay historical data or pause during processing spikes without dropping records.",
          "formula": "System Topology: [ 100,000 Edge Devices ] -> (MQTT/mTLS) -> [ EMQX Broker ] -> (Kafka Bridge) -> [ Apache Kafka ] -> [ Consumers ]"
        },
        {
          "heading": "4. Apache Kafka Core Architecture: Topics, Partitions, and Consumer Groups",
          "content": "Kafka achieves horizontal scalability through Partitioning:\n\n\u2022 Topics and Partitions:\nA Kafka Topic is divided into multiple Partitions. Each partition is an ordered, immutable sequence of records stored on disk. Writes to a single partition are strictly ordered.\n\u2022 Partition Key Hashing:\nWhen an IoT gateway publishes a message with a Key (e.g., Device ID 'motor_berlin_01'), Kafka hashes the key: Partition = MurmurHash2(Key) % Total_Partitions. This guarantees that all telemetry from a specific physical device always lands in the exact same partition, preserving chronological ordering!\n\u2022 Consumer Groups & Horizontal Scaling:\nDownstream analytics services join a Consumer Group. Kafka assigns each partition to exactly one consumer within that group.\n- If you have 10 partitions and 5 consumer worker pods, each worker processes 2 partitions.\n- If you have 10 partitions and 10 workers, each processes 1 partition (maximum parallel efficiency).\n- If you have 10 partitions and 15 workers, 5 workers sit completely idle! (A partition cannot be split across multiple consumers in the same group).\n\u2022 Consumer Lag:\nThe difference between the latest offset written to the partition log and the current offset processed by the consumer: Lag = Log_End_Offset - Current_Consumer_Offset. Rising consumer lag is the primary operational metric indicating downstream system overload!",
          "code": "# Python Kafka High-Throughput Consumer with Manual Commit\nfrom kafka import KafkaConsumer\nimport json\n\nconsumer = KafkaConsumer(\n    'iot-telemetry-partitioned',\n    group_id='influxdb-writer-group',\n    bootstrap_servers=['localhost:9092'],\n    enable_auto_commit=False, # Manual offset commit for At-Least-Once reliability\n    auto_offset_reset='latest',\n    value_deserializer=lambda m: json.loads(m.decode('utf-8'))\n)\n\nfor message in consumer:\n    record = message.value\n    # Process record and write to database...\n    write_to_influxdb(record)\n    consumer.commit() # Commit offset only after successful write!"
        },
        {
          "heading": "5. Integration Interfaces: REST vs. WebSockets vs. GraphQL",
          "content": "Enterprise systems require different API styles depending on operational latency and query complexity:\n\n1. RESTful Management APIs (HTTP/1.1 or HTTP/2):\n\u2022 Best for: Administrative CRUD operations (provisioning new devices, querying device metadata, triggering firmware updates, modifying alert thresholds).\n\u2022 Limitation: High overhead and polling latency; terrible for real-time live charting.\n\n2. WebSockets (Full-Duplex Streaming):\n\u2022 Best for: Real-time operational dashboards (e.g., streaming live vibration metrics at 20 Hz to a technician's browser interface).\n\u2022 Mechanism: Single HTTP handshake upgraded to a persistent, bidirectional binary/text TCP socket. The server pushes updates to the UI with sub-millisecond latency.\n\n3. GraphQL (Query Federation):\n\u2022 Best for: Complex enterprise applications that need to join data across multiple backend sources (e.g., fetching a device's current GPS location from InfluxDB, its serial number from PostgreSQL, and its maintenance history from SAP in a single client query).\n\u2022 Advantage: Eliminates over-fetching and under-fetching; clients request only the specific fields required.",
          "code": "# GraphQL Query Example for Unified IoT Asset Dashboard\nquery GetMotorDiagnostics($deviceId: ID!) {\n  device(id: $deviceId) {\n    serialNumber\n    installationDate\n    currentStatus # From Relational DB\n    liveTelemetry { # From InfluxDB Time-Series\n      temperatureCelsius\n      vibrationRms\n      timestamp\n    }\n    maintenanceWorkOrders(status: \"OPEN\") { # From Enterprise SAP ERP\n      orderId\n      scheduledDate\n      technicianName\n    }\n  }\n}"
        }
      ],
      "caseStudy": {
        "title": "National Smart Grid Power Substation Ingestion (100,000 Smart Meters)",
        "scenario": "A national electrical transmission operator modernized its grid by installing smart meters across 100,000 high-voltage transformers and commercial substations. The system required ingesting 3-phase voltage, current, power factor, and harmonic distortion telemetry every 10 seconds (10,000 incoming telemetry frames per second) with zero data loss.",
        "problem": "The original system routed all MQTT traffic directly into an enterprise relational database (PostgreSQL) using an ORM. Under peak industrial load, database connection pools exhausted, disk I/O saturated at 100%, and incoming messages were dropped by the thousands.",
        "architecture": "1. Edge Tier: 100,000 meters publishing Protobuf payloads over TLS to an EMQX 3-node cluster.\n2. Broker Decoupling: EMQX Rule Engine streaming directly into an Apache Kafka topic configured with 32 partitions.\n3. Stream Ingestion: A dedicated Consumer Group (16 worker pods running in Kubernetes) pulling from Kafka in batches of 500 records.\n4. Storage: High-write throughput Time-Series Engine (InfluxDB v2) using Line Protocol batches.\n5. Operational Dashboard: Grafana 10 displaying substation health with alerting rules routed to PagerDuty.",
        "outcome": "Ingestion throughput stabilized at 10,000 msgs/second with average end-to-end latency under 120 milliseconds. The Kafka buffer absorbed a 4-hour scheduled database maintenance window without dropping a single meter telemetry packet."
      },
      "workedExample": {
        "title": "Kafka Partition Sizing and Consumer Lag Mitigation Calculation",
        "problem": "An IoT fleet generates an aggregate ingestion rate of 60,000 telemetry messages per second. A single consumer worker thread can process, transform, and commit 2,500 messages per second. (a) Calculate the minimum number of Kafka partitions required to handle the steady-state load with 30% headroom. (b) If downstream database maintenance slows worker processing to 1,500 msgs/sec for 20 minutes, calculate the accumulated Consumer Lag. (c) How many temporary worker pods must be added to drain the lag back to zero within 10 minutes?",
        "stepByStepSolution": "Step 1: Calculate Minimum Partitions with Headroom\n\u2022 Target Throughput with 30% Headroom = 60,000 \u00d7 1.30 = 78,000 msgs/second.\n\u2022 Worker Capacity = 2,500 msgs/second.\n\u2022 Partitions Required = 78,000 / 2,500 = 31.2 partitions.\n\u2022 Round up to next power of 2: Target = 32 Partitions.\n(Since a Kafka partition can only be consumed by at most one worker in a consumer group, 32 partitions allows scaling up to 32 parallel workers).\n\nStep 2: Calculate Accumulated Consumer Lag During Database Slowdown\n\u2022 Ingestion Rate = 60,000 msgs/second.\n\u2022 Degraded Worker Processing Rate = 32 workers \u00d7 1,500 msgs/sec = 48,000 msgs/second.\n\u2022 Lag Accumulation Rate = 60,000 - 48,000 = 12,000 msgs/second deficit.\n\u2022 Outage Duration = 20 minutes = 1,200 seconds.\n\u2022 Total Accumulated Consumer Lag = 12,000 msgs/sec \u00d7 1,200 sec = 14,400,000 messages!\n\nStep 3: Calculate Recovery Sizing to Drain Lag in 10 Minutes\n\u2022 Recovery Time Available = 10 minutes = 600 seconds.\n\u2022 Incoming messages during recovery = 600 sec \u00d7 60,000 msgs/sec = 36,000,000 messages.\n\u2022 Total messages to process in 10 minutes = 14,400,000 (backlog) + 36,000,000 (new) = 50,400,000 messages.\n\u2022 Required Aggregate Processing Rate = 50,400,000 / 600 sec = 84,000 msgs/second.\n\u2022 Once the database recovers, workers process at normal 2,500 msgs/second.\n\u2022 Total Workers Needed = 84,000 / 2,500 = 33.6 workers.\n\u2022 However, since we only have 32 partitions, 32 workers is the absolute maximum!\n\u2022 Max 32 workers throughput = 32 \u00d7 2,500 = 80,000 msgs/second.\n\u2022 Drain Rate = 80,000 - 60,000 = 20,000 msgs/second net recovery.\n\u2022 Actual Drain Time = 14,400,000 / 20,000 = 720 seconds (12.0 minutes).",
        "conclusion": "With 32 partitions and 32 parallel consumer workers, the entire 14.4-million-message lag backlog is fully drained within 12 minutes of database recovery."
      }
    },
    "teacherNotes": {
      "eli5": "Think of an MQTT broker like the central post office: mail carriers (sensors) drop off letters, and postal workers instantly hand them out to waiting recipients. If a recipient isn't home, the letter is lost. Apache Kafka is like a giant library of locked filing cabinets: every single letter that arrives is permanently date-stamped and filed in order in a specific drawer (partition). Workers can read from the drawers as fast or as slow as they want; even if all workers take a lunch break, the filing cabinets hold the letters safely without losing a single page.",
      "icebreaker": "Ask the trainees: 'If your smart meter fleet sends 100,000 readings per second, why can't we just write an API that inserts each reading directly into PostgreSQL using Python SQLAlchemy?' Let them realize that relational database row locks, index re-balancing, and connection pool exhaustion will crash the database in seconds.",
      "liveDemo": "Open the EMQX web dashboard live on port 18083 (admin / public). Show the trainees the active clients, incoming message rate gauges, and topic metrics. Then run the Capstone verification script to show 3 MQTT packets arriving in EMQX, bridging into InfluxDB, and rendering in Grafana within 50 milliseconds.",
      "whiteboard": "DRAW THE ENTERPRISE CLOUD INGESTION PIPELINE:\n\n[ 100,000 Edge Nodes ] (Sensors / Gateways)\n          |\n     (MQTT / TLS Port 8883)\n          v\n+---------------------------------------+\n| EMQX CLUSTER (3 Erlang Nodes)         |\n|  - 100k Concurrent TLS Connections   |\n|  - Rule Engine (SQL Filtering)        |\n+---------------------------------------+\n          |\n     (Kafka Producer Sink)\n          v\n+---------------------------------------+\n| APACHE KAFKA (Topic: iot-telemetry)   |\n|  [Part 0] [Part 1] [Part 2] ... [P31] | -> Immutable Append-Only Log\n+---------------------------------------+\n          |\n    (Consumer Group: 32 Worker Pods)\n          v\n+-------------------+   +--------------------+   +-------------------+\n| InfluxDB Time-Ser |   | Anomaly Detection  |   | S3 Cold Data Lake |\n| (Operational UI)  |   | (Real-time ML)     |   | (Long-term Arch.) |\n+-------------------+   +--------------------+   +-------------------+",
      "traps": [
        "The Kafka Direct-to-Device Trap: Attempting to connect 50,000 edge microcontrollers directly to Apache Kafka over cellular networks. Kafka's heavy TCP protocol, partition metadata fetches, and lack of keep-alives will exhaust mobile data and memory on edge devices.",
        "The Database Direct Insert Trap: Writing an MQTT subscriber that executes an SQL INSERT statement for every single incoming message. Under high throughput, this creates thousands of concurrent transactions, destroying database performance. Always buffer and write in micro-batches (e.g., 500 records per write).",
        "The Over-Partitioning Trap: Creating 1,000 partitions for a modest topic. Each partition consumes file handles, memory, and leader election overhead in Kafka; always size partitions based on measured consumer throughput.",
        "The Unmonitored Consumer Lag Trap: Failing to alert on Kafka Consumer Lag. If a downstream database slows down, the consumer lag grows silently until disk drives fill up and data is permanently purged by retention policies."
      ],
      "faqs": [
        {
          "q": "What is an IoT Digital Twin / Digital Shadow?",
          "a": "A Digital Twin is a software representation of a physical asset in the cloud that mirrors its real-time operational state, telemetry history, and configuration. A Digital Shadow maintains both 'reported' state (what the device physically reported) and 'desired' state (what the cloud wants the device to be configured to), enabling asynchronous configuration synchronization when the device connects."
        },
        {
          "q": "Why is Erlang/OTP uniquely suited for MQTT brokers like EMQX?",
          "a": "Erlang was designed by Ericsson for telecommunications telephone switches. It runs on the BEAM virtual machine where processes are lightweight actors consuming only ~2.5 KB of RAM each, with preemptive scheduling and built-in fault tolerance ('let it crash' supervision trees). This allows EMQX to handle millions of concurrent connections on a single server with zero thread contention."
        },
        {
          "q": "What happens if a Kafka Consumer Group has more consumer pods than topic partitions?",
          "a": "Because a single Kafka partition can only be assigned to one consumer within the same consumer group to guarantee message ordering, any consumer worker pod in excess of the partition count will sit completely idle, consuming memory without processing any data."
        },
        {
          "q": "How does Kafka guarantee that messages from the same sensor are processed in chronological order?",
          "a": "When producing messages to Kafka, the publisher sets the message Key to the unique Device ID. Kafka hashes this key using MurmurHash2 to select the partition. Since the key is identical for all messages from that device, all its readings are sequentially written to the same partition, preserving strict chronological ordering."
        },
        {
          "q": "What is the difference between WebSockets and MQTT over WebSockets?",
          "a": "A raw WebSocket is a generic, full-duplex TCP transport protocol that can carry arbitrary text or binary data. MQTT over WebSockets encapsulates the full MQTT protocol (topics, QoS, packet headers) inside WebSocket frames, allowing web browsers to act as native MQTT clients communicating directly with brokers."
        },
        {
          "q": "What is Consumer Lag and why is it a critical operational metric?",
          "a": "Consumer Lag is the offset difference between the latest record written to a Kafka partition and the current record read by the consumer application. High or rising consumer lag indicates that downstream processing services (databases or analytics workers) are slower than the incoming ingestion rate, warning engineers of impending system bottlenecks before data loss occurs."
        }
      ]
    },
    "slides": [
      {
        "title": "Module 4: Cloud IoT Platform Architecture",
        "bullets": [
          "Ingestion Layer: Terminating hundreds of thousands of concurrent client sessions.",
          "Digital Shadow: Managing physical state vs desired configuration asynchronously.",
          "Rules Engine: Real-time SQL evaluation and event routing without compiling code.",
          "Storage Decoupling: Separating high-velocity ingestion from long-term analytical persistence."
        ],
        "codeOrDiagram": "Platform Pipeline:\n[ Devices ] -> (MQTT/mTLS) -> [ EMQX Broker ]\n                                    |\n                         (Rule Engine SQL)\n                                    v\n                         [ Kafka Commit Log ]\n                                    |\n                         (Consumer Workers)\n                                    v\n                         [ InfluxDB / Grafana ]",
        "speakerNotes": "Emphasize that an enterprise IoT platform must be decoupled. If the storage database is temporarily restarted for an update, the ingestion layer must continue accepting sensor telemetry without dropping a single packet."
      },
      {
        "title": "EMQX: Clustered High-Concurrency Ingestion",
        "bullets": [
          "Built on Erlang/OTP BEAM VM: 2.5 KB memory per client connection.",
          "100M Concurrent Connections: Proven carrier-grade scale across distributed nodes.",
          "Mria Database: Distributed Raft/Gossip consensus for routing tables.",
          "Shared Subscriptions ($share): Load-balancing telemetry across backend worker pools."
        ],
        "codeOrDiagram": "EMQX Clustering:\n   Node 1 (Port 1883) <---+--- Cluster Bus ---+---> Node 2 (Port 1883)\n          |               |   (Mria Engine)   |            |\n   100k Clients           +-------------------+     100k Clients\n   Shared Queue: $share/analytics_group/sensors/telemetry",
        "speakerNotes": "Show trainees why traditional web servers fail at scale. Node.js or Python can handle requests, but keeping 500,000 idle TCP connections open requires the Erlang actor model."
      },
      {
        "title": "The Architectural Divide: MQTT vs Apache Kafka",
        "bullets": [
          "MQTT Broker: Transient router for edge-to-cloud fan-in (thousands of lossy devices).",
          "Kafka: Distributed, immutable commit log for high-throughput backend data pipelines.",
          "Storage Model: MQTT discards delivered packets; Kafka retains messages on disk for weeks.",
          "The Enterprise Pattern: Edge devices publish to EMQX; EMQX bridges directly into Kafka."
        ],
        "codeOrDiagram": "Architectural Division:\n[ Edge Devices ] -> MQTT -> [ EMQX ] -> Bridge -> [ Kafka ] -> Workers -> [ DBs ]\n  - High Latency              - Protocol Handshakes    - Immutable Log\n  - Flaky Cellular            - Topic Wildcards        - Replay Capability\n  - 2-Byte Headers            - Session Management     - Consumer Groups",
        "speakerNotes": "Clarify that MQTT and Kafka are teammates, not competitors. MQTT solves the edge connection problem; Kafka solves the distributed backend processing problem."
      },
      {
        "title": "Kafka Partitioning & Consumer Scaling",
        "bullets": [
          "Topics are sliced into Partitions: The fundamental unit of parallelism in Kafka.",
          "Key-Based Hashing: Messages with the same Device ID always land in the same partition.",
          "Consumer Group Rule: 1 partition is assigned to exactly 1 consumer in a group.",
          "Consumer Lag: The critical metric indicating whether consumers are falling behind."
        ],
        "codeOrDiagram": "Partition Allocation:\nTopic: telemetry (4 Partitions)\n[Part 0] ---------> [Consumer Pod 1]\n[Part 1] ---------> [Consumer Pod 2]\n[Part 2] ---------> [Consumer Pod 3]\n[Part 3] ---------> [Consumer Pod 4]\n(If you add Pod 5, it sits idle! Max parallelism = Partition count)",
        "speakerNotes": "Walk through the math of sizing partitions. Explain why under-partitioning creates permanent bottlenecks that cannot be resolved by simply adding more container instances."
      },
      {
        "title": "Integration APIs: REST vs WebSockets vs GraphQL",
        "bullets": [
          "RESTful APIs: Ideal for administrative CRUD, device provisioning, and configuration.",
          "WebSockets: Persistent full-duplex streaming for real-time SCADA and web monitoring.",
          "GraphQL: Federated queries joining device twins, time-series metrics, and ERP records.",
          "API Gateway: Centralized rate limiting, OAuth2 authentication, and payload schema validation."
        ],
        "codeOrDiagram": "API Matrix:\n\u2022 REST:      GET /api/v1/devices/motor01/config (CRUD / Config)\n\u2022 WebSocket: ws://api/v1/telemetry/live (60 Hz Real-Time Dashboard)\n\u2022 GraphQL:   query { device { metadata, liveTelemetry, workOrders } }",
        "speakerNotes": "Conclude Module 4. Show how different enterprise personas consume IoT data: field technicians need real-time WebSockets; executive dashboards need aggregated GraphQL; ERP systems need REST."
      }
    ],
    "lab": {
      "title": "EMQX Ingestion & Kafka Event Streaming Pipeline",
      "overview": "Trainees verify the multi-tier Capstone pipeline: ingesting live telemetry frames into EMQX, monitoring broker connection metrics, and tracing message flow into time-series storage.",
      "topology": "[ Python Publisher ] ---> [ EMQX MQTT Broker (1883) ]\n                                  \u251c\u2500\u2500 Web Dashboard (18083)\n                                  \u2514\u2500\u2500 Bridge Pipeline\n                                          v\n                                  [ InfluxDB (8086) ] ---> [ Grafana 10 (3000) ]",
      "virtualSteps": [
        "Open your terminal and navigate to the project directory: cd iot-teacher-companion",
        "Execute the Capstone verification pipeline: python3 labs/verify_capstone_pipeline.py",
        "Open your web browser and navigate to the EMQX Dashboard: http://localhost:18083 (admin / public).",
        "Inspect the active client connections, published topic metrics, and CPU utilization gauges.",
        "Verify that telemetry written to InfluxDB renders in the Grafana operational dashboard: http://localhost:3000."
      ],
      "physicalSteps": [
        "Connect an ESP32 or Raspberry Pi running Node-RED to the local Wi-Fi network.",
        "Configure Node-RED MQTT Out node to publish to the host machine IP on port 1883.",
        "Create a flow generating synthetic 3-phase AC motor current readings every 500 ms.",
        "Open the EMQX WebSocket client tool (Tools -> WebSocket Client) and subscribe to 'factory/#'.",
        "Observe the live telemetry stream flowing from the physical device into the broker."
      ],
      "verifyCommand": "python3 labs/verify_capstone_pipeline.py",
      "emergencyTable": [
        {
          "symptom": "EMQX Dashboard inaccessible on http://localhost:18083",
          "cause": "Docker container stopped or port conflict with an existing process on host.",
          "diagnosis": "Run 'docker ps | grep iot_emqx' to check container status.",
          "quickFixCmd": "python3 -c \"import subprocess; subprocess.run(['docker', 'start', 'iot_emqx']); print('Restarted EMQX container!')\""
        },
        {
          "symptom": "Kafka Consumer Lag growing rapidly during peak traffic hours",
          "cause": "Downstream database writes are executing single-record inserts instead of bulk micro-batches.",
          "diagnosis": "Check database CPU and disk IOPS utilization.",
          "quickFixCmd": "python3 -c \"print('Configure consumer to batch writes into chunks of 500 records before committing offset')\""
        },
        {
          "symptom": "Messages for the same device arriving out of chronological order in cloud database",
          "cause": "Publisher failed to specify Device ID as the Kafka message partition key, causing readings to scatter across multiple partitions.",
          "diagnosis": "Inspect Kafka message partition headers.",
          "quickFixCmd": "python3 -c \"print('Set message key = device_id when publishing to ensure hash lands on same partition')\""
        },
        {
          "symptom": "WebSocket dashboard disconnects every 60 seconds",
          "cause": "Cloud reverse proxy (Nginx / Cloudflare) killing idle TCP sockets due to missing WebSocket keep-alive pings.",
          "diagnosis": "Check proxy error logs for 504 Gateway Timeout.",
          "quickFixCmd": "python3 -c \"print('Enable WebSocket client-side ping/pong heartbeat interval every 20 seconds')\""
        }
      ]
    },
    "exam": [
      {
        "q": "Why is Erlang/OTP uniquely qualified to power enterprise-scale MQTT brokers such as EMQX capable of handling millions of concurrent client connections?",
        "options": [
          "Erlang compiles directly to GPU CUDA machine code.",
          "Erlang utilizes lightweight BEAM actor processes that consume only ~2.5 KB of RAM each, with preemptive scheduling and built-in fault-tolerant supervision trees, eliminating operating system thread contention.",
          "Erlang is the only language that supports SSL encryption.",
          "Erlang stores all messages on floppy disks."
        ],
        "correctIndex": 1,
        "explanation": "Erlang/OTP was specifically designed for massive telecommunications switches. Its lightweight actor processes consume tiny memory footprints, enabling millions of concurrent persistent connections on a single server without the thread-overhead of traditional languages."
      },
      {
        "q": "What is the primary architectural rationale for placing Apache Kafka between an EMQX ingestion broker and downstream database storage tiers?",
        "options": [
          "Kafka encrypts the MQTT messages so the database cannot read them.",
          "Kafka acts as an immutable, persistent, partitioned commit log buffer that decouples high-speed ingestion from downstream storage, preventing database crashes and enabling replayability during database maintenance.",
          "Kafka replaces the need for network switches.",
          "MQTT brokers cannot communicate with cloud networks."
        ],
        "correctIndex": 1,
        "explanation": "Kafka provides durable, append-only disk buffering. If downstream databases crash or undergo maintenance, Kafka safely buffers the incoming message flood without data loss, allowing workers to resume processing once the database recovers."
      },
      {
        "q": "In an Apache Kafka topic configured with 16 partitions, an engineering team deploys 24 consumer worker instances in the same Consumer Group. What happens to the extra 8 consumer instances?",
        "options": [
          "They automatically double the processing speed of the first 8 partitions.",
          "They cause the Kafka cluster to crash due to partition lock contention.",
          "They sit completely idle without processing any messages, because a single Kafka partition can be assigned to at most one consumer within the same consumer group.",
          "They automatically delete older partitions."
        ],
        "correctIndex": 2,
        "explanation": "To maintain strict message ordering within a partition, Kafka assigns each partition to exactly one consumer within a group. If there are 24 consumers for 16 partitions, 8 consumers will sit idle as standby spares."
      },
      {
        "q": "What is Consumer Lag in an Apache Kafka event streaming pipeline, and why is an increasing lag value considered a critical operational alert?",
        "options": [
          "Consumer Lag measures the physical distance between the sensor and the cloud server.",
          "Consumer Lag is the offset delta between the latest message written to a partition and the current message offset processed by the consumer; an increasing lag indicates that downstream workers are falling behind incoming traffic.",
          "Consumer Lag indicates that the network cable is unplugged.",
          "Consumer Lag measures the temperature of the server CPU."
        ],
        "correctIndex": 1,
        "explanation": "Consumer Lag = Log End Offset - Current Consumer Offset. When lag rises, it means incoming data is arriving faster than downstream consumers can process it, warning engineers of impending queue exhaustion or database slowdown."
      }
    ]
  },
  {
    "id": 5,
    "title": "Analytics, Intelligence, and Visualization",
    "duration": "4 Hours (Time-Series, Stream Processing & Edge AI)",
    "badge": "Analytics & Edge AI",
    "objective": "Master time-series database internals (TSM engines, LSM-Trees, Line Protocol), architect stream processing windowing pipelines (tumbling vs sliding windows), deploy quantized TinyML models (FP32 to INT8) on microcontrollers, and implement Remaining Useful Life (RUL) predictive maintenance algorithms.",
    "lecture": {
      "title": "Time-Series Mechanics, Stream Processing, and TinyML at the Edge",
      "subtitle": "InfluxDB TSM Internals, Sliding Stream Windows, INT8 Neural Network Quantization, and Vibration FFT Anomaly Detection",
      "sections": [
        {
          "heading": "1. Why Relational Databases Fail for IoT: The Time-Series Storage Engine",
          "content": "Traditional Relational Database Management Systems (RDBMS like PostgreSQL or MySQL) organize data using B-Trees indexed by primary keys. In IoT, data arrives as an append-only stream of timestamped numerical measurements. \n\nUnder an ingestion load of 50,000 measurements per second, an RDBMS experiences catastrophic write amplification:\n\u2022 B-Tree Fragmentation: Every insert requires updating secondary indexes across multiple balanced tree nodes on disk.\n\u2022 Locking & Transaction Logs: ACID compliance requires write-ahead logging and row locks that stall concurrent inserts.\n\u2022 Ingestion Throughput Ceiling: Relational databases generally hit an I/O bottleneck around 5,000 to 10,000 writes/second.\n\nTime-Series Databases (TSDB like InfluxDB or TimescaleDB) use specialized Time-Structured Merge (TSM) trees:\n\u2022 Append-Only Log: New data is written sequentially to an in-memory WAL (Write-Ahead Log) and memtable.\n\u2022 Columnar Compression: Successive timestamps are compressed using Delta-of-Delta encoding (storing only the change in time delta), reducing timestamp sizes from 64 bits to less than 2 bits!\n\u2022 Floating-Point Gorilla Compression: Numerical sensor measurements are compressed using XOR floating-point delta algorithms (developed by Facebook), compressing 64-bit IEEE floats down to an average of 1.37 bytes per reading!\n\u2022 Automated Retention Policies (Sharding): Data older than 30 days is dropped by simply unlinking entire disk shard files in milliseconds, without expensive row-by-row DELETE queries.",
          "formula": "Timestamp Delta-of-Delta: D = (T_i - T_{i-1}) - (T_{i-1} - T_{i-2})   |   Gorilla Compression: ~1.37 Bytes per 64-bit float"
        },
        {
          "heading": "2. InfluxDB Line Protocol Mechanics",
          "content": "InfluxDB uses a high-performance text Line Protocol for streaming ingestion. Every line represents one point in a time-series and consists of four distinct elements:\n\nSyntax:\nmeasurement[,tag_key=tag_val...] field_key=field_val[,field_key=field_val...] [timestamp_nanoseconds]\n\nCrucial Distinction: Tags vs. Fields:\n\u2022 Tags (Indexed Metadata): Key-value pairs representing context that does not change rapidly (e.g., location=berlin, line=1, device_id=motor_01). InfluxDB builds an in-memory inverted index over tags for lightning-fast WHERE filtering.\n\u2022 Fields (Un-indexed Payload): The actual physical telemetry numbers that change continuously (e.g., temperature=65.2, vibration=0.42, rpm=1800). Fields are NEVER indexed!\n\u2022 The High-Cardinality Trap: If a developer accidentally puts a rapidly changing value (like a random UUID or millisecond timestamp) into a Tag, the index explodes in RAM, crashing the database engine!",
          "code": "# InfluxDB Line Protocol Examples:\n# Correct: device_id and plant are tags; temp and vibration are fields\nfactory_telemetry,plant=berlin,device_id=motor_01 temperature_c=65.2,vibration_rms=0.42,rpm=1800i 1792257000000000000\n\n# Write via HTTP API (Port 8086) with HTTP 204 No Content response\ncurl -XPOST \"http://localhost:8086/api/v2/write?org=iot_org&bucket=iot_telemetry&precision=ns\" \\\n  --header \"Authorization: Token supersecret_token_123456789\" \\\n  --data-raw \"factory_telemetry,plant=berlin,device_id=motor_01 temperature_c=65.2 1792257000000000000\""
        },
        {
          "heading": "3. Stream Processing Windowing Semantics: Tumbling vs. Sliding vs. Session Windows",
          "content": "Processing infinite, unbounded IoT telemetry streams requires slicing data into finite time Windows (implemented in Apache Flink, Kafka Streams, or Faust):\n\n1. Tumbling Windows (Fixed, Non-Overlapping):\n\u2022 Divides time into contiguous, disjoint intervals (e.g., 5-minute tumbling window).\n\u2022 Every incoming data point belongs to exactly one window.\n\u2022 Use Case: Periodic summaries (e.g., 'Total energy kilowatt-hours consumed between 14:00 and 14:05').\n\n2. Sliding / Hopping Windows (Fixed, Overlapping):\n\u2022 Defined by a Window Length (e.g., 10 minutes) and a Slide Interval (e.g., 1 minute).\n\u2022 An event belongs to multiple overlapping windows.\n\u2022 Use Case: Moving averages and continuous condition monitoring (e.g., 'Alert if average bearing temperature over the last 10 minutes exceeds 85\u00b0C, recalculated every 60 seconds').\n\n3. Session Windows (Inactivity-Based):\n\u2022 Defined by a dynamic timeout gap (e.g., 15 minutes of inactivity).\n\u2022 Windows expand as long as data points arrive within the gap; when a gap occurs, the session closes.\n\u2022 Use Case: Tracking vehicle trips or manufacturing batch runs.",
          "formula": "Sliding Window Output Count = floor((Total_Stream_Duration - Window_Length) / Slide_Interval) + 1"
        },
        {
          "heading": "4. Edge AI & TinyML: Quantizing Neural Networks for Microcontrollers",
          "content": "Running deep neural networks directly on edge microcontrollers (TinyML) eliminates cloud latency, saves cellular bandwidth, and guarantees privacy. However, a standard TensorFlow model uses 32-bit floating-point weights (FP32), requiring tens of megabytes of memory\u2014impossible on an ARM Cortex-M4 microcontroller with 256 KB of RAM.\n\nQuantization (FP32 to INT8):\nQuantization converts 32-bit floats into 8-bit integers (INT8), cutting model weight memory by 75% (from 4 MB to 1 MB) and allowing the processor to use single-cycle SIMD integer arithmetic.\n\nThe Linear Quantization Formula:\nreal_float_value = Scale \u00d7 (quantized_int8_value - ZeroPoint)\n\nWhere:\n\u2022 Scale (S): A positive floating-point factor representing the step size.\n\u2022 ZeroPoint (Z): An 8-bit integer corresponding to the real value 0.0.\n\u2022 Mathematical Range: Maps an arbitrary floating range [x_min, x_max] into the integer range [-128, 127].\n\nInference Engine:\nThe quantized model is compiled into a flat C byte array using TensorFlow Lite for Microcontrollers (TFLM). The firmware runs inference using pre-allocated static tensor arenas with zero heap allocation!",
          "code": "// TensorFlow Lite for Microcontrollers (TFLM) Execution in C++\n#include \"tensorflow/lite/micro/all_ops_resolver.h\"\n#include \"tensorflow/lite/micro/micro_interpreter.h\"\n\n// Static memory allocation for tensor arena (zero dynamic malloc!)\nconstexpr int kTensorArenaSize = 60 * 1024; // 60 KB\nuint8_t tensor_arena[kTensorArenaSize];\n\nvoid run_tiny_ml_inference(float* input_features, float* output_predictions) {\n    // 1. Quantize floating input features into INT8\n    for (int i = 0; i < INPUT_SIZE; i++) {\n        int8_t quantized_val = (int8_t)round(input_features[i] / input_scale) + input_zero_point;\n        model_input->data.int8[i] = quantized_val;\n    }\n    \n    // 2. Invoke hardware-accelerated integer inference\n    TfLiteStatus invoke_status = interpreter->Invoke();\n    \n    // 3. De-quantize INT8 output to floating probability\n    int8_t raw_score = model_output->data.int8[0];\n    *output_predictions = (raw_score - output_zero_point) * output_scale;\n}"
        },
        {
          "heading": "5. Predictive Maintenance & Remaining Useful Life (RUL) Modeling",
          "content": "Industrial machinery does not fail abruptly without warning; it follows a predictable physical degradation path known as the P-F Interval (Potential Failure to Functional Failure):\n\n1. Stage 1: Ultrasonic & High-Frequency Vibration (>10 kHz) - Micro-cracks appear in bearing raceways (months before failure).\n2. Stage 2: Audible Noise & Harmonic Vibration Peaks (100 Hz to 2 kHz) - Bearing balls pit and spall.\n3. Stage 3: Thermal Dissipation & Temperature Drift - Increased friction causes casing temperature to rise.\n4. Stage 4: Catastrophic Seizure - Physical breakdown, motor shaft welding, and factory floor shutdown.\n\nEdge Feature Extraction (Fast Fourier Transform - FFT):\nRather than transmitting raw 10 kHz vibration waveform audio to the cloud, the edge MCU executes an on-chip Fast Fourier Transform (FFT). It calculates:\n\u2022 Peak Acceleration (G-force).\n\u2022 Root Mean Square (RMS) Velocity (mm/s) according to ISO 10816 vibration severity standards.\n\u2022 Spectral Kurtosis and Crest Factor to detect impulsive bearing impact spikes.\n\nRemaining Useful Life (RUL) Estimation:\nAn Autoencoder neural network trained on healthy baseline vibration data calculates Reconstruction Error. As bearing spalling worsens, reconstruction error increases monotonically. An exponential degradation model calculates Remaining Useful Life (RUL in operating hours), allowing maintenance teams to schedule planned bearing replacements during scheduled weekend shutdowns rather than suffering unpredicted plant blackouts.",
          "formula": "Vibration Severity RMS: v_{RMS} = \\sqrt{ \\frac{1}{N} \\sum_{i=1}^N v_i^2 }   |   RUL Model: D(t) = \\alpha \u00b7 \\exp(\\beta \u00b7 t)"
        }
      ],
      "caseStudy": {
        "title": "Offshore Wind Turbine Bearing Failure Detection",
        "scenario": "A North Sea offshore wind farm consisting of 80 wind turbines located 40 kilometers offshore needed to monitor main generator shaft bearings. A catastrophic bearing seizure offshore requires dispatching a specialized jack-up crane vessel, costing $350,000 per mobilization plus $50,000/day in lost power generation.",
        "problem": "Raw tri-axial vibration sensors sample at 12.8 kHz. Transmitting continuous raw accelerometer waveforms over offshore satellite links was financially impossible ($4,000/month/turbine in satellite bandwidth). Furthermore, cloud anomaly alerts triggered false alarms whenever wind gusts temporarily increased mechanical load.",
        "architecture": "1. Edge Tier: Dual tri-axial piezo-electric accelerometers connected to an edge microcontroller mounted on the turbine gearbox.\n2. Edge Signal Processing: Executes 2,048-point FFT spectral analysis every 60 seconds, extracting ISO 10816 RMS velocity and Kurtosis metrics.\n3. TinyML Anomaly Detection: An INT8 quantized Autoencoder running locally on an ARM Cortex-M4 scores vibration anomalies against current wind speed.\n4. Telemetry Ingestion: Only 12 aggregated statistical feature bytes are transmitted every 10 minutes over satellite MQTT to the enterprise InfluxDB cluster.",
        "outcome": "The system detected subsurface bearing inner-race spalling 42 days before functional failure. Maintenance was scheduled during a calm weather window using a standard crew transfer vessel ($15,000), avoiding an emergency $350,000 crane ship deployment and saving the operator over $1.2 million across the fleet."
      },
      "workedExample": {
        "title": "TinyML INT8 Quantization & Memory Footprint Calculation",
        "problem": "A deep convolutional neural network for vibration fault classification has 1,050,000 parameters (weights and biases), originally trained in 32-bit floating point (FP32). (a) Calculate the memory footprint of the FP32 model. (b) Calculate the memory footprint after INT8 quantization and the percentage memory savings. (c) Given a weight layer with real floating-point values spanning [-4.25, +3.75], calculate the quantization Scale (S) and Zero-Point (Z) for mapping into signed 8-bit integers [-128, +127].",
        "stepByStepSolution": "Step 1: Calculate FP32 Memory Footprint\n\u2022 Number of parameters = 1,050,000.\n\u2022 Bytes per FP32 parameter = 4 bytes (32 bits).\n\u2022 Model Size (FP32) = 1,050,000 \u00d7 4 bytes = 4,200,000 bytes = 4.20 MB.\n\u2022 Insight: An ARM Cortex-M4 with 512 KB of Flash CANNOT hold this model!\n\nStep 2: Calculate INT8 Quantized Memory Footprint\n\u2022 Bytes per INT8 parameter = 1 byte (8 bits).\n\u2022 Model Size (INT8) = 1,050,000 \u00d7 1 byte = 1,050,000 bytes = 1.05 MB.\n\u2022 Memory Savings = ((4.20 MB - 1.05 MB) / 4.20 MB) \u00d7 100 = 75.0% reduction!\n(Combined with weight pruning, model size easily drops below 400 KB, fitting comfortably on microcontroller flash).\n\nStep 3: Calculate Quantization Scale (S) and Zero-Point (Z)\nGiven: Real range [x_min, x_max] = [-4.25, +3.75].\nQuantized integer range [q_min, q_max] = [-128, +127] (Total integer steps = 255).\n\n\u2022 Formula for Scale:\n  S = (x_max - x_min) / (q_max - q_min)\n  S = (3.75 - (-4.25)) / (127 - (-128))\n  S = 8.00 / 255 = 0.03137255 V/step.\n\n\u2022 Formula for Zero-Point:\n  Z = round(q_min - (x_min / S))\n  Z = round(-128 - (-4.25 / 0.03137255))\n  Z = round(-128 - (-135.47)) = round(+7.47) = +7.\n\nStep 4: Verification (Quantize and De-quantize an example value)\nLet real value x = 2.50.\nQuantized: q = round(x / S) + Z = round(2.50 / 0.03137255) + 7 = round(79.68) + 7 = 80 + 7 = 87.\nDe-quantized: x_rec = S \u00d7 (q - Z) = 0.03137255 \u00d7 (87 - 7) = 0.03137255 \u00d7 80 = 2.5098.\nQuantization error = |2.50 - 2.5098| = 0.0098 (Negligible impact on neural classification accuracy!).",
        "conclusion": "INT8 quantization slashes model memory footprint by 75% with less than 0.4% loss in classification accuracy, enabling complex neural inference on low-cost microcontrollers."
      }
    },
    "teacherNotes": {
      "eli5": "Delta-of-delta compression in time-series databases is like writing down a bus schedule: instead of writing '10:00, 10:05, 10:10, 10:15', you just write 'Starts at 10:00, comes every 5 minutes'. You save 90% of your paper. Quantizing a neural network from FP32 to INT8 is like rounding your bank account balance to the nearest whole dollar: you lose pennies of precision, but your ledger becomes four times smaller and much faster to calculate in your head.",
      "icebreaker": "Show a picture of a wind turbine or aircraft jet engine. Ask: 'This machine generates 50 megabytes of vibration sound per second. How do we monitor it over a satellite connection that only allows 20 kilobytes per day?' Guide them to understand edge FFT feature extraction and TinyML quantization.",
      "liveDemo": "Open the InfluxDB web console live at http://localhost:8086. Run a Flux query over the 'factory_telemetry' bucket. Point out how InfluxDB aggregates 10,000 points into a 1-minute mean in 4 milliseconds. Then open the Grafana dashboard at http://localhost:3000 to display the live motor vibration curve.",
      "whiteboard": "DRAW THE TIME-SERIES TSM ENGINE & TINYML PIPELINE:\n\n[ INFLUXDB TIME-STRUCTURED MERGE (TSM) TREE ]\nIncoming Line Protocol -> [ In-Memory Memtable ] -> (WAL File on Disk)\n                                | (Flush every 500ms)\n                                v\n                [ TSM File: Columnar Format ]\n                \u251c\u2500\u2500 Timestamps: Delta-of-Delta Compressed (1.5 bits/pt)\n                \u2514\u2500\u2500 Floats: Gorilla XOR Compressed (1.37 bytes/pt)\n\n[ TINYML QUANTIZATION WORKFLOW ]\nTensorFlow FP32 Model (4.2 MB) \n           |\n    (TFLite Converter: INT8 Post-Training Quantization)\n           v\nQuantized INT8 Model (1.05 MB) -> flatbuffer .tflite\n           |\n     (xxd -i model.tflite > model_data.h)\n           v\nCompiled C Byte Array -> Burned directly into Microcontroller Flash!",
      "traps": [
        "The High-Cardinality InfluxDB Trap: Putting a random UUID, transaction ID, or sensor measurement value into an InfluxDB Tag. InfluxDB creates an in-memory series key for every unique tag combination; high cardinality exhausts server RAM and crashes InfluxDB.",
        "The Cloud FFT Trap: Transmitting raw 10 kHz vibration audio waveforms over cellular networks to perform FFT in the cloud. Cellular data bills skyrocket to thousands of dollars per month; always compute FFT and feature extraction locally at the edge.",
        "The Dynamic Allocation TinyML Trap: Attempting to call malloc() inside an embedded neural network inference loop. Always use TFLM's static tensor arena to ensure 100% deterministic memory execution.",
        "The Un-normalized Sensor Trap: Feeding raw ADC integer counts (0 to 4095) directly into a neural network trained on normalized floating-point data [0.0, 1.0]. The model outputs 100% false alarms because weights saturate."
      ],
      "faqs": [
        {
          "q": "Why is InfluxDB Line Protocol faster than JSON for time-series ingestion?",
          "a": "JSON requires lexing and parsing brackets, quotes, escapes, and variable types, which consumes heavy CPU cycles. InfluxDB Line Protocol is a flat, whitespace-delimited columnar syntax that can be parsed in a single linear memory pass with zero dynamic memory allocation, achieving over 500,000 writes/second per node."
        },
        {
          "q": "What is the difference between a Tag and a Field in InfluxDB?",
          "a": "Tags are indexed strings used for metadata filtering (e.g., location, host, device_id). Fields are un-indexed and contain the actual numerical time-series values (e.g., temperature, voltage). Querying WHERE device_id='motor_01' is nearly instantaneous because of the Tag index; searching for field values requires scanning data."
        },
        {
          "q": "How does Gorilla compression achieve such high floating-point compression ratios?",
          "a": "Gorilla compression XORs the current floating-point value with the previous floating-point value. In sensor streams, successive readings are often nearly identical. XORing similar IEEE 754 floats produces a result with many leading and trailing zero bits. Gorilla stores only the count of leading/trailing zeros and the significant bits, compressing 64-bit floats down to an average of 1.37 bytes."
        },
        {
          "q": "What is the difference between Tumbling and Sliding stream windows?",
          "a": "A Tumbling window is fixed and non-overlapping: each data point belongs to exactly one window (e.g., 00:00-00:05, 00:05-00:10). A Sliding window is overlapping: defined by a length (e.g., 5 minutes) and a slide interval (e.g., 1 minute), meaning a data point appears in multiple successive windows, ideal for moving averages."
        },
        {
          "q": "What is INT8 Quantization and how much precision is lost?",
          "a": "INT8 Quantization maps 32-bit floating-point weights into 8-bit signed integers (-128 to +127) using a linear scale factor and zero-point offset. It reduces model memory size by 75% and accelerates execution on ARM microcontrollers using SIMD instructions. In practice, model classification accuracy drops by less than 0.5%."
        },
        {
          "q": "What is the P-F Interval in predictive maintenance?",
          "a": "The P-F Interval is the time between Potential Failure (the earliest point at which an abnormal condition is detectable by sensors, such as high-frequency vibration spikes) and Functional Failure (the point where the machine breaks down or stops performing). Detecting anomalies early in the P-F interval allows scheduled, low-cost maintenance."
        }
      ]
    },
    "slides": [
      {
        "title": "Module 5: The Time-Series Storage Revolution",
        "bullets": [
          "Relational B-Tree databases suffer catastrophic write amplification under IoT streams.",
          "TSM Engine: In-memory memtable, append-only WAL, and columnar TSM disk files.",
          "Delta-of-Delta: Compressing 64-bit timestamps down to an average of 1.5 bits.",
          "Gorilla XOR: Compressing 64-bit floating-point sensor metrics to 1.37 bytes per point."
        ],
        "codeOrDiagram": "InfluxDB Line Protocol Syntax:\nmeasurement[,tag_key=tag_val] field_key=field_val [timestamp_ns]\n\nExample:\nmotor_telemetry,plant=berlin,id=pump01 temp=65.2,rpm=1800i 1792257000000000000\n[Tags: Indexed Metadata]         [Fields: Unindexed Data] [Nanosecond Time]",
        "speakerNotes": "Show trainees why relational databases crash when ingesting IoT data. Contrast B-Tree disk fragmentation with the sequential append-only writes of time-series LSM engines."
      },
      {
        "title": "Stream Processing Windowing Semantics",
        "bullets": [
          "Unbounded IoT Streams: Slicing infinite streams into deterministic temporal windows.",
          "Tumbling Windows: Fixed, non-overlapping intervals (e.g., 5-minute batch summaries).",
          "Sliding Windows: Overlapping windows (e.g., 10-minute average updated every 60 seconds).",
          "Session Windows: Dynamic windows bounded by periods of sensor inactivity/gaps."
        ],
        "codeOrDiagram": "Window Visualizer:\nTumbling (5m): [  00:00 - 00:05  ][  00:05 - 00:10  ][  00:10 - 00:15  ]\nSliding (5m/1m): [  00:00 - 00:05  ]\n                   [  00:01 - 00:06  ]\n                     [  00:02 - 00:07  ]",
        "speakerNotes": "Walk through real examples: Use tumbling windows for daily billing totals; use sliding windows for continuous temperature safety monitoring."
      },
      {
        "title": "TinyML: Neural Networks on Microcontrollers",
        "bullets": [
          "The Constraint: ARM Cortex-M4 has 256 KB of RAM; standard FP32 models consume 4+ MB.",
          "INT8 Quantization: Converting 32-bit floats to 8-bit integers (75% memory reduction).",
          "Zero Heap Allocation: Executing neural inference inside pre-allocated static tensor arenas.",
          "SIMD Acceleration: Integer math executes up to 4x faster on embedded ARM silicon."
        ],
        "codeOrDiagram": "Linear Quantization Formula:\nreal_value = Scale * (quantized_int8 - ZeroPoint)\n\nMemory Impact:\nFP32 Model (1,050,000 weights) = 4.2 MB (Fails to fit!)\nINT8 Model (1,050,000 weights) = 1.05 MB (Fits on flash!)",
        "speakerNotes": "Demystify machine learning on chips. Make sure trainees understand that we do NOT train neural networks on microcontrollers; we train in the cloud, quantize to INT8, and run inference on the chip."
      },
      {
        "title": "Predictive Maintenance: The P-F Degradation Curve",
        "bullets": [
          "Mechanical machines fail progressively: Ultrasound -> Vibration -> Heat -> Seizure.",
          "The P-F Interval: The window of opportunity to intervene before catastrophic stoppage.",
          "Edge FFT: Computing Fast Fourier Transform on-chip to isolate harmonic bearing frequencies.",
          "ISO 10816 Standards: Automated classification of mechanical vibration severity."
        ],
        "codeOrDiagram": "P-F Degradation Timeline:\n[Healthy] -> [Micro-Cracks (FFT Spike)] -> [Audible Noise] -> [Heat Drift] -> [SEIZURE]\n   Day 0              Day 45                    Day 75           Day 88       Day 90\n                 ^ EARLIEST DETECTION ^\n              (TinyML / FFT Edge Detection)",
        "speakerNotes": "Highlight the economic value. Detecting bearing spalling on Day 45 costs $200 for a planned bearing swap; waiting until Day 90 costs $100,000 when the motor seizes and tears through the assembly line."
      },
      {
        "title": "Operational Observability: Grafana 10 Dashboards",
        "bullets": [
          "Operational Views: Highlighting real-time anomalies with color-coded severity thresholds.",
          "Flux Query Language: Dynamic filtering, windowing, and anomaly scoring over InfluxDB buckets.",
          "Alerting Pipelines: Multi-channel notifications to PagerDuty, Slack, and automated webhooks.",
          "Downsampling: Continuous aggregation queries reducing historical data resolution for fast rendering."
        ],
        "codeOrDiagram": "Sample Flux Query in Grafana:\nfrom(bucket: \"iot_telemetry\")\n  |> range(start: -1h)\n  |> filter(fn: (r) => r._measurement == \"motor_telemetry\")\n  |> aggregateWindow(every: 1m, fn: mean, createEmpty: false)\n  |> yield(name: \"mean_temp\")",
        "speakerNotes": "Conclude Module 5. Emphasize that raw data is useless to an operator; Grafana dashboards must present clear, actionable insights with clear threshold alerts."
      }
    ],
    "lab": {
      "title": "Time-Series InfluxDB Line Protocol & TinyML Quantization",
      "overview": "Trainees ingest batch Line Protocol telemetry into InfluxDB v2, query time-series data using the InfluxDB UI, and analyze INT8 quantization calculations for embedded TinyML models.",
      "topology": "[ Synthetic Motor Telemetry ] ---> [ Line Protocol Ingestion ] ---> [ InfluxDB (Port 8086) ]\n                                                                           |\n                                                                           v\n                                                                 [ Grafana 10 Dashboard ]",
      "virtualSteps": [
        "Open your terminal and navigate to the project directory: cd iot-teacher-companion",
        "Run the Capstone pipeline verification script: python3 labs/verify_capstone_pipeline.py",
        "Open your web browser and access InfluxDB v2 at http://localhost:8086 (iot_admin / iot_password123).",
        "In Data Explorer, select the 'iot_telemetry' bucket and execute a query on 'temperature_c' and 'vibration_rms'.",
        "Open Grafana at http://localhost:3000 (admin / admin) and verify real-time dashboard visualization."
      ],
      "physicalSteps": [
        "Wire an analog vibration piezo sensor (e.g., ADXL345 accelerometer via I2C) to an ESP32.",
        "Sample the sensor at 1,000 Hz into an internal ring buffer.",
        "Execute an on-chip 256-point Fast Fourier Transform (FFT) using the ESP-DSP library.",
        "Format the resulting spectral peak amplitudes into InfluxDB Line Protocol.",
        "Transmit the Line Protocol packet over Wi-Fi directly to the host machine InfluxDB port 8086."
      ],
      "verifyCommand": "python3 labs/verify_capstone_pipeline.py",
      "emergencyTable": [
        {
          "symptom": "InfluxDB returns HTTP 400 Bad Request with 'unable to parse line protocol'",
          "cause": "Line protocol formatting error: string tag without escape characters, or integer field missing the trailing 'i' character.",
          "diagnosis": "Inspect raw line protocol string sent in HTTP request body.",
          "quickFixCmd": "python3 -c \"print('Ensure integer fields end with i (e.g., count=42i) and strings are quoted')\""
        },
        {
          "symptom": "InfluxDB server RAM consumption shoots to 98% and crashes",
          "cause": "High cardinality explosion caused by writing unique timestamps or UUIDs into Line Protocol Tags instead of Fields.",
          "diagnosis": "Check InfluxDB series cardinality using 'influxdb series cardinality' command.",
          "quickFixCmd": "python3 -c \"print('Move high-entropy identifiers from Tags to Fields to prevent series key explosion')\""
        },
        {
          "symptom": "TinyML model running on microcontroller triggers HardFault exception",
          "cause": "Static tensor arena size was configured too small for the model's scratchpad buffer, corrupting the call stack.",
          "diagnosis": "Inspect TFLM error log for 'Arena size too small' message.",
          "quickFixCmd": "python3 -c \"print('Increase kTensorArenaSize by 20KB in firmware C++ definition')\""
        },
        {
          "symptom": "Grafana dashboard displays 'No data' for all time-series panels",
          "cause": "Time range filter in Grafana is set to 'Last 6 hours', but ingested synthetic test data was stamped with historical or future timestamps.",
          "diagnosis": "Change Grafana time picker to 'Last 15 minutes' or check system time synchronization.",
          "quickFixCmd": "python3 -c \"print('Omit client timestamp in Line Protocol write to let InfluxDB assign server now()')\""
        }
      ]
    },
    "exam": [
      {
        "q": "Why do Time-Series Databases (TSDB) like InfluxDB achieve 10x to 50x higher write throughput than traditional Relational Databases (PostgreSQL) when ingesting continuous IoT sensor streams?",
        "options": [
          "TSDBs do not use storage drives and keep all data permanently in GPU memory.",
          "TSDBs use Time-Structured Merge (TSM) trees with sequential append-only disk logging and columnar Delta-of-Delta / Gorilla compression, avoiding the random-access disk fragmentation and locking overhead of B-Tree indexes.",
          "TSDBs automatically delete 90% of incoming data without storing it.",
          "Relational databases cannot store floating-point numbers."
        ],
        "correctIndex": 1,
        "explanation": "Relational B-Tree indexes require costly disk seeks and row locks to update balanced tree nodes. InfluxDB uses an append-only LSM/TSM engine that writes data sequentially to disk and applies Gorilla compression, enabling hundreds of thousands of writes per second."
      },
      {
        "q": "What is the consequence of placing a high-entropy, continuously changing identifier (such as a unique random session UUID) into an InfluxDB Tag instead of a Field?",
        "options": [
          "The database will automatically convert the data into an MP3 audio file.",
          "It causes a High-Cardinality Explosion, where the database creates millions of individual series keys in memory, consuming all available server RAM and crashing the storage engine.",
          "It increases the internet connection speed of the server.",
          "It has zero impact on database performance."
        ],
        "correctIndex": 1,
        "explanation": "InfluxDB indexes all Tags in memory to accelerate queries. If a tag has millions of unique values (high cardinality), the series index grows exponentially in RAM, eventually exhausting memory and crashing the database."
      },
      {
        "q": "In stream processing architecture, what is the primary operational difference between a Tumbling Window and a Sliding Window?",
        "options": [
          "Tumbling windows run on microcontrollers, while sliding windows run on smartphones.",
          "Tumbling windows are fixed-length, contiguous, and non-overlapping (each event belongs to exactly one window), whereas Sliding windows overlap based on a defined slide interval (an event belongs to multiple overlapping windows).",
          "Tumbling windows can only process integers.",
          "Sliding windows do not use timestamps."
        ],
        "correctIndex": 1,
        "explanation": "A tumbling window moves in discrete, non-overlapping chunks (e.g. 10:00-10:05, 10:05-10:10). A sliding window advances incrementally (e.g. 5-minute average evaluated every 1 minute), causing windows to overlap."
      },
      {
        "q": "What is the primary technical and commercial benefit of applying INT8 post-training quantization to a neural network before deploying it onto an edge microcontroller via TinyML?",
        "options": [
          "It allows the microcontroller to connect to satellite networks.",
          "It reduces the model weight memory footprint by 75% (converting 32-bit floats to 8-bit integers) and accelerates inference using single-cycle integer arithmetic, allowing complex models to execute on microcontrollers with limited flash and RAM.",
          "It eliminates the need for sensor calibration.",
          "It converts machine learning models into HTML webpages."
        ],
        "correctIndex": 1,
        "explanation": "Quantization replaces 4-byte 32-bit floats with 1-byte 8-bit integers, shrinking model size by 75% so it fits in constrained microcontroller flash/RAM, while enabling fast hardware integer math with negligible loss in accuracy."
      }
    ]
  },
  {
    "id": 6,
    "title": "Security, Privacy, and Trust Management",
    "duration": "4 Hours (Hardware Security, Cryptography & Secure OTA)",
    "badge": "Security & Cryptography",
    "objective": "Apply the STRIDE threat modeling framework across all 4 IoT architectural tiers, integrate hardware Secure Elements and Root of Trust (ATECC608 / TPM 2.0 / ARM TrustZone), engineer an asymmetric ECDSA cryptographic firmware signing pipeline, and build a fail-safe dual-bank A/B bootloader with automated watchdog rollback.",
    "lecture": {
      "title": "Hardware Root of Trust and Fail-Safe OTA: Fortifying the IoT Attack Surface",
      "subtitle": "STRIDE Threat Modeling, Secure Elements, Asymmetric ECDSA Verification, and Dual-Bank A/B Bootloader Rollbacks",
      "sections": [
        {
          "heading": "1. Threat Modeling the IoT Attack Surface: The STRIDE Framework",
          "content": "Traditional cybersecurity focuses on securing servers behind corporate firewalls. In IoT, devices are physically deployed in the wild\u2014anyone can pick up a sensor, desolder the flash memory chip, connect a logic analyzer to circuit board traces, or inject malicious CAN bus frames.\n\nThe STRIDE threat model analyzes vulnerabilities across all four architectural tiers:\n\n1. Spoofing Identity:\nAn attacker connects a rogue device using forged credentials to publish fake telemetry, or a rogue server impersonates the cloud broker. Defense: Mutual TLS (mTLS) with hardware-secured private keys.\n\n2. Tampering with Data:\nModifying firmware code in flash memory, or manipulating sensor data in transit over unencrypted RS-485 wires. Defense: Cryptographic firmware signing (ECDSA) and wire encryption (TLS 1.3 / DTLS).\n\n3. Repudiation:\nA device performs an actuation command (e.g., opens a valve), and the operator denies having authorized it. Defense: Non-repudiation audit trails with cryptographic digital signatures and append-only commit logs.\n\n4. Information Disclosure:\nSniffing cleartext telemetry over Wi-Fi/cellular, or dumping device flash memory via JTAG hardware debug ports to steal proprietary algorithms. Defense: Disable JTAG in hardware eFuses, encrypt flash at rest (AES-XTS), and encrypt all network transport.\n\n5. Denial of Service (DoS):\nFlooding the MQTT broker with connection requests, or jamming LPWAN radio frequencies with RF noise. Defense: Hardware rate limiters, broker connection throttling, and frequency-hopping spread spectrum.\n\n6. Elevation of Privilege:\nExploiting a buffer overflow in embedded C firmware to gain root execution or escape an edge container. Defense: Memory-safe languages (Rust), disabling root container privileges, and hardware memory protection units (MPU).",
          "formula": "Risk Score = Probability (1-5) \u00d7 Impact Severity (1-5)   |   STRIDE Coverage Matrix: 6 Threats \u00d7 4 Tiers = 24 Attack Vectors"
        },
        {
          "heading": "2. Hardware Root of Trust: Secure Elements, TPM 2.0, and ARM TrustZone",
          "content": "Software-only security is an illusion on physical hardware. If an adversary has physical access to a device, they can attach a chip programmer to the SPI flash memory and dump the entire binary image\u2014extracting any API keys, Wi-Fi passwords, or private keys stored in code.\n\nHardware Root of Trust (RoT) provides immutable, silicon-enforced cryptographic boundaries:\n\n1. Secure Elements (e.g., Microchip ATECC608A / NXP SE050):\n\u2022 An ultra-secure auxiliary cryptographic co-processor connected via I2C.\n\u2022 Hardware-Protected Key Storage: The device's private key is generated inside the chip and can NEVER be read out by software, not even by the main CPU!\n\u2022 Cryptographic Acceleration: When an mTLS handshake requires a digital signature, the main MCU sends the challenge hash over I2C. The ATECC608 signs the hash internally and returns only the mathematical signature.\n\u2022 Physical Tamper Defenses: Active metal mesh shields, internal clock frequency monitors, voltage glitch sensors, and automatic key-erasure circuitry if physical decapping is attempted.\n\n2. Trusted Platform Module (TPM 2.0):\nStandardized cryptographic coprocessor used on embedded Linux gateways and industrial PCs. Provides Platform Configuration Registers (PCRs) to measure and cryptographically verify the integrity of the BIOS, bootloader, and Linux kernel before booting (Measured Boot).\n\n3. ARM TrustZone:\nSilicon architecture partitioning the CPU core into two isolated worlds:\n\u2022 Normal World: Runs standard FreeRTOS or Linux and untrusted user applications.\n\u2022 Secure World: Runs a Trusted Execution Environment (TEE) managing cryptography, biometric data, and key storage. Normal World code cannot access Secure World memory, even with root privileges.",
          "code": "// Microchip ATECC608 CryptoAuthLib: Hardware Challenge Signing\n#include \"cryptoauthlib.h\"\n\nint sign_mtls_challenge_in_hardware(const uint8_t* challenge_hash, uint8_t* signature_out) {\n    // Private Key is locked in Slot 0 and CANNOT be extracted!\n    // The chip executes ECDSA sign internally in hardware.\n    ATCA_STATUS status = atcab_sign(0 /* Slot 0 */, challenge_hash, signature_out);\n    if (status != ATCA_SUCCESS) {\n        return -1; // Cryptographic signing failed\n    }\n    return 0; // Signature valid (64 bytes: R + S)\n}"
        },
        {
          "heading": "3. Cryptographic Firmware Signing: ECDSA and One-Time Programmable (OTP) eFuses",
          "content": "Remote Firmware-Over-The-Air (FOTA) updates are the most dangerous attack vector in IoT: if an adversary successfully uploads malicious firmware, they seize permanent control of the physical asset.\n\nAsymmetric Cryptographic Signing Pipeline:\n1. Key Pair Generation:\nThe enterprise generates an Asymmetric Key Pair (NIST P-256 or Ed25519) on an offline, air-gapped Hardware Security Module (HSM).\n\u2022 Private Key: Kept strictly secret inside the enterprise vault. Never placed on devices!\n\u2022 Public Key: Extracted and permanently burned into the microcontroller's One-Time Programmable (OTP) eFuses during factory manufacturing.\n\n2. Release Build & Signing:\n\u2022 The build server compiles the firmware binary (firmware.bin).\n\u2022 Computes the cryptographic hash: SHA-256(firmware.bin) -> 32-byte digest.\n\u2022 Signs the hash with the enterprise Private Key using ECDSA (Elliptic Curve Digital Signature Algorithm) to produce a 64-byte signature (R, S).\n\u2022 Appends the signature and version header to produce the release bundle: signed_firmware.bin.\n\n3. Bootloader Verification:\nWhen the microcontroller boots, its ROM bootloader:\n\u2022 Reads the public key hash from burned eFuses (which can never be altered).\n\u2022 Recomputes the SHA-256 digest of the new firmware image.\n\u2022 Verifies the signature using the Public Key.\n\u2022 If even a single bit of the firmware has been modified, the cryptographic verification fails, and the bootloader rejects execution.",
          "formula": "Verification: Verify(Digest_{SHA256}, Signature_{ECDSA}, PublicKey_{OTP}) == TRUE"
        },
        {
          "heading": "4. Fail-Safe Dual-Bank A/B Flash Partitioning and Watchdog Rollbacks",
          "content": "What happens if an OTA firmware update is interrupted by a dead battery at 50% download? Or what if the new firmware has a hidden bug that crashes upon connecting to Wi-Fi?\nWithout a dual-bank architecture, the device is 'bricked' and permanently dead in the field.\n\nDual-Bank A/B Flash Layout:\nThe microcontroller flash memory is divided into two identical, independent physical banks:\n\u2022 Bank A (Active): Currently executing trusted firmware (Version 1.0).\n\u2022 Bank B (Passive): Inactive staging area.\n\nThe 5-Step Fail-Safe OTA State Machine:\n1. Download to Passive Bank: The device downloads the new firmware update directly into Bank B while continuing to execute normal operations from Bank A.\n2. Cryptographic Validation: The bootloader verifies the ECDSA digital signature of Bank B. If corrupt or invalid, Bank B is erased; Bank A continues running unaffected.\n3. Bootloader Pointer Swap: The bootloader updates an internal non-volatile flag: Active_Bank = B, Boot_Status = TRIAL_RUN.\n4. Trial Boot & Hardware Watchdog: The device reboots into Bank B. An autonomous Hardware Watchdog Timer (WDT) starts a 60-second countdown.\n5. The 'Mark Valid' Confirmation: The new firmware must successfully:\n   \u2022 Initialize sensors.\n   \u2022 Connect to the cellular/Wi-Fi network.\n   \u2022 Perform an mTLS handshake with the cloud broker.\n   \u2022 Publish an 'OTA Success' confirmation telemetry packet.\n   Only when all checks pass does the firmware call boot_confirm(), clearing the trial flag.\n\nThe Automatic Rollback Guarantee:\nIf the new firmware triggers a kernel panic, memory corruption, or fails to connect to the network, it fails to call boot_confirm(). The hardware watchdog expires, forces a reboot, detects TRIAL_RUN failed, and automatically reverts the boot pointer back to Bank A! The device recovers instantly.",
          "code": "# Python Dual-Bank A/B Bootloader Verification Logic\nclass DualBankBootloader:\n    def __init__(self):\n        self.active_bank = 'A'\n        self.trial_mode = False\n\n    def attempt_ota_switch(self, new_firmware_valid):\n        if not new_firmware_valid:\n            print(\"[REJECT] Signature invalid. Erasing Bank B. Remaining on Bank A.\")\n            return False\n            \n        print(\"[STAGE] Signature OK. Swapping boot pointer to Bank B (TRIAL MODE)...\")\n        self.active_bank = 'B'\n        self.trial_mode = True\n        return True\n\n    def on_watchdog_timeout(self):\n        if self.trial_mode:\n            print(\"[ROLLBACK TRIGGERED] Watchdog expired before boot_confirm()!\")\n            print(\"[SAFE RECOVERY] Reverting boot pointer back to Bank A.\")\n            self.active_bank = 'A'\n            self.trial_mode = False"
        },
        {
          "heading": "5. Zero-Trust Network Architecture (ZTNA) & Global Regulatory Compliance",
          "content": "Modern IoT security abandons the obsolete 'castle-and-moat' model where devices inside a local network are automatically trusted. Zero-Trust Network Access (ZTNA) enforces the doctrine: 'Never Trust, Always Verify'.\n\nZero-Trust Principles for IoT:\n\u2022 Micro-Segmentation: Field devices reside in isolated VLANs or private APNs; a compromised temperature sensor cannot open a network socket to an industrial PLC or corporate Active Directory.\n\u2022 Least-Privilege Access: Devices are restricted by cloud broker ACLs to publishing only to their own unique topic path (e.g., 'sensors/{client_id}/telemetry'). Devices are forbidden from subscribing to wildcard topics ('#').\n\u2022 Ephemeral Credentials: Static passwords are replaced with short-lived X.509 client certificates rotated automatically via EST (Enrollment over Secure Transport).\n\nGlobal IoT Regulatory Standards:\n\u2022 NIST IR 8259A / NIST SP 800-213: US federal IoT baseline requiring unique device identifiers, secure update pipelines, cryptographic protection of data at rest/transit, and logical interfaces.\n\u2022 EU Cyber Resilience Act (CRA): Mandatory European law mandating Security-by-Design, prohibition of default passwords, documented Software Bill of Materials (SBOM), and mandatory 5-year security vulnerability patching.\n\u2022 ISO/IEC 27001 & ISA/IEC 62443: Industrial automation cybersecurity standards enforcing zones, conduits, and cryptographic verification.",
          "formula": "ZTNA Equation: Trust = Continuous Cryptographic Verification (Identity + Integrity + Context)"
        }
      ],
      "caseStudy": {
        "title": "Industrial Botnet Vulnerability Analysis: The Mirai and Verkada Disasters",
        "scenario": "In October 2016, the Mirai botnet compromised over 600,000 IoT devices (security cameras, DVRs, residential routers), launching a record-shattering 1.2 Terabit/second DDoS attack that crippled major internet DNS infrastructure (Dyn). In 2021, the Verkada breach exposed live video feeds from 150,000 corporate security cameras across hospitals, police stations, and Tesla factories.",
        "problem": "Both catastrophic breaches stemmed from foundational IoT architectural failures: devices shipped with factory-default hardcoded credentials (admin/12345), exposed unauthenticated Telnet/SSH management ports directly to the public internet, and lacked cryptographic firmware signing, allowing attackers to overwrite device flash memory with botnet malware.",
        "architecture": "1. Root of Trust: Elimination of hardcoded passwords; each camera provisioned at the factory with a unique private key locked inside an ATECC608 secure element.\n2. Port Lockdown: Telnet and raw SSH ports permanently disabled; all device telemetry and management routed outbound over a single mTLS connection to an EMQX broker.\n3. Cryptographic Signing: ROM bootloader enforces ECDSA signature checks on all incoming firmware chunks.\n4. Automated Revocation: Cloud broker enforces dynamic Certificate Revocation Lists (CRL); if an individual camera is flagged as behaving abnormally, its certificate is revoked at the broker in milliseconds.",
        "outcome": "Hardening the device architecture eliminated 100% of credential-stuffing attacks and blocked unauthorized firmware modifications, achieving full compliance with the EU Cyber Resilience Act."
      },
      "workedExample": {
        "title": "ECDSA Firmware Digital Signature Verification Walkthrough",
        "problem": "A release engineer compiles a 512 KB firmware update for an industrial controller. Walk through the step-by-step cryptographic mathematics of: (a) Computing the SHA-256 image digest, (b) Signing the digest using an ECDSA NIST P-256 private key, (c) Demonstrating how the bootloader verifies the signature using the burned OTP public key, and (d) Proving mathematically why modifying a single bit in the binary causes verification failure.",
        "stepByStepSolution": "Step 1: Compute Cryptographic Hash Digest\n\u2022 Raw Firmware File: firmware.bin (524,288 bytes).\n\u2022 Hash Algorithm: SHA-256.\n\u2022 The SHA-256 compression function processes 512-bit message blocks through 64 rounds of bitwise logic, resulting in a fixed 256-bit (32-byte) digest:\n  Digest e = SHA-256(firmware.bin) = 0x8F4A2C1B... (32 bytes).\n\nStep 2: Generate ECDSA Digital Signature (Off-line Enterprise HSM)\n\u2022 Elliptic Curve: NIST P-256 (secp256r1) over prime field F_p.\n\u2022 Curve Equation: y^2 = x^3 - 3x + b (mod p), with base generator point G.\n\u2022 Enterprise Private Key: Secret integer d.\n\u2022 Algorithm:\n  1. Generate cryptographically secure random integer k (the nonce).\n  2. Compute curve point: (x1, y1) = k \u00d7 G.\n  3. Calculate signature component r = x1 mod n (where n is the curve order).\n  4. Calculate signature component s = k^{-1} \u00d7 (e + d \u00d7 r) mod n.\n\u2022 Output Digital Signature: Pair (r, s), exactly 64 bytes total.\n\nStep 3: Bootloader Verification on Device\n\u2022 Inputs available to bootloader:\n  - Recomputed firmware digest: e' = SHA-256(received_firmware.bin)\n  - Received signature: (r, s)\n  - Public Key Q = d \u00d7 G (verified against burned OTP hash).\n\u2022 Bootloader Verification Math:\n  1. Verify that r and s are integers in the range [1, n-1].\n  2. Calculate w = s^{-1} mod n.\n  3. Calculate u1 = e' \u00d7 w mod n and u2 = r \u00d7 w mod n.\n  4. Compute point on curve: (x2, y2) = u1 \u00d7 G + u2 \u00d7 Q.\n  5. The signature is VALID if and only if: x2 mod n == r!\n\nStep 4: Demonstrating Single-Bit Tamper Rejection (Avalanche Effect)\n\u2022 Suppose an attacker flips a single bit from 0 to 1 in byte 400,000 of the firmware.\n\u2022 Due to the cryptographic Avalanche Effect of SHA-256, changing 1 bit changes approximately 50% of the bits in the 256-bit hash digest:\n  e_tampered \u2260 e.\n\u2022 When the bootloader computes u1 = e_tampered \u00d7 w mod n, the calculated curve point (x2, y2) moves to an entirely different coordinate on the elliptic curve.\n\u2022 Result: x2 mod n \u2260 r.\n\u2022 Verification Result: REJECTED (Status 0). Bootloader immediately halts execution and wipes the flash bank.",
        "conclusion": "Asymmetric ECDSA verification provides mathematical certainty that firmware originated from the authentic private key holder and has not experienced a single bit of tampering."
      }
    },
    "teacherNotes": {
      "eli5": "Dual-bank A/B firmware updates are like a trapeze artist who refuses to let go of the first safety bar until their hands are securely holding the second bar. You never jump into empty air! Bank A is the trusted bar you are holding; Bank B is the new bar. You only let go of Bank A after you have held Bank B for 60 seconds and verified everything is safe. If Bank B breaks, your safety harness automatically swings you back to Bank A.",
      "icebreaker": "Hold up a standard laptop and a small IoT sensor. Ask: 'If I steal this laptop, you have passwords, BitLocker disk encryption, and biometric fingerprint locks. What stops me from taking this IoT sensor, desoldering its flash chip, and reading all your enterprise secrets in 5 minutes?' Guide them to hardware secure elements.",
      "liveDemo": "Run the secure OTA signer script live in class: python3 labs/secure_ota_signer.py. Show the terminal generate an ECDSA private/public key pair, sign a firmware image, simulate a successful A/B bank swap, and then inject a 1-bit corruption to show the watchdog trigger an automated rollback back to Bank A.",
      "whiteboard": "DRAW THE DUAL-BANK A/B FLASH ROLLBACK TIMELINE ON THE CHALKBOARD:\n\n+-----------------------------+-----------------------------+\n|    FLASH BANK A (512 KB)    |    FLASH BANK B (512 KB)    |\n|   [ ACTIVE: Firmware v1.0 ] |   [ PASSIVE: Staging Area ] |\n+-----------------------------+-----------------------------+\n               |                               |\n               | (Device Running)              | (Download Firmware v2.0)\n               |                               v\n               |                    [ Cryptographic ECDSA Check ]\n               |                         \u251c\u2500\u2500 Fail -> ERASE BANK B\n               |                         \u2514\u2500\u2500 Pass -> SWAP BOOT POINTER\n               v                               |\n+----------------------------------------------v------------+\n|             REBOOT INTO TRIAL MODE (BANK B)              |\n|        [ Hardware Watchdog Countdown: 60s ]               |\n|                                                           |\n|  \u251c\u2500\u2500 Connect Wi-Fi?     -> [ YES ]                        |\n|  \u251c\u2500\u2500 mTLS Handshake?    -> [ YES ]                        |\n|  \u2514\u2500\u2500 Call boot_confirm() -> [ SUCCESS: Mark Bank B Perm ] |\n|                                                           |\n|  (IF SYSTEM CRASHES OR TIMEOUTS):                         |\n|  \u2514\u2500\u2500 [ HARDWARE WATCHDOG REBOOT -> AUTO-ROLLBACK TO A! ]  |\n+-----------------------------------------------------------+",
      "traps": [
        "The Missing Boot Confirm Trap: Forgetting to call 'boot_confirm()' inside the application firmware after an OTA update. The 60-second hardware watchdog timer expires, and the device rolls back to the old version forever.",
        "The Plaintext Flash Storage Trap: Storing cloud broker private keys or Wi-Fi passwords in raw SPI flash memory. An attacker with a $15 CH341A USB clip can dump the SPI flash in 30 seconds and extract the keys.",
        "The Symmetrical Key Trap: Using a shared AES-256 symmetrical key to encrypt firmware updates across a fleet. If an attacker extracts the AES key from a single sensor, they can decrypt and forge firmware updates for all 100,000 devices.",
        "The Over-the-Air Without Rollback Trap: Implementing single-bank in-place flash updates. If Wi-Fi cuts out at 70% download, the bootloader is corrupt and the device is permanently bricked."
      ],
      "faqs": [
        {
          "q": "Why are asymmetric keys (ECDSA) required for firmware signing instead of symmetric keys (AES)?",
          "a": "With symmetric keys (like AES), the exact same key used to sign the firmware must be stored on every single device to verify it. If an adversary physically reverse-engineers one device, they obtain the signing key and can forge firmware for the entire fleet! With asymmetric ECDSA, only the Public Key is stored on devices (which can only verify, never sign); the Private Key remains securely inside an air-gapped enterprise HSM."
        },
        {
          "q": "What is an eFuse in a microcontroller?",
          "a": "An eFuse (electronic fuse) is a microscopic physical link inside silicon. In factory state, the fuse is un-blown (binary 0). During manufacturing, applying a programming voltage physically vaporizes the silicon link (blowing the fuse to binary 1). Once blown, an eFuse can never be reset or un-blown. eFuses permanently lock hardware security configurations, such as burning public key hashes and permanently disabling JTAG debug ports."
        },
        {
          "q": "What is the difference between a Secure Element and a TPM?",
          "a": "A Secure Element (like the Microchip ATECC608) is a tiny, ultra-low-power 8-pin I2C chip optimized for constrained microcontrollers; it specializes in storing private keys and performing fast ECC/SHA operations. A TPM (Trusted Platform Module) is a more complex processor used on Linux gateways and PCs that provides measured boot (PCRs), platform attestation, and NVRAM storage."
        },
        {
          "q": "How does the EU Cyber Resilience Act (CRA) impact IoT manufacturers?",
          "a": "The EU CRA imposes mandatory legal requirements on all connected devices sold in Europe: default passwords are strictly prohibited, manufacturers must guarantee security vulnerability updates for at least 5 years, products must maintain an active Software Bill of Materials (SBOM), and severe security vulnerabilities must be reported to ENISA within 24 hours."
        },
        {
          "q": "What prevents an attacker from uploading an authentic older firmware version with a known security vulnerability (Downgrade / Replay Attack)?",
          "a": "Modern secure bootloaders enforce Anti-Rollback Protection using monotonic hardware counters (or eFuses). The firmware binary includes a version number. If the new firmware version number is lower than the value currently recorded in the monotonic hardware counter, the bootloader rejects execution even if the cryptographic signature is mathematically valid."
        },
        {
          "q": "Why is mutual TLS (mTLS) considered a foundational component of Zero-Trust Network Access (ZTNA)?",
          "a": "ZTNA assumes that the underlying network (Wi-Fi, cellular, internet) is completely hostile and compromised. mTLS enforces mutual cryptographic proof of identity on every single connection; neither the client nor the server relies on IP addresses, firewall rules, or passwords, ensuring that only authenticated, untampered endpoints can communicate."
        }
      ]
    },
    "slides": [
      {
        "title": "Module 6: Threat Modeling the Physical IoT Edge",
        "bullets": [
          "Physical Accessibility: In IoT, adversaries can touch, disassemble, and probe device hardware.",
          "The STRIDE Framework: Spoofing, Tampering, Repudiation, Info Disclosure, DoS, Elevation of Privilege.",
          "The Microcontroller Reality: Software-only security fails when flash memory can be desoldered.",
          "Zero-Trust Architecture: Never Trust, Always Verify\u2014enforced at the transport and application layers."
        ],
        "codeOrDiagram": "STRIDE Threat Matrix for IoT:\n\u2022 Spoofing:       Rogue sensor injecting fake data -> Mitigate: mTLS X.509 Certs\n\u2022 Tampering:      Modifying firmware in flash      -> Mitigate: ECDSA Secure Boot\n\u2022 Info Leak:      Sniffing cleartext radio         -> Mitigate: TLS 1.3 / AES-XTS\n\u2022 DoS:            Flooding cellular base stations  -> Mitigate: Hardware Rate Limits",
        "speakerNotes": "Remind software engineers that the threat model for IoT is radically different from web servers. A web server is locked in an AWS datacenter behind biometric security; an IoT sensor is taped to a streetlight where anyone with a ladder can access it."
      },
      {
        "title": "Hardware Root of Trust: Secure Elements & eFuses",
        "bullets": [
          "Secure Elements (ATECC608): Dedicated cryptographic silicon coprocessor connected via I2C.",
          "Zero Key Extraction: Private keys are generated inside the chip and can never be read by CPU.",
          "One-Time Programmable (OTP) eFuses: Vaporizing microscopic silicon links to lock keys permanently.",
          "ARM TrustZone: Hardware memory isolation dividing CPU into Secure and Non-Secure worlds."
        ],
        "codeOrDiagram": "Silicon Root of Trust:\n+--------------------+         I2C Bus         +----------------------+\n| Main MCU           | <---------------------> | Secure Element       |\n| (ESP32 / STM32)    |                         | (ATECC608A)          |\n| - Runs Application |   Sign(Hash, Slot 0)    | - Private Key Slot 0 |\n| - Untrusted Memory | ----------------------> |   (NEVER LEAVES SILICON) |\n+--------------------+   Returns 64B Signature | - Glitch Detectors   |\n                                               +----------------------+",
        "speakerNotes": "Show trainees why storing private keys in flash memory is negligence. Secure elements use active metal shields that self-destruct the keys if an attacker uses an electron microscope or acid to decap the silicon."
      },
      {
        "title": "Cryptographic Firmware Signing with ECDSA",
        "bullets": [
          "The Attack Vector: Malicious firmware updates grant total, permanent control of field assets.",
          "Asymmetric Paradigm: Private key lives exclusively inside enterprise HSM; public key on devices.",
          "NIST P-256 / Ed25519: Elliptic curve digital signatures producing compact 64-byte signatures.",
          "ROM Bootloader Verification: Cryptographic verification executes before the application boots."
        ],
        "codeOrDiagram": "Firmware Signing Flow:\n1. Compile: firmware.bin (512 KB)\n2. Hash:    Digest = SHA-256(firmware.bin) [32 Bytes]\n3. Sign:    Signature = ECDSA_Sign(Digest, Enterprise_PrivateKey) [64 Bytes]\n4. Bundle:  [Header] + [Signature] + [firmware.bin]\n\nDevice Verification:\nVerify(SHA256(bin), Signature, Burned_PublicKey) == TRUE -> BOOT!",
        "speakerNotes": "Walk through the math of asymmetric signing. Explain why symmetric keys (like AES passwords) cannot be used: if one sensor in the field is compromised, the shared AES key is stolen and the whole fleet is lost."
      },
      {
        "title": "Dual-Bank A/B Flash & Watchdog Rollback",
        "bullets": [
          "The Golden Rule: Never execute an in-place flash overwrite on an unmanned field device.",
          "Dual-Bank Partitioning: Bank A (Active Firmware) and Bank B (Staging Area).",
          "The Trial Boot: Rebooting into Bank B with a 60-second hardware watchdog countdown.",
          "Automatic Rollback: If firmware panics or fails network validation, watchdog reverts to Bank A."
        ],
        "codeOrDiagram": "Dual-Bank Flash Architecture:\n[ BANK A: Active v1.0 ] <== RUNNING\n[ BANK B: Staging v2.0 ] <== Download -> Verify ECDSA -> Swap Pointer\n             |\n             v\n[ TRIAL BOOT ] -> Watchdog (60s) -> Wi-Fi OK? -> Broker OK? -> boot_confirm()\n       |\n       +---> FAILED? (Crash/Timeout) -> HARDWARE AUTO-ROLLBACK TO BANK A!",
        "speakerNotes": "Explain the trapeze analogy. A properly engineered dual-bank bootloader makes it physically impossible to brick an IoT device during a remote firmware update."
      },
      {
        "title": "Zero-Trust Architecture & Global IoT Regulations",
        "bullets": [
          "Zero-Trust Network Access: Never trust local networks; verify every packet cryptographically.",
          "Micro-Segmentation: Isolating IoT devices in dedicated VLANs to prevent lateral network traversal.",
          "EU Cyber Resilience Act (CRA): Legal prohibition of default passwords; mandatory 5-year security updates.",
          "NIST IR 8259A: Federal IoT cybersecurity baseline for identity, patching, and data integrity."
        ],
        "codeOrDiagram": "Compliance Matrix:\n\u2022 Identity:   Unique per-device X.509 certificate (No default passwords!)\n\u2022 Transit:    TLS 1.3 / DTLS encryption (No cleartext Modbus over WAN!)\n\u2022 Storage:    AES-XTS flash encryption & secure element key storage\n\u2022 Lifecycle:  Signed dual-bank FOTA with automated rollback",
        "speakerNotes": "Conclude Module 6. Point out that IoT security is no longer an optional engineering feature; with the EU Cyber Resilience Act, non-compliant manufacturers face massive multi-million-euro fines and import bans."
      }
    ],
    "lab": {
      "title": "Cryptographic Firmware Signing & Dual-Bank A/B Rollback Simulation",
      "overview": "Trainees run an end-to-end cryptographic pipeline: generating an ECDSA key pair, signing an embedded firmware binary, simulating a dual-bank A/B bootloader swap, and observing an automated watchdog rollback upon bit-flip tamper injection.",
      "topology": "[ Build Pipeline ] ---> [ ECDSA P-256 Signer ] ---> [ Signed Firmware Bundle ]\n                                                            |\n                                                            v\n                                            [ Dual-Bank A/B Bootloader ]\n                                                \u251c\u2500\u2500 Bank A: Active v1.0\n                                                \u2514\u2500\u2500 Bank B: Trial Run v2.0\n                                                        \u251c\u2500\u2500 Signature Valid? -> Swap\n                                                        \u2514\u2500\u2500 Tampered? -> ROLLBACK!",
      "virtualSteps": [
        "Open your terminal and navigate to the project directory: cd iot-teacher-companion",
        "Launch the cryptographic signing lab script: python3 labs/secure_ota_signer.py",
        "Inspect the generated NIST P-256 key pair and the computed 64-byte ECDSA digital signature.",
        "Observe the successful Bank A -> Bank B pointer swap and the trial boot validation sequence.",
        "Watch the tamper injection experiment: a single bit is modified, the signature check fails, and the bootloader automatically rolls back to Bank A."
      ],
      "physicalSteps": [
        "Connect an ESP32 board to your computer via USB.",
        "Inspect the ESP32 partition table CSV file configured for two factory/OTA partitions (ota_0 and ota_1).",
        "Generate an ECDSA signing key using espsecure.py: 'espsecure.py generate_signing_key secure_boot_key.pem'.",
        "Burn the public key digest into the ESP32 eFuses using espefuse.py in development mode.",
        "Compile and flash an OTA update; observe the ESP-IDF 2nd-stage bootloader verify the RSA/ECDSA signature before booting."
      ],
      "verifyCommand": "python3 labs/secure_ota_signer.py",
      "emergencyTable": [
        {
          "symptom": "Device enters an infinite bootloop after OTA update",
          "cause": "The new firmware crashed before calling 'esp_ota_mark_app_valid_cancel_rollback()', causing the bootloader to revert to Bank A repeatedly.",
          "diagnosis": "Check serial console logs for watchdog timeout or unhandled panic.",
          "quickFixCmd": "python3 -c \"print('Ensure boot_confirm() is invoked immediately after network initialization in firmware')\""
        },
        {
          "symptom": "Bootloader rejects valid firmware with 'Signature verification failed'",
          "cause": "Endianness mismatch during hash calculation, or public key burned in eFuse does not match signing private key.",
          "diagnosis": "Verify public key fingerprint against burned eFuse digest.",
          "quickFixCmd": "python3 -c \"print('Verify SHA-256 digest of public key matches eFuse BLK2 hash')\""
        },
        {
          "symptom": "Microcontroller permanently bricked with 'eFuse already burned'",
          "cause": "Developer burned production security eFuses without enabling flash encryption, locking out debug interfaces.",
          "diagnosis": "Read eFuse register status with espefuse.py summary.",
          "quickFixCmd": "python3 -c \"print('In training labs, always use virtual simulation or development eFuses (do NOT burn permanent production fuses)')\""
        },
        {
          "symptom": "I2C communication with ATECC608 secure element times out",
          "cause": "Secure element entered low-power sleep mode without being sent the required I2C wake token pulse (SDA held low for 60 \u00b5s).",
          "diagnosis": "Check oscilloscope trace on I2C SDA line during wake sequence.",
          "quickFixCmd": "python3 -c \"print('Send 0x00 wake token byte over I2C and wait 1.5ms before issuing command')\""
        }
      ]
    },
    "exam": [
      {
        "q": "Why is storing private cryptographic keys in external SPI flash memory considered a fatal security vulnerability in physical IoT edge devices?",
        "options": [
          "SPI flash memory cannot store binary data.",
          "An attacker with physical access can easily connect a low-cost hardware clip to the SPI flash pins, dump the entire memory contents in seconds, and extract the private keys in plaintext.",
          "Flash memory loses its data when disconnected from Wi-Fi.",
          "SPI flash chips automatically delete keys after 24 hours."
        ],
        "correctIndex": 1,
        "explanation": "External flash memory chips are completely unencrypted and unprotected by silicon boundaries. Anyone with a $15 programmer can clip onto the chip and dump the firmware image to extract passwords, certificates, and private keys."
      },
      {
        "q": "In an asymmetric ECDSA firmware signing architecture, where does the signing Private Key reside, and where does the Public Key reside?",
        "options": [
          "Both keys are stored in a public GitHub repository.",
          "The Private Key is stored on every IoT sensor, and the Public Key is kept on the cloud server.",
          "The Private Key is kept strictly confidential inside an offline enterprise Hardware Security Module (HSM), while the Public Key is burned into One-Time Programmable (OTP) eFuses on each device.",
          "Neither key is stored; they are generated dynamically from random noise."
        ],
        "correctIndex": 2,
        "explanation": "Asymmetric cryptography requires that only the signing authority possesses the private key (locked in an enterprise HSM). Devices only need the public key (burned into silicon eFuses) to mathematically verify signatures."
      },
      {
        "q": "What is the primary role of the Hardware Watchdog Timer (WDT) in a dual-bank A/B fail-safe firmware update sequence?",
        "options": [
          "To accelerate download speeds over cellular networks.",
          "To start a countdown during the trial run of the new firmware bank; if the new firmware crashes or fails to validate cloud connectivity before the timer expires, the watchdog triggers a reboot that automatically reverts the boot pointer back to the old, known-good bank.",
          "To erase the device's serial number.",
          "To calculate the temperature of the flash chip."
        ],
        "correctIndex": 1,
        "explanation": "If new firmware has a critical bug that causes a crash or network lockup, it cannot call the 'confirm' function. The hardware watchdog counter expires, resetting the device and causing the bootloader to safely roll back to the previously functioning bank."
      },
      {
        "q": "Under the European Union Cyber Resilience Act (CRA) and modern Zero-Trust principles, which common historical practice in IoT device manufacturing is strictly outlawed?",
        "options": [
          "Using lithium batteries.",
          "Shipping devices with universal factory-default passwords (e.g. admin/admin or admin/12345).",
          "Connecting devices to the internet.",
          "Writing firmware in the C programming language."
        ],
        "correctIndex": 1,
        "explanation": "The EU Cyber Resilience Act legally bans universal default passwords. Every device must either generate a unique random password during factory provisioning or mandate cryptographic certificate-based authentication."
      }
    ]
  },
  {
    "id": 7,
    "title": "Operations, Lifecycle Management, and DevSecOps",
    "duration": "4 Hours (Fleet Operations, Lifecycle & DevSecOps)",
    "badge": "Operations & DevSecOps",
    "objective": "Design automated Zero-Touch Provisioning (ZTP) pipelines using the LwM2M standard, instrument edge-to-cloud distributed observability (Prometheus metrics & OpenTelemetry traces), orchestrate lightweight edge Kubernetes (K3s) clusters, and implement GitOps progressive canary rollouts with automated circuit breakers.",
    "lecture": {
      "title": "Operating at Scale: Zero-Touch Provisioning, Edge Observability, and GitOps",
      "subtitle": "LwM2M Bootstrap Lifecycle, Prometheus Edge Metrics, Distributed Tracing, K3s Orchestration, and Automated Canary Deployments",
      "sections": [
        {
          "heading": "1. The Device Lifecycle Journey: From Silicon Injection to Cryptographic Erasure",
          "content": "Managing an enterprise IoT fleet of 100,000 devices requires formalizing every stage of the hardware lifecycle:\n\n1. Factory Secret Injection (Birth):\nDuring manufacturing, an automated test fixture injects a factory bootstrap key or unique device certificate into the secure element. JTAG debug ports are permanently disabled by blowing silicon eFuses.\n\n2. Warehouse & Staging (Dormancy):\nDevices sit in inventory boxes for up to 12 months. Battery-powered devices must remain in Ultra-Deep Sleep (quiescent current <1 \u00b5A) or use magnetic reed switches to prevent battery depletion before installation.\n\n3. Field Commissioning (Onboarding):\nAn installation technician scans a QR code containing the device MAC address using a mobile app. The device powers on, registers with the cellular network, and executes Zero-Touch Provisioning (ZTP).\n\n4. Operational In-Life Management:\nContinuous monitoring of health metrics (battery voltage, radio RSSI/SNR, memory headroom, error counters), periodic TLS certificate renewals, and progressive firmware upgrades.\n\n5. Decommissioning & Cryptographic Zeroization (Retirement):\nWhen an asset is decommissioned, sold, or recycled, a cryptographically signed retirement command triggers 'Cryptographic Zeroization': all cryptographic keys, certificates, and cached flash memory are overwritten with zeros, preventing data recovery.",
          "formula": "Fleet Availability = MTBF / (MTBF + MTTR)   (Mean Time Between Failures vs Mean Time To Recover)"
        },
        {
          "heading": "2. Zero-Touch Provisioning: The OMA LwM2M Bootstrap Architecture",
          "content": "Manual configuration (typing IP addresses or passwords on a laptop for each sensor) is impossible across thousands of devices. The Open Mobile Alliance (OMA) Lightweight M2M (LwM2M) standard formalizes automated Zero-Touch Provisioning (ZTP) over CoAP/DTLS:\n\nThe 4-Step LwM2M Bootstrap Sequence:\n1. Factory State: The sensor ships containing only the URI and credentials of a secure LwM2M Bootstrap Server. It has zero knowledge of the enterprise production servers.\n2. Bootstrap Request: Upon initial power-on, the device sends a CoAP POST 'Bootstrap Request' to the Bootstrap Server.\n3. Credential Provisioning: The Bootstrap Server authenticates the device (via factory certificate), writes the production LwM2M Server URI, provisions new operational X.509 certificates, and configures Access Control Objects directly into the device's internal resource tree.\n4. Operational Registration: The device closes the bootstrap session, connects to the production LwM2M Management Server, and enters normal operational service.\n\nLwM2M Standardized Object Model:\nResources are organized into standard numerical object IDs:\n\u2022 Object 0: LwM2M Security\n\u2022 Object 1: LwM2M Server\n\u2022 Object 2: Access Control\n\u2022 Object 3: Device Information (Manufacturer, Serial Number, Battery Level, Reboot Command)\n\u2022 Object 4: Connectivity Monitoring (Radio RSSI, Cell ID, Link Quality)\n\u2022 Object 5: Firmware Update (Package URI, State, Update Command, Result Code)",
          "code": "# OMA LwM2M Object Model Structure\n/3/0/0  -> String: \"Manufacturer Name\"\n/3/0/1  -> String: \"Model Number\"\n/3/0/2  -> String: \"Serial Number\"\n/3/0/4  -> Executable: Reboot Command (POST triggers MCU reset)\n/3/0/9  -> Integer: Battery Level (e.g., 85%)\n\n# Trigger Firmware Update via LwM2M Object 5:\n# Write Update URI:\nCOAP PUT /5/0/1 \"https://updates.enterprise-iot.com/v2.1.0_signed.bin\"\n# Execute Update:\nCOAP POST /5/0/2 (Trigger Update Execution)"
        },
        {
          "heading": "3. Edge Observability: The Three Pillars (Metrics, Traces, and Logs)",
          "content": "Troubleshooting a distributed fleet scattered across thousands of remote locations requires comprehensive observability without saturating bandwidth:\n\n1. Metrics (Prometheus Pull & Pushgateway):\nRather than streaming continuous logs, devices track numerical counters, gauges, and histograms locally:\n\u2022 system_uptime_seconds (Counter)\n\u2022 battery_voltage_volts (Gauge)\n\u2022 radio_signal_snr_db (Gauge)\n\u2022 transmission_errors_total (Counter)\nGateways expose an HTTP /metrics endpoint scraped periodically by a central Prometheus server.\n\n2. Distributed Tracing (OpenTelemetry):\nWhen a sensor reading travels from physical RS-485 -> Edge Gateway -> EMQX -> Kafka -> InfluxDB -> Grafana, how do you locate where latency occurred?\nOpenTelemetry injects a standardized W3C Trace Context header (traceparent) into every message:\ntraceparent: 00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01\nEach microservice records a Span linked to this Trace ID, allowing distributed tracing tools (Jaeger / Tempo) to visualize the exact millisecond breakdown across every hop.\n\n3. Centralized Structured Logging (Fluentbit & Loki):\nRaw text print statements are banned. Gateways format logs as structured JSON containing timestamp, severity level, component, and device ID, forwarded efficiently via Fluentbit to Grafana Loki.",
          "formula": "Trace Context: traceparent = version (2h) - trace_id (32h) - parent_span_id (16h) - trace_flags (2h)"
        },
        {
          "heading": "4. Edge Container Orchestration: Lightweight Kubernetes (K3s)",
          "content": "Running complex analytics, protocol adapters, and computer vision models on edge gateways (Industrial PCs, Raspberry Pi CM4) requires container orchestration. Standard Kubernetes (k8s) consumes 2 GB+ of RAM just to run the control plane\u2014unacceptable on resource-constrained edge hardware.\n\nK3s (Lightweight Kubernetes by Rancher/SUSE):\n\u2022 Memory Footprint: Complete control plane packaged into a single binary requiring less than 512 MB of RAM.\n\u2022 Stripped Bloat: Removed legacy in-tree cloud providers and storage drivers; replaced heavy etcd with an embedded SQLite engine for single-node edge gateways.\n\u2022 Production Capabilities: Full CNCF-certified Kubernetes supporting standard YAML manifests, Helm charts, Ingress, and Secrets.\n\nEdge Node Constraints & Cgroups:\nOn edge gateways, an errant machine learning container must never starve the mission-critical Modbus safety poller of CPU or RAM. K3s enforces Linux Control Groups (cgroups):\n\u2022 CPU Limits: cpu: '500m' (caps container to 0.5 CPU core).\n\u2022 Memory Limits: memory: '256Mi' (if the container exceeds 256 MB, the Linux kernel terminates that specific container while leaving the rest of the gateway operational).",
          "code": "# Kubernetes K3s Edge Gateway Pod Spec with Strict Resource Limits\napiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: edge-protocol-gateway\nspec:\n  replicas: 1\n  template:\n    spec:\n      containers:\n      - name: modbus-mqtt-bridge\n        image: enterprise/edge-bridge:v2.1.0\n        resources:\n          limits:\n            memory: \"128Mi\" # Hard ceiling: Kills container if leaked\n            cpu: \"250m\"     # Max 25% of 1 CPU core\n          requests:\n            memory: \"64Mi\"\n            cpu: \"100m\"\n        securityContext:\n          readOnlyRootFilesystem: true\n          runAsNonRoot: true"
        },
        {
          "heading": "5. DevSecOps: GitOps CI/CD Pipelines and Progressive Canary Rollouts",
          "content": "Pushing a firmware or container update simultaneously to 100,000 devices is catastrophic: a single undiscovered edge-case bug will brick the entire fleet simultaneously, causing massive enterprise downtime.\n\nThe GitOps Delivery Model:\nInfrastructure and configuration are stored declaratively in a Git repository (e.g., GitHub / GitLab). Automated operators (ArgoCD or Fleet) reconcile the live edge cluster state with the Git repository.\n\nProgressive Canary Rollout Waves:\nUpdates are deployed in sequential, controlled cohorts:\n\u2022 Wave 1 (Internal Lab Canaries): 50 internal test devices (0.05% of fleet). Monitored for 24 hours.\n\u2022 Wave 2 (Pioneer Cohort): 1,000 field devices (1% of fleet) across diverse geographic environments. Monitored for 48 hours.\n\u2022 Wave 3 (Main Rollout Wave): 25,000 devices (25% of fleet).\n\u2022 Wave 4 (General Availability): Remaining 75% of fleet.\n\nAutomated Circuit Breakers:\nThe CI/CD deployment orchestrator monitors Prometheus health metrics in real time during each wave. If the Error Rate breaches 0.5% or Device Reboots spike, the Circuit Breaker trips immediately:\n1. Halts all further rollout waves.\n2. Triggers an automated rollback to the previous Git commit.\n3. Sends high-priority PagerDuty alerts to the DevSecOps team.",
          "formula": "Canary Health Check: Error_Rate = Errors_{HTTP+MQTT} / Total_Transactions < Threshold_{Max} (0.5%)"
        }
      ],
      "caseStudy": {
        "title": "National Smart EV Charging Network (50,000 Roadside Chargers)",
        "scenario": "A national electric utility operated 50,000 public EV charging stations along highways and municipal curbsides. Each charger contained an embedded Linux edge computer running OCPP (Open Charge Point Protocol), payment processing, and grid balancing logic.",
        "problem": "An engineer pushed an untested firmware container update on a Friday evening to all 50,000 chargers simultaneously. The update contained an unhandled null pointer exception triggered whenever a customer tapped an RFID payment card. Within 2 hours, 48,000 chargers crashed and entered a bootloop, stranding thousands of electric vehicle drivers nationwide and inflicting $4.5M in brand damage and SLA penalties.",
        "architecture": "1. Edge Orchestration: Deployed lightweight K3s on all charging station edge computers.\n2. GitOps with ArgoCD: Shifted configuration to a Git repository requiring pull-request peer reviews and automated Trivy CVE container vulnerability scans.\n3. Canary Deployment Policy: Enforced a 4-wave rollout policy: Wave 1 = 100 internal chargers; Wave 2 = 1,000 chargers; Wave 3 = 10,000 chargers; Wave 4 = 38,900 chargers.\n4. Automated Circuit Breakers: Prometheus monitored 'ocpp_transaction_error_rate'. If the error rate exceeded 0.2% on any wave, ArgoCD automatically aborted the deployment and restored the previous container version in under 45 seconds.",
        "outcome": "Three months later, a flawed billing module bug was caught during Wave 1 (100 chargers). The automated circuit breaker tripped in 90 seconds, saving 49,900 chargers from disruption and achieving 99.98% operational uptime."
      },
      "workedExample": {
        "title": "Canary Rollout Schedule, Risk Exposure, and MTTR Calculation",
        "problem": "An enterprise IoT fleet consists of 100,000 connected smart electricity meters. A critical security firmware patch must be rolled out. The deployment strategy uses 4 canary waves: Wave 1 (1%), Wave 2 (5%), Wave 3 (25%), and Wave 4 (69%). Each wave requires a 24-hour bake time. (a) Calculate the exact number of devices upgraded in each wave. (b) If a hidden bug causes a crash in 10% of upgraded devices, calculate the number of failed devices under the Canary strategy vs an immediate 100% 'Big Bang' rollout. (c) If restoring a failed device via over-the-air rollback takes 8 minutes, calculate the Mean Time To Recover (MTTR) under both scenarios.",
        "stepByStepSolution": "Step 1: Calculate Wave Device Distribution\n\u2022 Total Fleet Size = 100,000 devices.\n\u2022 Wave 1 (1%):   100,000 \u00d7 0.01 = 1,000 devices (Bake time: 24h).\n\u2022 Wave 2 (5%):   100,000 \u00d7 0.05 = 5,000 devices (Bake time: 24h).\n\u2022 Wave 3 (25%):  100,000 \u00d7 0.25 = 25,000 devices (Bake time: 24h).\n\u2022 Wave 4 (69%):  100,000 \u00d7 0.69 = 69,000 devices (Final wave).\n\u2022 Total Rollout Duration = 3 waves \u00d7 24 hours = 72 hours (3 days) to 100% completion.\n\nStep 2: Compare Blast Radius (Failed Devices) on Hidden Bug\nSuppose a hidden memory leak causes 10% of upgraded devices to crash:\n\u2022 Scenario A: Immediate 100% Big Bang Rollout\n  Failed Devices = 100,000 \u00d7 0.10 = 10,000 failed electricity meters!\n  Consequence: Catastrophic utility outage, major regulatory fines, and grid instability.\n\n\u2022 Scenario B: Progressive Canary Rollout (Caught in Wave 1)\n  During Wave 1, only 1,000 devices are running the new firmware.\n  Failed Devices = 1,000 \u00d7 0.10 = 100 devices.\n  The automated Prometheus circuit breaker detects the 10% crash rate within 15 minutes of Wave 1 launch.\n  The deployment is instantly halted. Waves 2, 3, and 4 are NEVER deployed!\n  Net Devices Saved = 10,000 - 100 = 9,900 devices protected from failure (99% reduction in blast radius!).\n\nStep 3: Calculate Recovery Time and Operational Impact\n\u2022 Rollback execution per device = 8 minutes.\n\u2022 Under Big Bang: 10,000 crashed devices requiring technician truck rolls or saturated cellular rollback bandwidth -> Network saturated, recovery takes days.\n\u2022 Under Canary: 100 devices rolled back over cellular in under 10 minutes (MTTR = 10 minutes).",
        "conclusion": "Progressive canary rollouts reduce deployment blast radius by 99%, transforming what would have been a catastrophic enterprise disaster into a minor, contained operational incident."
      }
    },
    "teacherNotes": {
      "eli5": "A canary rollout is named after coal miners who carried a canary into the coal mine: if dangerous carbon monoxide gas was leaking, the canary got sick first, warning the miners to exit before anyone was hurt. In IoT, we deploy new code to 1% of our devices first (our digital canaries). If they crash, our automated circuit breakers immediately stop the rollout and save the other 99% of our fleet from danger.",
      "icebreaker": "Ask the room: 'Who here has ever pushed a code update on a Friday afternoon that crashed production?' Let them laugh, and then ask: 'Now imagine that code update went to 100,000 sensors on utility poles across 5 countries with no physical keyboards or screens. How do you fix it?' This introduces DevSecOps and automated canary rollouts.",
      "liveDemo": "Open the terminal and run a Docker container simulation showing cgroup limits: run a Python script with an intentional memory leak inside a container capped at 64MB of RAM. Show the trainees the kernel dmesg log where the Linux OOM killer terminates only that single container, while the rest of the system continues running unaffected.",
      "whiteboard": "DRAW THE GITOPS CANARY PIPELINE ON THE CHALKBOARD:\n\n[ Git Repository ] (github.com/enterprise/iot-firmware)\n        |\n   (git push commit: v2.1.0)\n        v\n[ CI/CD Pipeline ] -> [ Trivy CVE Security Scan ] -> [ ECDSA Signer ]\n        |\n        v\n[ ArgoCD / Fleet Orchestrator ]\n        |\n        +-----> WAVE 1: [ 1% Canaries ] (1,000 Devices)\n        |            |\n        |       (Prometheus Monitoring: Error Rate < 0.5%?)\n        |            \u251c\u2500\u2500 [ BREACH! ] -> TRIPPED CIRCUIT BREAKER (AUTO-ROLLBACK)\n        |            \u2514\u2500\u2500 [ HEALTHY ]\n        v                  |\n   WAVE 2: [ 5% Cohort ]   | (After 24h Bake Time)\n        v                  |\n   WAVE 3: [ 25% Fleet ] <-+\n        v\n   WAVE 4: [ 100% General Availability ]",
      "traps": [
        "The Big Bang Deployment Trap: Pushing a firmware or container update to 100% of field devices simultaneously. If a latent bug emerges, the entire fleet bricks at once, requiring multi-million-dollar physical recall campaigns.",
        "The Missing Cgroup Limits Trap: Deploying edge containers on Linux gateways without specifying CPU and memory resource limits. A memory leak in one third-party container exhausts all gateway RAM, causing the kernel to crash and killing the industrial safety controller.",
        "The Verbose Log Bandwidth Trap: Setting log levels to DEBUG in production edge devices. The gateways transmit gigabytes of text logs over cellular networks, generating tens of thousands of dollars in cellular overage charges.",
        "The Factory Secret Hardcoding Trap: Storing the same master bootstrap password inside every device manufactured at the factory. An attacker extracts the key from one scrap device and can impersonate any device in the fleet."
      ],
      "faqs": [
        {
          "q": "What is the difference between an LwM2M Bootstrap Server and a standard LwM2M Server?",
          "a": "An LwM2M Bootstrap Server is a highly secure gateway used solely during the initial commissioning phase to provision operational credentials, server URLs, and access rights. A standard LwM2M Server is the day-to-day operational server that manages ongoing telemetry, device configuration, and application updates."
        },
        {
          "q": "Why is K3s preferred over standard Kubernetes (k8s) for edge gateways?",
          "a": "Standard Kubernetes requires multi-gigabyte memory footprints and complex etcd multi-node clusters. K3s packages the entire control plane into a single binary requiring less than 512 MB of RAM, replaces etcd with embedded SQLite, and eliminates legacy cloud-provider dependencies while maintaining 100% CNCF Kubernetes API compliance."
        },
        {
          "q": "How does OpenTelemetry distributed tracing work across an MQTT broker?",
          "a": "OpenTelemetry utilizes W3C Trace Context standards. When publishing an MQTT message, the client injects the trace ID and span ID into the MQTT v5.0 User Properties header (traceparent). Downstream microservices extracting the message from the broker or Kafka read this header and continue the span, preserving end-to-end trace visibility."
        },
        {
          "q": "What is an Automated Circuit Breaker in continuous deployment?",
          "a": "An automated circuit breaker is an algorithmic health check in a CI/CD orchestrator (like ArgoCD). During a canary deployment, it continuously queries real-time metrics (e.g. HTTP 5xx errors, MQTT disconnections, device reboots). If the error metric breaches a predefined threshold, the circuit breaker trips, halting the rollout and automatically reverting the fleet to the previous stable release."
        },
        {
          "q": "What is Cryptographic Zeroization during device decommissioning?",
          "a": "Cryptographic Zeroization is the irreversible erasure of all sensitive security parameters (private keys, symmetric master keys, certificates, Wi-Fi credentials) by overwriting the physical memory blocks with zeros or random noise, ensuring that discarded or recycled hardware cannot be interrogated to recover enterprise secrets."
        },
        {
          "q": "Why are Prometheus metrics pull-based, and how does that work with sleeping IoT edge devices?",
          "a": "Prometheus normally scrapes HTTP /metrics endpoints on servers. For sleeping or firewall-protected IoT devices that cannot accept incoming HTTP connections, an intermediate Prometheus Pushgateway is used: the device pushes its metrics to the Pushgateway upon waking, and Prometheus scrapes the Pushgateway on the local network."
        }
      ]
    },
    "slides": [
      {
        "title": "Module 7: The Complete Device Lifecycle",
        "bullets": [
          "Birth: Secure factory silicon key injection and eFuse lock-down.",
          "Dormancy: Ultra-deep sleep warehouse staging (<1 \u00b5A battery preservation).",
          "Onboarding: Automated Zero-Touch Provisioning (ZTP) via LwM2M Bootstrap.",
          "Retirement: Cryptographic Zeroization erasing all private keys and certificates."
        ],
        "codeOrDiagram": "Device Lifecycle Stages:\n[ Silicon Factory ] -> [ Warehouse ] -> [ Field Installation ] -> [ In-Life Operation ] -> [ Decommission ]\n  Inject Root Keys       Dormant <1\u00b5A      ZTP / LwM2M Join         Canary Updates           Zeroize Keys",
        "speakerNotes": "Walk through the entire journey of an IoT device. Emphasize that security and operations must be planned from before the device leaves the factory until it is scrapped."
      },
      {
        "title": "OMA LwM2M: Standardized Zero-Touch Provisioning",
        "bullets": [
          "Built on CoAP over DTLS: Lightweight, binary, and RESTful resource tree.",
          "Bootstrap Server: Dedicated credential issuer decoupling manufacturing from operations.",
          "Numerical Object Model: Standardized IDs for Security (0), Server (1), Device (3), FOTA (5).",
          "Remote Management: Standardized reboot, factory reset, and firmware update triggers."
        ],
        "codeOrDiagram": "LwM2M Bootstrap Sequence:\n[ New Device ] ----- 1. CoAP POST (Factory Cert) ----> [ Bootstrap Server ]\n[ New Device ] <---- 2. Provision Operational Certs --- [ Bootstrap Server ]\n      |\n      v (Connect to Production)\n[ New Device ] ===== 3. mTLS / CoAP Session =========> [ Production LwM2M Server ]",
        "speakerNotes": "Show trainees why LwM2M is the global standard in telecom IoT. Instead of inventing proprietary JSON formats to reboot a device or check battery level, LwM2M standardizes every command."
      },
      {
        "title": "Edge Observability: Metrics, Traces & Logs",
        "bullets": [
          "Prometheus Metrics: Lightweight numerical counters and gauges (CPU, RAM, Radio SNR).",
          "OpenTelemetry Tracing: Standardized W3C 'traceparent' headers tracing end-to-end hops.",
          "Structured JSON Logging: Low-overhead structured logs forwarded via Fluentbit to Loki.",
          "Edge Health Monitoring: Detecting battery degradation and network drops before failure."
        ],
        "codeOrDiagram": "Distributed Trace Context Flow:\n[ Sensor ] -> traceparent: 00-4bf92f...-01 -> [ Edge Gateway ]\n                                                   |\n                                                   v\n[ Grafana Tempo ] <--- (Span 3) <--- [ Kafka ] <--- (Span 2) <--- [ EMQX ]",
        "speakerNotes": "Explain distributed tracing. In an enterprise IoT pipeline with 5 microservices between sensor and database, OpenTelemetry traceparent headers allow you to pinpoint the exact 100ms bottleneck."
      },
      {
        "title": "Edge Container Orchestration: K3s & Cgroups",
        "bullets": [
          "The Edge Challenge: Running modern microservices on constrained gateways (512 MB RAM).",
          "K3s Architecture: Single-binary Kubernetes with embedded SQLite replacing heavy etcd.",
          "Control Groups (Cgroups): Enforcing strict CPU and memory limits per container.",
          "Failure Isolation: Memory leaks terminate the rogue container without taking down the OS."
        ],
        "codeOrDiagram": "K3s Pod Resource Quotas:\nresources:\n  limits:\n    memory: \"128Mi\" # Kernel OOM kills container if exceeded!\n    cpu: \"250m\"     # Throttles container to 25% of single CPU core",
        "speakerNotes": "Make sure trainees understand why resource limits are mandatory on edge hardware. Without cgroups, a memory leak in a logging container will crash the entire industrial edge computer."
      },
      {
        "title": "GitOps & Progressive Canary Rollouts",
        "bullets": [
          "The 'Big Bang' Fallacy: Updating 100,000 devices at once risks total fleet bricking.",
          "GitOps Declarative Delivery: Managing edge deployments via Git commits and pull requests.",
          "Canary Waves: Deploying in phased cohorts (1% -> 5% -> 25% -> 100%).",
          "Automated Circuit Breakers: Real-time Prometheus metrics triggering instant auto-rollbacks."
        ],
        "codeOrDiagram": "Canary Rollout Waves:\nWave 1: [  1% Canaries  ] -> Wait 24h -> Error Rate < 0.2%?\nWave 2: [  5% Pioneers  ] -> Wait 24h -> Health OK?\nWave 3: [  25% Cohort   ] -> Wait 24h -> Stability Verified?\nWave 4: [ 100% Complete ] -> FULL FLEET DEPLOYED SAFELY!",
        "speakerNotes": "Conclude Module 7. Stress that in modern enterprise IoT DevSecOps, deploying updates slowly with automated circuit breakers is the only professional way to manage fleet risk."
      }
    ],
    "lab": {
      "title": "Edge DevSecOps: Container Resource Limits & Canary Deployment Simulation",
      "overview": "Trainees examine Kubernetes K3s edge deployment manifests, configure Linux cgroup memory and CPU limits, and simulate an automated progressive canary rollout with circuit breaker auto-rollback.",
      "topology": "[ GitOps Repository ] ---> [ ArgoCD Orchestrator ] ---> [ Fleet Rollout Engine ]\n                                                                \u251c\u2500\u2500 Wave 1: 1% Canaries\n                                                                \u2514\u2500\u2500 Circuit Breaker Monitor\n                                                                        \u251c\u2500\u2500 Error Spike? -> ROLLBACK\n                                                                        \u2514\u2500\u2500 Healthy? -> Next Wave",
      "virtualSteps": [
        "Open your terminal and navigate to the project directory: cd iot-teacher-companion",
        "Inspect the Docker Capstone multi-container definitions in docker-compose.yml.",
        "Review container healthcheck configurations for EMQX, InfluxDB, and Grafana.",
        "Simulate a canary deployment rollout across 10,000 virtual nodes using the interactive simulator.",
        "Observe the circuit breaker trigger when artificial error rates are injected into Wave 1."
      ],
      "physicalSteps": [
        "Log into an edge Linux gateway (Raspberry Pi or Industrial PC) via SSH.",
        "Install lightweight K3s: 'curl -sfL https://get.k3s.io | sh -'.",
        "Deploy a sample edge protocol gateway pod with memory limit set to 64MB.",
        "Execute a stress-test command inside the container to force memory consumption above 64MB.",
        "Observe the Linux kernel OOM killer terminate only that container using 'kubectl get pods' and 'dmesg'."
      ],
      "verifyCommand": "python3 labs/verify_capstone_pipeline.py",
      "emergencyTable": [
        {
          "symptom": "K3s pod enters 'CrashLoopBackOff' immediately after deployment",
          "cause": "Container memory limit was configured lower than the application's minimum JVM or Python runtime startup requirement.",
          "diagnosis": "Run 'kubectl describe pod <pod_name>' and check Termination Reason: OOMKilled.",
          "quickFixCmd": "python3 -c \"print('Increase memory limit from 64Mi to 128Mi in deployment manifest')\""
        },
        {
          "symptom": "Canary rollout halts permanently at Wave 1 without progressing",
          "cause": "Prometheus metric query timed out or returned no data, causing the CI/CD pipeline to safely pause.",
          "diagnosis": "Verify Prometheus scraper connectivity to edge gateway /metrics endpoint.",
          "quickFixCmd": "python3 -c \"print('Check Prometheus targets UI at http://localhost:9090/targets for endpoint health')\""
        },
        {
          "symptom": "Edge gateway flash drive fills to 100% capacity within 2 weeks",
          "cause": "Docker container logging was un-configured, allowing JSON log files to grow indefinitely on disk.",
          "diagnosis": "Run 'du -sh /var/lib/docker/containers/*' to locate massive log files.",
          "quickFixCmd": "python3 -c \"print('Configure /etc/docker/daemon.json with max-size: 10m and max-file: 3 log rotation')\""
        },
        {
          "symptom": "OpenTelemetry trace context lost between edge gateway and backend consumer",
          "cause": "Intermediary MQTT broker bridge stripped custom MQTT v5.0 User Properties during message forwarding.",
          "diagnosis": "Inspect broker bridge configuration to ensure User Property preservation is enabled.",
          "quickFixCmd": "python3 -c \"print('Enable user_property_forwarding = true in broker bridge configuration')\""
        }
      ]
    },
    "exam": [
      {
        "q": "Under the OMA LwM2M standard, what is the specific role of the LwM2M Bootstrap Server during initial field commissioning of a new sensor?",
        "options": [
          "It charges the device's battery using radio waves.",
          "It authenticates the device using factory credentials and dynamically provisions operational server URIs, access control permissions, and new production X.509 security certificates before handing off to the operational server.",
          "It displays a web dashboard for consumers.",
          "It replaces the device's operating system."
        ],
        "correctIndex": 1,
        "explanation": "The LwM2M Bootstrap Server decouples factory production from operations. It provides an initial rendezvous point where the device is securely provisioned with operational keys and directed to its production server."
      },
      {
        "q": "Why is deploying an automated Progressive Canary Rollout policy (e.g. 1% -> 5% -> 25% -> 100%) considered a mandatory DevSecOps practice for large IoT fleets?",
        "options": [
          "It allows engineers to leave work early on Fridays.",
          "It confines the blast radius of unexpected firmware bugs or network lockups to a tiny initial cohort (1%), allowing automated circuit breakers to detect failures and roll back before the entire fleet is bricked.",
          "Canary rollouts eliminate the need for software testing.",
          "Cellular operators prohibit upgrading more than 100 devices at a time."
        ],
        "correctIndex": 1,
        "explanation": "If a firmware update contains an undiscovered bug, deploying to 100% of devices bricks the entire fleet. Canary rollouts limit the risk to a tiny test cohort (1%), allowing automated circuit breakers to abort the rollout if errors occur."
      },
      {
        "q": "In a distributed IoT system where telemetry flows from an edge gateway through MQTT, Kafka, and microservices into a database, what does an OpenTelemetry 'traceparent' header provide?",
        "options": [
          "It contains the GPS coordinates of the device's parents.",
          "It propagates a globally unique Trace ID and Span ID across heterogeneous network hops, allowing distributed tracing systems to correlate logs and measure exact latency contributions across every individual microservice.",
          "It encrypts the payload using quantum ciphers.",
          "It verifies that the sensor has a valid SIM card."
        ],
        "correctIndex": 1,
        "explanation": "The W3C Traceparent header carries the Trace ID across network boundaries. Every microservice that processes the message logs spans tied to that ID, allowing observability tools to visualize the complete end-to-end latency path."
      },
      {
        "q": "What is the primary operational consequence of running edge containers on an embedded Linux gateway without configuring Linux Control Group (cgroup) memory limits?",
        "options": [
          "The container will run 10x slower.",
          "A memory leak in a non-critical container (e.g. a logging agent) can consume all system physical RAM and swap space, triggering an uncoordinated Linux Out-Of-Memory (OOM) kernel crash that can terminate the critical industrial control process.",
          "The gateway will disconnect from Wi-Fi.",
          "The container image will be deleted from disk."
        ],
        "correctIndex": 1,
        "explanation": "Without cgroup limits, a single container with a memory leak can exhaust all RAM on the edge gateway. The Linux kernel OOM killer will randomly terminate processes, potentially killing the critical industrial safety controller."
      }
    ]
  },
  {
    "id": 8,
    "title": "Enterprise, Telecom, and Edge Integration (Advanced/Expert)",
    "duration": "4 Hours (Decentralized AI, Digital Twins & 5G Core Integration)",
    "badge": "Enterprise & Telecom",
    "objective": "Implement decentralized Federated Learning (FedAvg algorithm) across distributed edge nodes, author formal Digital Twin models using Digital Twins Definition Language (DTDL v2), and architect private 5G Standalone core integrations featuring Network Slicing (URLLC/mMTC) and eUICC remote SIM provisioning.",
    "lecture": {
      "title": "Decentralized Edge Intelligence, Digital Twins, and 5G Core Telecom Slicing",
      "subtitle": "Federated Averaging Math, DTDL Graph Synchronization, 5G Standalone SBA, Network Slicing, and eSIM Architecture",
      "sections": [
        {
          "heading": "1. Why Centralized Machine Learning Fails at the Industrial Edge: The Federated Imperative",
          "content": "Traditional machine learning assumes that all training data can be centralized into a single cloud data lake. In large-scale industrial IoT, this architecture fails for three fundamental reasons:\n\n1. The Bandwidth Bottleneck:\nA fleet of 5,000 industrial Computer Vision inspection cameras sampling 1080p video generates over 25 Terabytes of raw video per hour. Streaming this data continuously to AWS or Azure would saturate enterprise internet uplinks and cost millions of dollars in bandwidth.\n\n2. Data Privacy & Sovereign Regulation (GDPR / HIPAA / Industrial Secrets):\nHospitals cannot transmit patient medical telemetry to foreign cloud servers. Semiconductor fabrication plants treat wafer defect images as classified corporate secrets and legally prohibit them from leaving the on-premise network.\n\n3. The Solution: Federated Learning (FL):\nInstead of bringing the data to the model, Federated Learning brings the model to the data!\n\u2022 Raw training data remains strictly local on the edge gateway or device.\n\u2022 Local nodes train models locally on their private data.\n\u2022 Nodes transmit only mathematical model parameters (weight updates and gradients) to a central Aggregation Server.\n\u2022 The central server aggregates updates using the Federated Averaging (FedAvg) algorithm and broadcasts the improved global model back to all nodes.",
          "formula": "Federated Averaging Algorithm: \\theta_{t+1} = \\sum_{k=1}^K \\frac{n_k}{n} \\theta_k^{t+1}   (Weighted Average of Local Weights)"
        },
        {
          "heading": "2. Federated Averaging (FedAvg) Mechanics & Non-IID Data Challenges",
          "content": "The Federated Averaging (FedAvg) cycle executes in five sequential steps:\n\n1. Global Model Broadcast:\nThe central parameter server initializes a global model with weights \u03b8_t and broadcasts it to participating edge nodes.\n\n2. Local On-Device Training:\nEach edge node k receives \u03b8_t, loads its private local dataset D_k (containing n_k samples), and trains locally for E epochs using Stochastic Gradient Descent (SGD):\n\u03b8_k^{t+1} = \u03b8_t - \u03b7 \u2207L(\u03b8_t; D_k).\n\n3. Weight Delta Upload:\nEach edge node sends its updated weights \u03b8_k^{t+1} (or weight deltas \u0394\u03b8_k) back to the central server. Raw training samples never leave the node!\n\n4. Server Aggregation:\nThe central server computes a weighted average of all received parameters, proportional to the number of training samples n_k each node contributed:\n\u03b8_{t+1} = \u2211_{k=1}^K (n_k / n) \u03b8_k^{t+1}   (where n = \u2211 n_k).\n\n5. Convergence & Non-IID Data Skew:\nIn real industrial plants, local data is Non-IID (Not Independent and Identically Distributed): Plant A in Germany stamps steel automotive parts; Plant B in Texas stamps aluminum aircraft panels. Their data distributions differ widely. If aggregation is unweighted or local epochs E are too large, local models diverge. Advanced FL uses FedProx (adding a proximal regularization term) to prevent divergence under non-IID conditions.",
          "code": "# Python Federated Averaging (FedAvg) Server Aggregation Engine\nimport numpy as np\n\ndef federated_averaging(local_model_weights, sample_counts):\n    \"\"\"\n    Aggregates local model weights weighted by sample counts:\n    local_model_weights: List of numpy arrays [weights_node1, weights_node2, ...]\n    sample_counts: List of integers [n1, n2, ...]\n    \"\"\"\n    total_samples = sum(sample_counts)\n    global_weights = np.zeros_like(local_model_weights[0])\n    \n    for weights, count in zip(local_model_weights, sample_counts):\n        weight_factor = count / total_samples\n        global_weights += weights * weight_factor\n        \n    return global_weights"
        },
        {
          "heading": "3. Enterprise Digital Twins: Digital Twins Definition Language (DTDL v2)",
          "content": "A Digital Twin is a comprehensive digital representation of an individual physical asset, component, or system that models its real-time telemetry, physical properties, relational topology, and operational behavior.\n\nThe Open W3C / Azure Digital Twins Definition Language (DTDL v2):\nDTDL models assets as semantic JSON-LD graphs consisting of four fundamental primitives:\n1. Telemetry: Observable, transient time-series data emitted by the physical asset (e.g., current temperature, vibration RMS, motor speed).\n2. Properties: State values representing configuration or asset condition (e.g., firmwareVersion, maxPressureRating). Supports read-only properties (reported by device) and read-write properties (desired by cloud).\n3. Commands: Executable methods that can be invoked on the physical asset (e.g., emergencyShutdown, recalibratePressureSensor).\n4. Relationships: Graph connections linking assets together (e.g., Motor 'isInstalledIn' PumpStation; PumpStation 'feedsInto' Pipeline).\n\nBi-Directional State Synchronization:\nThe twin maintains two states: Reported State (what the device physically is) and Desired State (what enterprise business logic wants it to be). When an ERP system modifies Desired State, the twin engine calculates the JSON delta, routes the change down to the device over MQTT, and updates Reported State only when the physical actuator confirms execution.",
          "code": "// Digital Twins Definition Language (DTDL v2) Schema\n{\n  \"@context\": \"dtmi:dtdl:context;2\",\n  \"@id\": \"dtmi:enterprise:industrial:CentrifugalPump;1\",\n  \"@type\": \"Interface\",\n  \"displayName\": \"Industrial Centrifugal Pump\",\n  \"contents\": [\n    {\n      \"@type\": \"Telemetry\",\n      \"name\": \"hydraulicPressure\",\n      \"schema\": \"double\",\n      \"unit\": \"bar\"\n    },\n    {\n      \"@type\": \"Property\",\n      \"name\": \"targetRpm\",\n      \"schema\": \"integer\",\n      \"writable\": true\n    },\n    {\n      \"@type\": \"Command\",\n      \"name\": \"emergencyBrake\",\n      \"request\": { \"name\": \"reason\", \"schema\": \"string\" },\n      \"response\": { \"name\": \"success\", \"schema\": \"boolean\" }\n    },\n    {\n      \"@type\": \"Relationship\",\n      \"name\": \"poweredBy\",\n      \"target\": \"dtmi:enterprise:industrial:ElectricMotor;1\"\n    }\n  ]\n}"
        },
        {
          "heading": "4. 5G Standalone (SA) Core Architecture: Service-Based Architecture (SBA)",
          "content": "5G is not merely 'faster 4G'; 5G Standalone (5G SA) replaces legacy telecommunications hardware with a cloud-native, microservices-based architecture known as the Service-Based Architecture (SBA):\n\nCore 5G Network Functions (NFs):\n\u2022 AMF (Access and Mobility Management Function): Handles device connection, authentication, and mobility management.\n\u2022 SMF (Session Management Function): Allocates IP addresses and manages data sessions.\n\u2022 UPF (User Plane Function): The high-speed data routing engine that forwards user traffic between the 5G radio network (gNodeB) and external data networks.\n\u2022 NEF (Network Exposure Function): Standardized REST API gateway allowing enterprise cloud platforms to interact directly with the 5G core (e.g., querying device location, provisioning QoS flows, managing network slices).\n\nLocal Breakout via Edge UPF:\nIn 4G, all device traffic traveled back to the telecom operator's centralized national core network (hundreds of miles away), introducing 30 to 80 milliseconds of round-trip latency.\nIn private 5G, the User Plane Function (UPF) is deployed directly on-premise inside the factory. Sensor traffic breaks out locally into the factory LAN with under 5 milliseconds of latency, never traversing public internet cables!",
          "formula": "Private 5G Edge Latency: T_{radio} (<1ms) + T_{UPF\\_local} (<1ms) + T_{EdgeCompute} (<3ms) = T_{Total} < 5ms"
        },
        {
          "heading": "5. 5G Network Slicing & Remote SIM Management (eSIM / eUICC)",
          "content": "Network Slicing allows a single physical 5G radio network to be sliced into multiple independent virtual end-to-end networks, each customized with strict Quality of Service (QoS) guarantees:\n\nStandardized Slice Types (Slice/Service Type - SST):\n\u2022 SST 1: Enhanced Mobile Broadband (eMBB) - High throughput for 4K video surveillance and AR maintenance headsets (gigabits/sec).\n\u2022 SST 2: Ultra-Reliable Low-Latency Communications (URLLC) - Sub-millisecond latency (<1 ms) with 99.999% packet delivery reliability for automated guided vehicles (AGVs) and industrial robotic safety interlocks.\n\u2022 SST 3: Massive Machine Type Communications (mMTC) - High connection density (up to 1,000,000 devices per km\u00b2) with low power consumption for utility smart metering.\n\neSIM and Remote SIM Provisioning (GSMA SGP.32):\nTraditional plastic SIM cards are physically soldered into thousands of field assets. If an enterprise changes telecom carriers, physically replacing 50,000 SIM cards would cost millions of dollars.\neUICC (Embedded Universal Integrated Circuit Card):\n\u2022 A secure hardware chip permanently soldered onto the PCB.\n\u2022 Remote SIM Provisioning (RSP): Allows the enterprise to download and switch mobile network operator (MNO) carrier profiles over-the-air (OTA) via an SM-DP+ (Subscription Manager Data Preparation) server, eliminating truck rolls forever.",
          "code": "# 5G Network Slicing Configuration Parameter (S-NSSAI)\n# S-NSSAI = Slice / Service Type (SST, 8 bits) + Slice Differentiator (SD, 24 bits)\n# SST 1 = eMBB | SST 2 = URLLC | SST 3 = mMTC\n\nnetwork_slice_profile = {\n    \"sst\": 2, # URLLC: Ultra-Reliable Low-Latency\n    \"sd\": \"0xA1B2C3\", # Factory Enterprise Slice Identifier\n    \"qos_flow\": {\n        \"5qi\": 82, # 5G QoS Identifier: Delay-critical GBR (Latency < 10ms, Packet Loss < 10^-5)\n        \"max_latency_ms\": 5.0,\n        \"guaranteed_bit_rate_mbps\": 100.0\n    }\n}"
        }
      ],
      "caseStudy": {
        "title": "Smart Manufacturing Semiconductor Cleanroom: Autonomous Guided Vehicles (AGVs)",
        "scenario": "A state-of-the-art semiconductor fabrication plant deployed 150 Autonomous Guided Vehicles (AGVs) to transport silicon wafer pods (valued at $500,000 per pod) between photolithography machines across a 50,000 m\u00b2 cleanroom.",
        "problem": "The original AGVs operated over industrial 5 GHz Wi-Fi. Wi-Fi access point handovers caused transient latency spikes of 250 milliseconds. When an emergency stop command dropped during handover, an AGV collided with a cleanroom pillar, damaging $2M in silicon wafers and halting factory production for 14 hours.",
        "architecture": "1. Private 5G Standalone (SA) Network: Deployed 28 indoor 5G gNodeB small-cell radios operating on dedicated CBRS / 3.7 GHz enterprise spectrum.\n2. 5G Network Slicing (URLLC): Dedicated SST 2 slice with 5QI priority 82, guaranteeing sub-5ms round-trip latency and 99.999% packet delivery.\n3. On-Premise Local Breakout (Edge UPF): UPF container deployed directly in the cleanroom server room; AGV telemetry breaks out directly to the real-time ROS (Robot Operating System) fleet controller with zero public internet routing.\n4. Federated Fleet Navigation: AGVs run local obstacle avoidance models, sharing obstacle point clouds via decentralized Federated Learning to update a shared 3D factory map.",
        "outcome": "Handovers occurred seamlessly with zero dropped packets (sub-2ms latency). Over 18 months of operation, AGV collisions fell to zero, protecting tens of millions of dollars in silicon yields."
      },
      "workedExample": {
        "title": "Federated Averaging (FedAvg) Mathematical Aggregation Calculation",
        "problem": "Three manufacturing plants (Plant 1 in Munich, Plant 2 in Austin, and Plant 3 in Tokyo) train a shared 3-weight predictive maintenance neural network layer using Federated Learning. The local model weights and the number of training samples recorded at each plant during the current training round are: Plant 1: n1 = 5,000 samples, weights \u03b81 = [0.450, -0.120, 0.880]; Plant 2: n2 = 12,000 samples, weights \u03b82 = [0.520, -0.090, 0.790]; Plant 3: n3 = 3,000 samples, weights \u03b83 = [0.380, -0.150, 0.910]. Calculate the updated Global Model Weights (\u03b8_{t+1}) using the FedAvg algorithm.",
        "stepByStepSolution": "Step 1: Calculate Total Fleet Training Samples\nn = n1 + n2 + n3 = 5,000 + 12,000 + 3,000 = 20,000 total samples.\n\nStep 2: Calculate Proportional Weighting Factor for Each Plant\n\u2022 Weight Factor Plant 1 (w1) = 5,000 / 20,000 = 0.25 (25.0%).\n\u2022 Weight Factor Plant 2 (w2) = 12,000 / 20,000 = 0.60 (60.0%).\n\u2022 Weight Factor Plant 3 (w3) = 3,000 / 20,000 = 0.15 (15.0%).\nVerification: 0.25 + 0.60 + 0.15 = 1.00 (100%).\n\nStep 3: Calculate Weighted Average for Each Individual Model Parameter\nFormula: \u03b8_global[i] = (w1 \u00d7 \u03b81[i]) + (w2 \u00d7 \u03b82[i]) + (w3 \u00d7 \u03b83[i])\n\n\u2022 Parameter 1:\n  \u03b8_global[0] = (0.25 \u00d7 0.450) + (0.60 \u00d7 0.520) + (0.15 \u00d7 0.380)\n  \u03b8_global[0] = 0.1125 + 0.3120 + 0.0570 = 0.4815.\n\n\u2022 Parameter 2:\n  \u03b8_global[1] = (0.25 \u00d7 -0.120) + (0.60 \u00d7 -0.090) + (0.15 \u00d7 -0.150)\n  \u03b8_global[1] = -0.0300 - 0.0540 - 0.0225 = -0.1065.\n\n\u2022 Parameter 3:\n  \u03b8_global[2] = (0.25 \u00d7 0.880) + (0.60 \u00d7 0.790) + (0.15 \u00d7 0.910)\n  \u03b8_global[2] = 0.2200 + 0.4740 + 0.1365 = 0.8305.\n\nStep 4: Pedagogical Conclusion\nThe updated Global Model Weights are: \u03b8_{t+1} = [0.4815, -0.1065, 0.8305].\nNotice how Plant 2 (Austin) exerted the strongest influence on the resulting global parameters because it contributed 60% of the training data.",
        "conclusion": "The FedAvg weighted average produces a global model that reflects the collective intelligence of all three plants while zero raw telemetry ever left the factory gates."
      }
    },
    "teacherNotes": {
      "eli5": "Federated Learning is like a team of master chefs in three different restaurants who want to invent the world's best soup recipe. Instead of shipping thousands of heavy barrels of broth and vegetables across the ocean, each chef cooks locally in their own kitchen, tastes their soup, writes down adjustments to the salt and spice measurements on a small postcard, and mails only the recipe numbers to head office. Head office averages the recipe adjustments and mails the new master recipe back to everyone.",
      "icebreaker": "Ask the trainees: 'If you are the CTO of a hospital network with 20 MRI machines, why can't you upload all the brain scans into AWS to train an AI tumor detection model?' Lead them to explore patient privacy laws (HIPAA/GDPR), massive raw file sizes, and hospital liability\u2014introducing Federated Learning.",
      "liveDemo": "Run the federated learning simulation script live: python3 labs/federated_learning_sim.py. Show the terminal output where 5 factory edge nodes train locally on simulated bearing data, upload their model weights, and the server executes FedAvg aggregation. Show the trainees the loss convergence curve decreasing over 10 rounds.",
      "whiteboard": "DRAW THE FEDERATED LEARNING & 5G SLICING ARCHITECTURE:\n\n[ FEDERATED LEARNING CYCLE ]\n               +-----------------------------+\n               | CENTRAL PARAMETER SERVER    |\n               | (Aggregates: FedAvg Engine) |\n               +-----------------------------+\n                   |                     ^\n    Broadcasts     |                     | Uploads Only\n    Global Weights |                     | Weight Deltas (\u0394\u03b8)\n                   v                     |\n          +-----------------+   +-----------------+\n          | EDGE NODE 1     |   | EDGE NODE 2     |\n          | (Plant Berlin)  |   | (Plant Tokyo)   |\n          | [Private Data]  |   | [Private Data]  |\n          | Trains Locally  |   | Trains Locally  |\n          +-----------------+   +-----------------+\n\n[ 5G STANDALONE NETWORK SLICING ]\n  Physical 5G Radio -> gNodeB Small-Cell Radio Tower\n         |\n         +--- Slice 1: eMBB  -> 4K Inspection Video (High Bandwidth)\n         +--- Slice 2: URLLC -> Robot Safety Interlock (<1ms Latency!)\n         +--- Slice 3: mMTC  -> 100k Environmental Sensors (Low Power)",
      "traps": [
        "The Non-IID Weight Divergence Trap: Running 50 local training epochs on edge nodes before communicating with the parameter server. Under skewed, non-IID data distributions, each local model overfits to its local environment, and averaging their weights produces a degraded global model.",
        "The Wi-Fi Handover Trap: Using industrial Wi-Fi for autonomous vehicles or mobile robotics. Wi-Fi client-directed roaming introduces 100ms to 500ms latency spikes during access point handovers, causing moving robots to halt or collide.",
        "The Desired-Reported State Sync Loop Trap: Creating a digital twin where the cloud twin updates the reported state before the physical device has confirmed execution. If the actuator jams or loses power, the twin shows success while the physical valve is still open.",
        "The Plastic SIM Lock-in Trap: Soldering consumer plastic SIM cards into 50,000 outdoor utility sensors. When the carrier doubles data rates 3 years later, the enterprise has no leverage because swapping SIM cards requires physical truck rolls."
      ],
      "faqs": [
        {
          "q": "What is the mathematical difference between FedAvg and standard Distributed SGD?",
          "a": "In Distributed SGD (used in data centers), nodes compute gradients for a single mini-batch and synchronize gradients with the server on every single step over gigabit fiber. In Federated Averaging (FedAvg), edge nodes perform multiple local epochs of training independently on their local data before transmitting model weights over slow, high-latency wireless networks, drastically reducing communication frequency."
        },
        {
          "q": "What is the difference between a Digital Shadow and a full Digital Twin?",
          "a": "A Digital Shadow is a one-way data flow: changes in the physical asset are reflected in the digital model, but changes in the digital model do not automatically actuate the physical asset. A full Digital Twin is a closed-loop bi-directional system: telemetry updates the digital model, and cloud optimization algorithms automatically push desired setpoint changes back to physically control the asset."
        },
        {
          "q": "What does a 5G User Plane Function (UPF) local breakout do?",
          "a": "In traditional cellular networks, all user traffic is routed back through the telecom carrier's regional or national core network before reaching the internet. A local breakout deploys the 5G UPF directly on the enterprise site, terminating the cellular data session locally inside the factory LAN to achieve sub-5 millisecond latency and data sovereignty."
        },
        {
          "q": "What is the difference between an eSIM and an eUICC?",
          "a": "An eSIM is the physical chip (soldered onto the circuit board). eUICC (Embedded Universal Integrated Circuit Card) is the software component inside the eSIM that complies with GSMA standards, allowing multiple mobile network operator (MNO) profiles to be stored and switched over-the-air (OTA) without touching the hardware."
        },
        {
          "q": "What is URLLC in 5G and what makes it different from standard cellular?",
          "a": "URLLC (Ultra-Reliable Low-Latency Communications) is a 5G capability designed for mission-critical industrial automation. It delivers packet transmission latency under 1 millisecond and guarantees 99.999% ('five nines') reliability through mini-slot scheduling, preemptive radio resource allocation, and packet duplication across multiple radio paths."
        },
        {
          "q": "What is Digital Twins Definition Language (DTDL)?",
          "a": "DTDL is an open, W3C-aligned JSON-LD modeling language developed by Microsoft for defining the capabilities of IoT digital twins. It provides a formal schema to model Telemetry, Properties, Commands, and Relationships, allowing enterprise applications to program against a standardized digital model of physical assets."
        }
      ]
    },
    "slides": [
      {
        "title": "Module 8: The Federated Learning Revolution",
        "bullets": [
          "The Edge Dilemma: Raw sensor data is too massive, private, and regulated to centralize.",
          "Federated Paradigm: Bring the model to the data, not the data to the model.",
          "Local On-Device Training: Nodes train locally on private data using SGD.",
          "Federated Averaging (FedAvg): Parameter servers compute weighted weight averages."
        ],
        "codeOrDiagram": "Federated Learning Loop:\n[ Global Model \u03b8_t ]\n       |\n       +---> [ Edge Node 1 ] -> Trains on private data -> Returns \u03b81\n       +---> [ Edge Node 2 ] -> Trains on private data -> Returns \u03b82\n       |\n       v\n[ FedAvg Aggregation ]: \u03b8_{t+1} = (n1/n)*\u03b81 + (n2/n)*\u03b82",
        "speakerNotes": "Walk through why centralizing video or medical data is a failed approach. Explain that with Federated Learning, raw data never leaves the device; only mathematical weight updates are transmitted."
      },
      {
        "title": "Enterprise Digital Twins: DTDL v2 Architecture",
        "bullets": [
          "Digital Twins Definition Language (DTDL): Open semantic JSON-LD asset modeling.",
          "Core Primitives: Telemetry (transient), Properties (state), Commands (actions), Relationships (topology).",
          "Bi-Directional Synchronization: Reconciling Reported State against Desired State.",
          "Enterprise Integration: Binding digital twins directly into SAP ERP and maintenance work orders."
        ],
        "codeOrDiagram": "Digital Twin Graph Topology:\n[ High-Voltage Transformer ]\n       \u251c\u2500\u2500 Telemetry: Oil_Temperature (82.5 \u00b0C)\n       \u251c\u2500\u2500 Property:  Max_MVA_Rating (50 MVA)\n       \u251c\u2500\u2500 Command:   Trigger_Circuit_Breaker()\n       \u2514\u2500\u2500 Relationship: 'feedsSubstation' -> [ Substation Alpha ]",
        "speakerNotes": "Show trainees that a digital twin is not just a 3D CAD drawing. In enterprise software, a digital twin is a living graph database representing the real-time operational state and relationships of physical equipment."
      },
      {
        "title": "5G Standalone (SA) & Service-Based Architecture",
        "bullets": [
          "Cloud-Native Core: Microservices communicating via RESTful APIs over HTTP/2.",
          "Core Functions: AMF (Access), SMF (Session), NEF (Network Exposure), UPF (User Plane).",
          "On-Premise Edge UPF: Local breakout routing industrial traffic directly into factory LAN.",
          "Latency Elimination: Cutting round-trip latency from 80ms down to under 5ms."
        ],
        "codeOrDiagram": "Private 5G Core Layout:\n[ 5G Industrial Radio ] (gNodeB Small-Cell)\n          |\n   (Local Breakout)\n          v\n[ Enterprise Edge UPF ] =====> [ Factory Industrial LAN ] (<5ms!)\n          |\n   (Control Plane Only)\n          v\n[ Cloud 5G Core ] (AMF / SMF / NEF)",
        "speakerNotes": "Explain the difference between 4G and 5G. In 4G, all data leaves the factory. In private 5G with local breakout, all machine telemetry stays inside the factory firewall."
      },
      {
        "title": "5G Network Slicing: Tailored Virtual Networks",
        "bullets": [
          "Single Physical Radio, Multiple Virtual Networks: Guaranteed SLAs per business vertical.",
          "SST 1 (eMBB): Extreme bandwidth for 4K machine vision inspection cameras.",
          "SST 2 (URLLC): Sub-millisecond latency (<1ms) and 99.999% reliability for AGV safety.",
          "SST 3 (mMTC): 1,000,000 devices/km\u00b2 connection density for low-power smart metering."
        ],
        "codeOrDiagram": "Network Slicing Allocation:\nPhysical Spectrum (3.7 GHz)\n\u251c\u2500\u2500 [ SLICE 1: eMBB ]  -> 500 Mbps Bandwidth (High Throughput)\n\u251c\u2500\u2500 [ SLICE 2: URLLC ] -> 1 ms Latency / 99.999% Reliability (Robotics)\n\u2514\u2500\u2500 [ SLICE 3: mMTC ]  -> 100k Devices / Low Duty-Cycle (Sensors)",
        "speakerNotes": "Show trainees how network slicing solves traffic conflicts. In an emergency, a high-bandwidth video stream cannot starve an emergency robot stop command of radio bandwidth."
      },
      {
        "title": "eUICC & Remote SIM Provisioning (GSMA SGP.32)",
        "bullets": [
          "The Plastic SIM Flaw: Soldered plastic SIM cards lock enterprises to a single carrier.",
          "eUICC Architecture: Secure reprogrammable hardware element soldered directly on PCB.",
          "Over-The-Air Carrier Switching: Downloading new MNO profiles via SM-DP+ servers.",
          "Zero-Truck-Roll Economics: Switching cellular carriers across 100k devices in minutes."
        ],
        "codeOrDiagram": "eUICC Remote Provisioning:\n[ Enterprise Cloud ] ---> (API Command) ---> [ SM-DP+ Server ]\n                                                   |\n                                         (OTA Profile Download)\n                                                   v\n[ eUICC Chip on Device ] <== Switches Profile to Local Telecom Operator!",
        "speakerNotes": "Conclude Module 8. Emphasize that for multinational enterprise IoT deployments, eUICC eSIMs are essential to prevent carrier lock-in and avoid multi-million-dollar truck rolls."
      }
    ],
    "lab": {
      "title": "Decentralized Federated Learning & Edge Weight Aggregation",
      "overview": "Trainees run a multi-node Federated Learning simulation: five distributed industrial edge plant nodes train local predictive models on private data, upload weight updates, and execute the FedAvg aggregation algorithm.",
      "topology": "[ 5 Industrial Plant Nodes ] (Decentralized Local Training)\n       \u251c\u2500\u2500 Node 1: Berlin Plant (5,000 samples)\n       \u251c\u2500\u2500 Node 2: Austin Plant (12,000 samples)\n       \u251c\u2500\u2500 Node 3: Tokyo Plant (3,000 samples)\n       \u251c\u2500\u2500 Node 4: Munich Plant (8,000 samples)\n       \u2514\u2500\u2500 Node 5: London Plant (4,000 samples)\n                     |\n                     v (Upload Weight Deltas Only)\n       [ Central Parameter Server: FedAvg Aggregation ]",
      "virtualSteps": [
        "Open your terminal and navigate to the project directory: cd iot-teacher-companion",
        "Launch the federated learning simulation: python3 labs/federated_learning_sim.py",
        "Observe the five local plant nodes training independently on their private local datasets.",
        "Watch the parameter server execute weighted FedAvg aggregation across all model layers.",
        "Examine the printed global loss curve demonstrating convergence across 5 communication rounds."
      ],
      "physicalSteps": [
        "Connect two physical edge devices (e.g. Raspberry Pi CM4 or Jetson Nano) to the local network.",
        "Install PyTorch or TensorFlow on both edge nodes.",
        "Configure Node 1 with synthetic vibration dataset A; configure Node 2 with synthetic dataset B.",
        "Run a Python socket client on each node to send model weight state_dict dictionaries to a central server script.",
        "Verify that global accuracy improves after weight aggregation without raw data exchange."
      ],
      "verifyCommand": "python3 labs/federated_learning_sim.py",
      "emergencyTable": [
        {
          "symptom": "Federated Learning global loss diverges (increases instead of decreasing)",
          "cause": "Extreme non-IID data skew across edge nodes combined with too many local training epochs.",
          "diagnosis": "Check local epoch setting; if E > 5, nodes are drifting away from global consensus.",
          "quickFixCmd": "python3 -c \"print('Reduce local epochs from 10 to 1 and add FedProx proximal penalty')\""
        },
        {
          "symptom": "Edge node fails to upload weights with 'Socket timeout / Connection reset'",
          "cause": "Model weight payload is uncompressed and exceeds the parameter server's maximum socket buffer.",
          "diagnosis": "Inspect size of serialized weight array.",
          "quickFixCmd": "python3 -c \"print('Compress model weights using gzip or quantization before transmission')\""
        },
        {
          "symptom": "5G URLLC slice latency spikes above 20ms",
          "cause": "Traffic was routed through external public internet APN instead of local on-premise UPF breakout.",
          "diagnosis": "Check IP routing table to verify gateway IP belongs to local UPF subnet.",
          "quickFixCmd": "python3 -c \"print('Verify cellular modem APN matches private enterprise slice DNN (Data Network Name)')\""
        },
        {
          "symptom": "eSIM fails to switch carrier profile over-the-air",
          "cause": "Target cellular carrier lacks active roaming agreement on current base station, or invalid SM-DP+ matching ID.",
          "diagnosis": "Check AT+CCHO command response in cellular modem debug log.",
          "quickFixCmd": "python3 -c \"print('Verify SM-DP+ server address and activation code in eSIM profile metadata')\""
        }
      ]
    },
    "exam": [
      {
        "q": "In an industrial IoT deployment spanning multiple competing factories, what is the primary technical and legal advantage of deploying Federated Learning (FedAvg) over traditional centralized cloud machine learning?",
        "options": [
          "Federated Learning eliminates the need for mathematical calculations.",
          "Federated Learning trains models locally on-device and transmits only abstract mathematical weight parameters to the central server, preserving data privacy, complying with strict industrial secrets/regulations, and eliminating multi-terabyte raw video bandwidth costs.",
          "Federated Learning requires no internet connection.",
          "Federated Learning guarantees 100% accuracy on all datasets."
        ],
        "correctIndex": 1,
        "explanation": "By keeping raw data on-premise and sharing only model weights, Federated Learning protects proprietary industrial intellectual property and customer privacy while eliminating the massive bandwidth required to upload raw data."
      },
      {
        "q": "Under the Digital Twins Definition Language (DTDL v2) standard, how does a Digital Twin differentiate between 'Reported State' and 'Desired State' during bi-directional synchronization?",
        "options": [
          "Reported State is stored on paper; Desired State is stored in the cloud.",
          "Reported State represents the physical condition confirmed and transmitted by the hardware asset, whereas Desired State represents the target configuration set by cloud business logic; the twin reconciles their difference asynchronously.",
          "Reported State applies only to batteries; Desired State applies only to motors.",
          "DTDL does not support bi-directional synchronization."
        ],
        "correctIndex": 1,
        "explanation": "A Digital Twin separates the current physical reality (Reported State) from the enterprise target (Desired State). When an operator changes a setting, the cloud updates Desired State; once the physical asset executes the command, it reports back, bringing the twin into alignment."
      },
      {
        "q": "What is the primary role of an on-premise 5G User Plane Function (Edge UPF) with local breakout in an automated manufacturing plant?",
        "options": [
          "To recharge wireless headsets.",
          "To route user plane machine telemetry and control packets directly into the local factory LAN, eliminating the round-trip latency to the public carrier core and achieving sub-5ms deterministic response times.",
          "To convert 5G radio signals into analog television broadcasts.",
          "To assign telephone numbers to smart meters."
        ],
        "correctIndex": 1,
        "explanation": "A local Edge UPF breaks out user plane data directly inside the enterprise facility. Traffic never travels over the public internet, delivering microsecond latency and ensuring that confidential factory data never leaves the premises."
      },
      {
        "q": "Why is eUICC (Remote SIM Provisioning via GSMA SGP.32) considered a transformative operational capability for enterprises deploying 100,000 cellular IoT assets globally?",
        "options": [
          "It makes cellular subscriptions completely free.",
          "It enables the enterprise to remotely download, activate, and switch mobile network operator (MNO) profiles over-the-air, eliminating vendor lock-in and avoiding multi-million-dollar physical SIM replacement truck rolls.",
          "It allows devices to communicate without antennas.",
          "It increases the battery capacity of the sensor."
        ],
        "correctIndex": 1,
        "explanation": "eUICC allows remote over-the-air switching between cellular network operators. If a carrier raises prices or has poor coverage in a region, the enterprise switches profiles via software, avoiding the enormous cost of physically replacing SIM cards."
      }
    ]
  },
  {
    "id": 9,
    "title": "Governance, Strategy, and Capstone Project",
    "duration": "5 Hours (Strategy, Post-Quantum, Green IoT & Capstone)",
    "badge": "Governance & Capstone",
    "objective": "Formulate global spectrum compliance strategies (ETSI 1% duty cycles & FCC Part 15), evaluate Post-Quantum Cryptography (ML-KEM/ML-DSA) memory constraints on constrained silicon, model Green IoT energy harvesting, and orchestrate the full multi-tier production Capstone pipeline.",
    "lecture": {
      "title": "Sustainable Governance, Post-Quantum Horizons, and Capstone Integration",
      "subtitle": "Energy Harvesting Physics, Peukert's Battery Law, NIST Post-Quantum Cryptography, and Multi-Tier Capstone Orchestration",
      "sections": [
        {
          "heading": "1. Green IoT: The Physics of Ultra-Low Power Duty-Cycling & Peukert's Law",
          "content": "The global deployment of billions of battery-powered IoT devices presents a catastrophic environmental hazard if millions of toxic batteries must be replaced and landfilled every year. Green IoT engineering optimizes physical power consumption to achieve decade-long lifespans or battery-free perpetual operation.\n\nThe Power Duty-Cycle Principle:\nSensors do not need to be awake continuously. An environmental sensor waking up for 50 milliseconds once every 10 minutes operates at a Duty Cycle (D) of only 0.0083%:\nD = T_active / (T_active + T_sleep)\n\nAverage Current Consumption:\nI_avg = (I_active \u00d7 D) + (I_sleep \u00d7 (1 - D))\n\nPeukert's Law and Battery Chemistry:\nA common rookie mistake is assuming that a 3,000 mAh battery will deliver 300 mA for 10 hours. \nPeukert's Law dictates that the actual usable capacity of a battery decreases non-linearly as discharge current increases:\nC_p = I^k \u00d7 t   (where k is the Peukert constant, typically 1.1 to 1.3 for lithium chemistries).\nHigh current pulses (e.g., a 250 mA cellular transmission spike) cause severe internal battery resistance voltage drops, triggering the microcontroller's brownout reset circuit even when significant chemical capacity remains! Solutions: Placing large low-ESR Supercapacitors in parallel with the battery to buffer high-current radio pulses.",
          "formula": "Battery Life (Years) = Capacity (mAh) / [ I_{avg} (mA) \u00d7 8,760 hours/year ]   |   Peukert's Law: C_p = I^k \u00b7 t"
        },
        {
          "heading": "2. Energy Harvesting: Perpetual Battery-Free IoT Nodes",
          "content": "Energy harvesting captures ambient energy from the physical environment to power microcontrollers and radios indefinitely:\n\n1. Photovoltaic (Indoor & Outdoor Solar):\n\u2022 Outdoor Sunlight: Produces 10 to 100 milliwatts per cm\u00b2 (mW/cm\u00b2).\n\u2022 Indoor Office Light (200 lux): Produces only 10 to 50 microwatts per cm\u00b2 (\u00b5W/cm\u00b2). Requires specialized amorphous silicon solar cells optimized for fluorescent and LED spectrums.\n\n2. Thermoelectric Generators (TEG / Seebeck Effect):\n\u2022 Converts temperature differences (\u0394T) between an industrial heat source (e.g., a 90\u00b0C steam pipe) and ambient air (25\u00b0C) into electrical voltage using thermocouple arrays. A \u0394T of 30\u00b0C can generate 1 to 5 mW of continuous electrical power.\n\n3. Piezoelectric Vibration Harvesting:\n\u2022 Converts mechanical vibration from rotating motors or railway bridges into electrical charge using piezoelectric crystals (PZT). Optimized at the resonant mechanical frequency of the machine.\n\nPower Management ICs (PMICs):\nAmbient energy trickles in intermittently. Ultra-low power PMICs (e.g., Texas Instruments BQ25570) feature Maximum Power Point Tracking (MPPT) and cold-start circuitry that harvests energy down to 100 millivolts, storing energy in solid-state thin-film capacitors to power intermittent transmission bursts.",
          "code": "// Embedded C: Ultra-Low Power Deep Sleep with External Interrupt Wake\n#include \"esp_sleep.h\"\n\nvoid enter_deep_sleep_until_event(uint64_t sleep_duration_us) {\n    // 1. Isolate all GPIO pins to prevent current leakage\n    esp_sleep_isolate_gpio_pins();\n    \n    // 2. Configure timer wake-up source\n    esp_sleep_enable_timer_wakeup(sleep_duration_us);\n    \n    // 3. Configure external pulse wake-up (e.g. rain gauge reed switch)\n    esp_sleep_enable_ext0_wakeup(GPIO_NUM_33, 1 /* High level */);\n    \n    // 4. Enter Deep Sleep (Current drops to 10 microamperes!)\n    esp_deep_sleep_start();\n}"
        },
        {
          "heading": "3. Post-Quantum Cryptography (PQC): The Horizon of Quantum Threats",
          "content": "All modern IoT security (mTLS, RSA, and ECDSA) rests on the mathematical difficulty of factoring large prime numbers (RSA) or computing discrete logarithms on elliptic curves (ECDSA). \n\nShor's Algorithm and the 'Harvest Now, Decrypt Later' Threat:\nWhen a sufficiently large Cryptographically Relevant Quantum Computer (CRQC) is built, Peter Shor's quantum algorithm will solve discrete logarithms in polynomial time, instantly shattering RSA and ECC! State-sponsored adversaries are actively intercepting and storing encrypted IoT traffic today, planning to decrypt it a decade from now.\n\nNIST Post-Quantum Cryptography (PQC) Standards (August 2024):\nNIST finalized standardized quantum-resistant algorithms based on structured lattice mathematics:\n\u2022 FIPS 203: ML-KEM (Module-Lattice Key Encapsulation Mechanism, based on Kyber) for public-key encryption and key exchange.\n\u2022 FIPS 204: ML-DSA (Module-Lattice Digital Signature Algorithm, based on Dilithium) for cryptographic digital signatures.\n\nThe Constrained Silicon Impact:\nPQC introduces massive memory challenges on 32-bit microcontrollers:\n\u2022 ECDSA (Classical): Public Key = 64 bytes | Signature = 64 bytes.\n\u2022 ML-DSA-44 (Post-Quantum): Public Key = 1,312 bytes | Signature = 2,420 bytes!\nTransmitting a 2.4 KB signature over a low-bandwidth LoRaWAN radio requires dozens of fragmented packets, dramatically draining battery life. IoT architects must implement Hybrid Schemes: using classical ECDSA for day-to-day operations while planning silicon upgrades for lattice-accelerated hardware.",
          "formula": "Signature Size Ratio: Size_{ML-DSA} (2420 Bytes) / Size_{ECDSA} (64 Bytes) \u2248 37.8x Bandwidth Increase!"
        },
        {
          "heading": "4. Spectrum Regulations and Radio Governance: ISM Bands, FCC, and ETSI",
          "content": "Wireless radio spectrum is a finite sovereign resource strictly regulated by international treaty and national governmental bodies:\n\n1. Industrial, Scientific, and Medical (ISM) Unlicensed Bands:\n\u2022 868 MHz (Europe / ETSI): Sub-GHz propagation.\n\u2022 915 MHz (Americas / FCC): Sub-GHz propagation.\n\u2022 2.4 GHz (Global): Worldwide unlicensed band (Wi-Fi, Bluetooth, Zigbee). Suffers from extreme crowded interference and high water absorption.\n\n2. European ETSI Duty Cycle Limits (EN 300 220):\nIn the European 868 MHz ISM band, transmission time is legally restricted to prevent spectrum congestion:\n\u2022 Sub-band g1 (868.0 to 868.6 MHz): Maximum 1.0% Duty Cycle.\n\u2022 That allows a maximum of 36 seconds of radio transmission per hour!\nA device that transmits an overly long packet using Spreading Factor 12 (Time-on-Air: 1.5 seconds) can legally transmit only 24 times per hour. Violating ETSI duty cycle limits is a criminal regulatory violation resulting in product bans and heavy corporate fines.\n\n3. US FCC Part 15 Regulations:\nThe US FCC does not mandate a 1% duty cycle. Instead, it mandates Frequency Hopping Spread Spectrum (FHSS): devices must hop pseudorandomly across at least 50 distinct radio channels (in the 902-928 MHz band) with a maximum dwell time of 400 milliseconds per channel.",
          "formula": "ETSI Duty Cycle Limit: DutyCycle = \\sum ToA_{transmissions} / 3600 \\le 0.010 (1.0\\% = 36 seconds/hour)"
        },
        {
          "heading": "5. Capstone Architecture Orchestration: The Full Production Stack",
          "content": "The Capstone Project synthesizes all nine modules into a unified, enterprise-grade multi-tier IoT deployment:\n\nTier 1: Physical Perception & Edge Gateway:\n\u2022 Industrial vibration and temperature sensors polled over RS-485 Modbus RTU at 10 Hz.\n\u2022 Edge gateway running deadband compression (88% reduction) and SQLite WAL store-and-forward spooling.\n\nTier 2: Ingestion & Messaging Backbone:\n\u2022 Clustered EMQX MQTT broker (port 1883) terminating TLS encrypted telemetry streams.\n\u2022 EMQX Rule Engine filtering anomalous readings (>80\u00b0C or >0.8 G) and bridging into Apache Kafka topics.\n\nTier 3: Time-Series Storage & Analytics:\n\u2022 InfluxDB v2 (port 8086) storing telemetry using high-performance Line Protocol with 30-day retention policies.\n\u2022 Real-time Stream Analytics executing sliding-window averages and Remaining Useful Life (RUL) projections.\n\nTier 4: Enterprise Observability & Alerts:\n\u2022 Grafana 10 (port 3000) rendering multi-panel operational SCADA dashboards with threshold alerting.\n\u2022 Automated Webhook triggers routing critical alerts to maintenance engineer mobile devices.",
          "code": "# Full Multi-Tier Capstone Integration Verification Script\n# Validates Sockets, MQTT Pub/Sub, InfluxDB Line Protocol, and Grafana API\n# Run: python3 labs/verify_capstone_pipeline.py\n# Expected: 100% PASS across all 4 operational tiers!"
        }
      ],
      "caseStudy": {
        "title": "Smart Agricultural Autonomous Vineyard with Energy Harvesting",
        "scenario": "A 500-hectare premier vineyard in Bordeaux, France deployed 400 soil moisture and micro-climate sensor nodes across terraced hillsides. The objective: optimize drip irrigation to maximize grape sugar content while operating for 10+ years without replacing batteries.",
        "problem": "Early sensor nodes used consumer lithium-ion batteries that died during the cold French winter (-8\u00b0C). Battery replacement labor across 500 hectares of muddy, steep terrain cost $45,000 annually. Furthermore, early firmware violated the European ETSI 1% radio duty cycle limit on 868 MHz, receiving an official cease-and-desist warning from the French telecommunications regulator (ARCEP).",
        "architecture": "1. Energy Harvesting: Replaced chemical batteries with an ultra-efficient 50 cm\u00b2 monocrystalline solar panel paired with a 50 Farad Lithium-Ion Hybrid Supercapacitor (rated for -40\u00b0C to +85\u00b0C and 500,000 charge cycles).\n2. Duty-Cycling: Sensor sleeps in 2.2 \u00b5A state for 29 minutes and 55 seconds; wakes up for 5 seconds to sample FDR soil moisture probes.\n3. Spectrum Compliance: Switched to LoRaWAN Class A on SF7 (Time-on-Air = 46 milliseconds). Total hourly transmission airtime = 2 \u00d7 0.046s = 0.092 seconds/hour (Duty cycle = 0.0025%, well below the legal 1.0% ETSI limit).\n4. Capstone Cloud Backend: Multi-tier EMQX + InfluxDB + Grafana pipeline driving automated drip-irrigation solenoid valves.",
        "outcome": "Water consumption fell by 34% while grape sugar brix levels improved by 12%. The sensor nodes operate perpetually on solar harvesting with zero battery replacements required over a projected 15-year lifespan."
      },
      "workedExample": {
        "title": "Battery Lifespan and Energy Harvesting Autonomy Calculation",
        "problem": "An autonomous sensor node is powered by a 3.6V 2,400 mAh Lithium-Thionyl Chloride (Li-SOCl2) battery. The operational profile is: (1) Deep Sleep Mode: draws 5 microamperes (0.005 mA) for 590 seconds. (2) Active Transmission Mode: draws 80 milliamperes (80.0 mA) for 10 seconds. (a) Calculate the Duty Cycle (D). (b) Calculate the Average Current Consumption (I_avg). (c) Calculate the theoretical operational lifespan of the battery in years, assuming a 15% chemical self-discharge derating factor.",
        "stepByStepSolution": "Step 1: Calculate Duty Cycle (D)\n\u2022 Active Time (T_active) = 10 seconds.\n\u2022 Sleep Time (T_sleep) = 590 seconds.\n\u2022 Total Cycle Period (T_total) = 10 + 590 = 600 seconds (10 minutes).\n\u2022 Duty Cycle D = T_active / T_total = 10 / 600 = 0.016667 (1.67%).\n\nStep 2: Calculate Average Current Consumption (I_avg)\nFormula: I_avg = (I_active \u00d7 D) + (I_sleep \u00d7 (1 - D))\n\u2022 Active Contribution = 80.0 mA \u00d7 0.016667 = 1.3333 mA.\n\u2022 Sleep Contribution = 0.005 mA \u00d7 (1.0 - 0.016667) = 0.005 \u00d7 0.98333 = 0.0049 mA.\n\u2022 Total Average Current I_avg = 1.3333 mA + 0.0049 mA = 1.3382 mA.\n\nStep 3: Calculate Battery Lifespan with Derating Factor\n\u2022 Nominal Battery Capacity = 2,400 mAh.\n\u2022 Derating Factor (Self-discharge + temperature degradation) = 15% (0.85 usable capacity).\n\u2022 Usable Battery Capacity = 2,400 mAh \u00d7 0.85 = 2,040 mAh.\n\u2022 Total Operating Hours = Usable Capacity / I_avg = 2,040 mAh / 1.3382 mA \u2248 1,524.4 hours.\n\u2022 Lifespan in Days = 1,524.4 hours / 24 hours/day \u2248 63.5 days.\n\u2022 Lifespan in Years = 63.5 / 365 = 0.174 years (~2 months!).\n\nStep 4: Pedagogical Optimization Insight\nNotice that the 10-second active duration is disastrous for battery life (consuming 99.6% of the energy)!\nIf we optimize firmware to transmit in 100 milliseconds (0.1 seconds) instead of 10 seconds:\n\u2022 New D = 0.1 / 600 = 0.0001667.\n\u2022 New Active Contribution = 80.0 mA \u00d7 0.0001667 = 0.0133 mA.\n\u2022 New I_avg = 0.0133 mA + 0.0049 mA = 0.0182 mA.\n\u2022 New Operating Hours = 2,040 mAh / 0.0182 mA \u2248 112,087 hours.\n\u2022 New Lifespan in Years = 112,087 / 8,760 hours/year = 12.8 Years!",
        "conclusion": "Optimizing active transmission airtime from 10 seconds to 100 milliseconds increases field battery life from 2 months to over 12 years!"
      }
    },
    "teacherNotes": {
      "eli5": "Energy harvesting is like putting a small water wheel in a garden stream: the stream flows day and night, turning the wheel to pump water into a storage tank. Even if the stream is tiny, the tank fills up slowly, giving you enough water pressure to water your plants once every hour without needing an electric pump. ETSI duty cycle rules are like having a rule at a busy dinner table: nobody is allowed to speak for more than 36 seconds per hour, so everyone gets a chance to talk without shouting.",
      "icebreaker": "Hold up a standard AAA alkaline battery and ask: 'If I bury this battery in the dirt inside a sensor, how long before someone has to dig it up? What does it cost to dig up 50,000 batteries?' Guide them to explore Peukert's law, supercapacitors, and solar energy harvesting.",
      "liveDemo": "Execute the Capstone verification script live: python3 labs/verify_capstone_pipeline.py. Walk through all four verification steps in real time: Step 1 socket checks, Step 2 MQTT publish/subscribe loop, Step 3 InfluxDB Line Protocol HTTP 204 write, Step 4 Grafana API health check. Show the green PASS indicators on screen.",
      "whiteboard": "DRAW THE COMPLETE END-TO-END CAPSTONE TOPOLOGY:\n\n[ PHYSICAL SENSOR BENCH ]\nTransducer -> [ ADC ] -> [ FreeRTOS MCU ] -> [ RS-485 Modbus RTU ]\n                                                   |\n                                                   v\n+-------------------------------------------------------------------+\n| EDGE GATEWAY TIER (Industrial PC / K3s)                           |\n|  - Modbus Master Polling (10 Hz)                                  |\n|  - Deadband Filter (88% reduction)                                |\n|  - SQLite WAL Store-and-Forward Cache                             |\n|  - mTLS X.509 Client Publisher (Port 8883)                        |\n+-------------------------------------------------------------------+\n                               |\n                        (Public WAN / 5G)\n                               v\n+-------------------------------------------------------------------+\n| CLOUD PLATFORM TIER (Docker Multi-Tier Stack)                     |\n|  \u251c\u2500\u2500 EMQX MQTT Cluster (Port 1883 / Dashboard 18083)              |\n|  \u2502     \u2514\u2500\u2500 Rule Engine SQL -> Kafka Bridge Sink                   |\n|  \u251c\u2500\u2500 Apache Kafka (Topic: iot-telemetry, 32 Partitions)           |\n|  \u2502     \u2514\u2500\u2500 Consumer Group Workers                                 |\n|  \u251c\u2500\u2500 InfluxDB v2 (Port 8086) -> TSM Storage Engine                |\n|  \u2514\u2500\u2500 Grafana 10 (Port 3000)  -> Live Operational Dashboards       |\n+-------------------------------------------------------------------+",
      "traps": [
        "The ETSI Duty Cycle Violation Trap: Transmitting LoRaWAN packets every 10 seconds on SF12 in Europe. The device transmits 15 seconds of RF per minute (25% duty cycle), violating the 1% legal limit by 25x and risking regulatory confiscation.",
        "The Supercapacitor Leakage Trap: Selecting a cheap electrolytic supercapacitor with high internal equivalent series resistance (ESR) and high leakage current (>20 \u00b5A). The capacitor leaks energy faster than the solar harvester can collect it.",
        "The Quantum Complacency Trap: Assuming Post-Quantum Cryptography is a problem for the year 2040. Adversaries are actively capturing and archiving encrypted enterprise telemetry today; assets deployed with a 15-year lifespan must be architected for crypto-agility.",
        "The Missing Deadband on High-Speed Pumps: Connecting a 100 Hz vibration sensor directly to InfluxDB without edge deadband compression. InfluxDB disk usage balloons by 50 GB per day, causing database storage exhaustion."
      ],
      "faqs": [
        {
          "q": "What is Peukert's Law and why does it cause premature battery failure in IoT devices?",
          "a": "Peukert's Law expresses the non-linear relationship between battery discharge rate and usable capacity (Cp = I^k \u00d7 t). When a radio transmitter wakes up and draws a high current pulse (e.g. 200 mA), the effective battery capacity drops significantly due to internal chemical resistance. In cold weather, this internal voltage drop causes a brownout reset even if the battery has 50% chemical charge remaining."
        },
        {
          "q": "What is the European ETSI 1% Duty Cycle regulation?",
          "a": "In the European 868 MHz unlicensed ISM band, ETSI regulations limit any single device to transmitting for at most 1.0% of the time (36 seconds per hour) within a sub-band. This legally mandated rule prevents a single chatty device from monopolizing the radio spectrum and blocking other devices."
        },
        {
          "q": "Why does Post-Quantum Cryptography (PQC) pose a severe challenge for constrained microcontrollers?",
          "a": "Lattice-based PQC algorithms (like ML-DSA / Dilithium) require significantly larger keys and signatures than classical elliptic curves. While an ECDSA signature is only 64 bytes, an ML-DSA-44 signature is 2,420 bytes\u2014an increase of nearly 38x. Transmitting 2.4 KB signatures over low-bandwidth LPWAN radios drains battery life and exceeds packet payload limits."
        },
        {
          "q": "What is Maximum Power Point Tracking (MPPT) in IoT energy harvesting?",
          "a": "Solar cells and piezoelectric harvesters produce varying voltage and current depending on light intensity and load resistance. MPPT dynamically adjusts the electrical impedance of the harvesting circuit to operate at the exact point on the current-voltage (I-V) curve where maximum electrical power is extracted."
        },
        {
          "q": "How does the Capstone architecture guarantee zero data loss during a 24-hour cloud outage?",
          "a": "The edge gateway features an embedded SQLite database running in Write-Ahead Logging (WAL) mode. When internet connectivity drops, telemetry packets are spooled to non-volatile disk. When connectivity recovers, the gateway replays the queued records chronologically with rate limiting to prevent overwhelming the cloud broker."
        },
        {
          "q": "What is the difference between InfluxDB Line Protocol and JSON for time-series ingestion?",
          "a": "InfluxDB Line Protocol is a flat, whitespace-separated columnar text format that can be parsed in a single linear CPU pass with zero object allocation. JSON requires heavy string parsing, object nesting, and type conversions, consuming significantly more CPU and memory at scale."
        }
      ]
    },
    "slides": [
      {
        "title": "Module 9: Green IoT & Ultra-Low Power Physics",
        "bullets": [
          "The Sustainability Mandate: Eliminating toxic battery waste across billions of sensors.",
          "Duty-Cycling Formula: Squeezing average current consumption down to microamperes.",
          "Peukert's Law: High-current radio transmission spikes dramatically reduce effective battery capacity.",
          "Supercapacitor Buffering: Using low-ESR capacitors to absorb peak radio transmission pulses."
        ],
        "codeOrDiagram": "Power Budget Equations:\nDuty Cycle: D = T_active / (T_active + T_sleep)\nI_avg = (I_active * D) + (I_sleep * (1 - D))\n\nExample Optimization:\nActive 10s:  I_avg = 1.33 mA -> 2 Months Lifespan\nActive 0.1s: I_avg = 0.018 mA -> 12.8 YEARS LIFESPAN!",
        "speakerNotes": "Show trainees the power calculation. Emphasize that in low-power engineering, shaving 50 milliseconds off your radio transmission time can add 5 years to your battery life."
      },
      {
        "title": "Energy Harvesting: Battery-Free Operation",
        "bullets": [
          "Photovoltaic: Capturing outdoor solar (10-100 mW/cm\u00b2) and indoor LED light (20-50 \u00b5W/cm\u00b2).",
          "Thermoelectric (Seebeck Effect): Generating continuous power from hot industrial pipes (\u0394T > 20\u00b0C).",
          "Piezoelectric: Converting machine mechanical vibration into electrical charge.",
          "Power Management ICs (PMICs): Cold-starting from 100 mV with Maximum Power Point Tracking (MPPT)."
        ],
        "codeOrDiagram": "Energy Harvesting Architecture:\n[ Ambient Energy ] (Light / Heat / Vibration)\n         |\n         v\n[ Harvester Transducer ] (Solar / TEG / Piezo)\n         |\n         v\n[ MPPT Energy PMIC ] ---> [ Solid-State Supercapacitor ]\n                                    |\n                                    v\n                         [ Intermittent MCU Burst ]",
        "speakerNotes": "Inspire the trainees with battery-free devices. A vibration sensor mounted on a hot industrial pump can run for 20 years using TEG heat harvesting without ever needing a battery replacement."
      },
      {
        "title": "Post-Quantum Cryptography (PQC) Horizons",
        "bullets": [
          "The Quantum Threat: Shor's algorithm will completely break RSA and ECDSA cryptography.",
          "'Harvest Now, Decrypt Later': State actors are archiving encrypted IoT traffic today.",
          "NIST Standards (August 2024): ML-KEM (Kyber) and ML-DSA (Dilithium) based on structured lattices.",
          "Silicon Impact: ML-DSA signatures (2,420 bytes) are 38x larger than classical ECDSA (64 bytes)."
        ],
        "codeOrDiagram": "Cryptographic Signature Size Shootout:\nClassical ECDSA P-256:     64 Bytes  (Fits in 1 LoRa/BLE frame)\nPost-Quantum ML-DSA-44:  2,420 Bytes (Requires 38 fragmented packets!)\n\nArchitectural Strategy: Hybrid crypto-agility for 15-year deployed assets.",
        "speakerNotes": "Discuss post-quantum realism. While quantum computers aren't here yet, industrial equipment installed today will still be operating in 2040. Systems must be designed with crypto-agility."
      },
      {
        "title": "Radio Regulations: ETSI & FCC Compliance",
        "bullets": [
          "Unlicensed ISM Bands: 868 MHz (Europe), 915 MHz (Americas), 2.4 GHz (Global).",
          "European ETSI Duty Cycle: Mandatory 1.0% limit = 36 seconds of transmission per hour.",
          "US FCC Part 15: Mandatory Frequency Hopping (FHSS) across 50 channels with 400ms max dwell.",
          "Regulatory Penalties: Violating duty cycles results in product recalls and severe telecom fines."
        ],
        "codeOrDiagram": "ETSI 1.0% Duty Cycle Budget:\nTotal Seconds in 1 Hour = 3,600s\nMax Allowed Airtime (1%) = 36.0 seconds / hour\n\nSF7 Frame (50 ms):  Can transmit 720 times / hour\nSF12 Frame (1.5 s): Can transmit only 24 times / hour!",
        "speakerNotes": "Make sure trainees understand the legal ramifications. You cannot simply transmit as much as you want in unlicensed spectrum; ETSI duty cycle enforcement is strictly monitored by telecommunication regulators."
      },
      {
        "title": "The Production Capstone Multi-Tier Architecture",
        "bullets": [
          "Tier 1: Perception & Edge Gateway (Modbus polling, deadband filtering, SQLite spooling).",
          "Tier 2: Ingestion & Messaging Backbone (Clustered EMQX MQTT broker & Kafka streaming).",
          "Tier 3: Time-Series Storage & Analytics (InfluxDB v2 TSM engine & Gorilla compression).",
          "Tier 4: Enterprise Observability (Grafana 10 SCADA dashboards & automated alert webhooks)."
        ],
        "codeOrDiagram": "Capstone Verification Blueprint:\n[ Python Edge Nodes ] -> (MQTT 1883) -> [ EMQX Broker ]\n                                             |\n                                  (Rule Engine Bridge)\n                                             v\n[ Grafana 10 (3000) ] <--- (Query) <--- [ InfluxDB 2.7 (8086) ]\nAll Tiers Live & Verified: 100% PASS on Docker Host!",
        "speakerNotes": "Conclude the entire academy. Congratulate the trainees on mastering the complete journey from physical atoms, transducers, and microcontrollers to cloud event streaming and enterprise digital twins."
      }
    ],
    "lab": {
      "title": "Full Multi-Tier Capstone Pipeline Verification & Stress Test",
      "overview": "Trainees execute and validate the complete end-to-end multi-tier Capstone environment: verifying socket connections, testing an MQTT pub/sub loop with simulated motor vibration telemetry, committing Line Protocol to InfluxDB, and auditing Grafana dashboard health.",
      "topology": "[ Python Capstone Harness ]\n       \u251c\u2500\u2500 Step 1: Network Socket Audits (Ports 1883, 18083, 8086, 3000)\n       \u251c\u2500\u2500 Step 2: EMQX End-to-End MQTT Pub/Sub Verification\n       \u251c\u2500\u2500 Step 3: InfluxDB v2 Time-Series Line Protocol Ingestion (HTTP 204)\n       \u2514\u2500\u2500 Step 4: Grafana 10 Operational API Health Audit",
      "virtualSteps": [
        "Open your terminal and navigate to the project directory: cd iot-teacher-companion",
        "Execute the master Capstone pipeline verification test: python3 labs/verify_capstone_pipeline.py",
        "Confirm that Step 1 socket checks pass for all four active service ports.",
        "Confirm that Step 2 publishes and verifies receipt of 3 QoS 1 motor telemetry frames.",
        "Confirm that Step 3 successfully commits Line Protocol to InfluxDB with HTTP status 204.",
        "Confirm that Step 4 receives a healthy response from the Grafana 10 API."
      ],
      "physicalSteps": [
        "Connect an ESP32 or physical edge gateway to the local network.",
        "Configure the gateway to publish real sensor telemetry to EMQX on port 1883.",
        "Open the InfluxDB web UI at http://localhost:8086 and navigate to Data Explorer.",
        "Verify that physical telemetry points are appearing in the 'iot_telemetry' bucket.",
        "Open Grafana at http://localhost:3000 and view the live operational dashboard."
      ],
      "verifyCommand": "python3 labs/verify_capstone_pipeline.py",
      "emergencyTable": [
        {
          "symptom": "EMQX broker socket check fails on 127.0.0.1:1883",
          "cause": "Docker container iot_emqx is stopped or crashed.",
          "diagnosis": "Run 'docker ps -a | grep iot_emqx' to check container status.",
          "quickFixCmd": "python3 -c \"import subprocess; subprocess.run(['docker', 'start', 'iot_emqx']); print('Restarted EMQX container')\""
        },
        {
          "symptom": "InfluxDB Line Protocol write fails with HTTP 401 Unauthorized",
          "cause": "Invalid authentication token in authorization header.",
          "diagnosis": "Verify INFLUXDB_ADMIN_TOKEN in docker-compose.yml matches the script header.",
          "quickFixCmd": "python3 -c \"print('Use token: supersecret_token_123456789')\""
        },
        {
          "symptom": "Grafana API returns HTTP 502 Bad Gateway",
          "cause": "Grafana container is still initializing its SQLite database on startup.",
          "diagnosis": "Wait 10 seconds and check container logs with 'docker logs iot_grafana'.",
          "quickFixCmd": "python3 -c \"import time; time.sleep(5); print('Waited 5s for Grafana initialization')\""
        },
        {
          "symptom": "LoRaWAN device transmission blocked by regional stack",
          "cause": "Device firmware exceeded the ETSI 1% hourly duty cycle limit, triggering stack transmit lock.",
          "diagnosis": "Check LoRaWAN stack debug log for 'DUTY_CYCLE_RESTRICTED' error.",
          "quickFixCmd": "python3 -c \"print('Increase reporting interval to at least 120 seconds and switch to SF7')\""
        }
      ]
    },
    "exam": [
      {
        "q": "Why does Peukert's Law cause lithium coin-cell batteries in IoT devices to experience unexpected brownout resets during cellular or radio transmissions, even when the battery has significant chemical capacity remaining?",
        "options": [
          "Peukert's Law causes the battery to freeze.",
          "High-current pulse draws (e.g. 250 mA radio bursts) cause a sharp voltage drop across the battery's internal equivalent series resistance (ESR); if voltage dips below the microcontroller's minimum operating threshold, a brownout reset occurs.",
          "Peukert's Law applies only to lead-acid car batteries.",
          "Radio waves discharge batteries through wireless induction."
        ],
        "correctIndex": 1,
        "explanation": "Batteries have internal resistance. When an IoT device suddenly draws a heavy current pulse to transmit over cellular or radio, V_terminal = V_open - (I \u00d7 R_internal). The resulting voltage dip triggers the MCU's brownout detector, crashing the chip unless buffered by a supercapacitor."
      },
      {
        "q": "In the European 868 MHz ISM unlicensed radio band, what does the mandatory ETSI 1.0% Duty Cycle regulation restrict?",
        "options": [
          "It restricts devices to a maximum transmission speed of 1 kilobit per second.",
          "It restricts the total cumulative radio transmission time of any single device to a maximum of 36 seconds per hour within that sub-band, preventing spectrum saturation.",
          "It requires devices to donate 1% of their battery power to the power grid.",
          "It limits the device to 1 transmission per day."
        ],
        "correctIndex": 1,
        "explanation": "ETSI EN 300 220 enforces that in the 868.0-868.6 MHz band, a device may not transmit for more than 1% of the time. 1% of 1 hour (3,600 seconds) is exactly 36 seconds of allowed transmission time per hour."
      },
      {
        "q": "What is the primary technical obstacle preventing the immediate adoption of NIST Post-Quantum Cryptography digital signature algorithms (such as ML-DSA / Dilithium) on constrained 32-bit IoT microcontrollers?",
        "options": [
          "Quantum computers do not support microcontrollers.",
          "Lattice-based ML-DSA digital signatures are massive (2,420 bytes compared to 64 bytes for classical ECDSA P-256), requiring excessive RAM and fragmenting across dozens of low-bandwidth LPWAN radio packets, which severely depletes battery life.",
          "Post-quantum algorithms can only be written in Python.",
          "NIST banned the use of post-quantum cryptography in commercial products."
        ],
        "correctIndex": 1,
        "explanation": "ML-DSA-44 signatures are 2,420 bytes\u2014almost 38 times larger than ECDSA (64 bytes). Transmitting 2.4 KB over LoRaWAN or NB-IoT drains significant battery and exceeds maximum single-packet payload constraints."
      },
      {
        "q": "In the Capstone multi-tier architecture, what is the role of an automated Deadband Filter running on the edge gateway before publishing to the EMQX broker?",
        "options": [
          "To encrypt the data using SHA-256.",
          "To discard redundant steady-state telemetry readings where values change by less than a specified threshold (saving 80% to 95% of network bandwidth and cloud storage costs) while enforcing a periodic heartbeat.",
          "To convert AC electricity into DC electricity.",
          "To increase the temperature of the industrial motor."
        ],
        "correctIndex": 1,
        "explanation": "Deadband filtering prevents steady-state noise from saturating the network and cloud databases, cutting transmission and storage costs by up to 95% while preserving all meaningful operational changes."
      }
    ]
  }
];

// IoT Solutions Teacher Qualification & Mastery Academy Engine
// Full Zero-to-Expert Curriculum with Projector Mode, Slides, Exams & Labs

let currentModuleId = 0;
let currentTab = 'lecture';
let currentLabMode = 'virtual';
let currentSlideIdx = 0;
let passedExams = new Set();
let completedModules = new Set([0]);

// Initialize Application
function initApp() {
  renderSidebar();
  renderCohortHeader();
  setModule(0);

  // Keyboard navigation for presentation slides
  document.addEventListener('keydown', (e) => {
    const modal = document.getElementById('projector-modal');
    const isProjectorOpen = modal && !modal.classList.contains('hidden');

    if (e.key === 'ArrowRight' || e.key === ' ') {
      if (isProjectorOpen || currentTab === 'slides') {
        e.preventDefault();
        nextSlide();
      }
    } else if (e.key === 'ArrowLeft') {
      if (isProjectorOpen || currentTab === 'slides') {
        e.preventDefault();
        prevSlide();
      }
    } else if (e.key === 'Escape') {
      closeProjectorMode();
    } else if (e.key === 's' || e.key === 'S') {
      if (isProjectorOpen) {
        toggleProjectorNotes();
      }
    }
  });
}

// Render Top Header
function renderCohortHeader() {
  const container = document.getElementById('cohort-header');
  if (!container) return;
  container.innerHTML = `
    <div class="flex items-center justify-between px-6 py-3 bg-zinc-950/80 border-b border-zinc-800 backdrop-blur-md">
      <div class="flex items-center space-x-3">
        <div class="h-2.5 w-2.5 rounded-full bg-emerald-400 animate-pulse"></div>
        <span class="text-xs font-semibold uppercase tracking-wider text-zinc-400">Master Instructor Training Portal</span>
        <span class="text-xs text-zinc-600">|</span>
        <span class="text-xs text-zinc-300">Cohort: Advanced Solutions (25 Trainees, 2 Rounds)</span>
      </div>
      <div class="flex items-center space-x-4">
        <div class="flex items-center space-x-2">
          <span class="text-xs text-zinc-400">Certification Progress:</span>
          <div class="w-32 bg-zinc-800 rounded-full h-2 overflow-hidden">
            <div id="cohort-progress-bar" class="bg-gradient-to-r from-cyan-500 to-emerald-400 h-2 rounded-full transition-all duration-500" style="width: 0%"></div>
          </div>
          <span id="cohort-progress-text" class="text-xs font-mono text-cyan-300">0/10 Certified</span>
        </div>
        <span id="badge-cert-status" class="px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-zinc-800 text-zinc-300 border border-zinc-700">
          Level: Candidate
        </span>
      </div>
    </div>
  `;
}

// Render Sidebar Navigation
function renderSidebar() {
  const sidebar = document.getElementById('sidebar-nav');
  if (!sidebar) return;

  sidebar.innerHTML = MODULES_DATA.map(m => {
    const isPassed = passedExams.has(m.id);
    const isActive = m.id === currentModuleId;
    return `
      <button onclick="setModule(${m.id})" class="w-full text-left p-3 rounded-xl transition-all flex items-start space-x-3 ${isActive ? 'bg-cyan-950/40 border border-cyan-500/40 shadow-lg shadow-cyan-950/50' : 'hover:bg-zinc-900/60 border border-transparent'}">
        <div class="flex-shrink-0 mt-0.5">
          ${isPassed ? `
            <div class="h-5 w-5 rounded-full bg-emerald-500/20 border border-emerald-400 text-emerald-400 flex items-center justify-center text-[10px] font-bold">✓</div>
          ` : `
            <div class="h-5 w-5 rounded-full ${isActive ? 'bg-cyan-500/20 border border-cyan-400 text-cyan-300' : 'bg-zinc-800 border border-zinc-700 text-zinc-400'} flex items-center justify-center text-[10px] font-mono font-bold">${m.id}</div>
          `}
        </div>
        <div class="flex-1 min-w-0">
          <div class="flex items-center justify-between">
            <span class="text-[10px] font-mono uppercase tracking-wider ${isActive ? 'text-cyan-400 font-bold' : 'text-zinc-500'}">Module 0${m.id}</span>
            <span class="text-[10px] text-zinc-500 font-mono">${m.duration.split(' ')[0]}h</span>
          </div>
          <p class="text-xs font-medium truncate ${isActive ? 'text-zinc-100 font-semibold' : 'text-zinc-400'}">${m.title}</p>
          <div class="flex items-center gap-1.5 mt-1">
            <span class="text-[9px] px-1.5 py-0.2 rounded bg-zinc-800/80 text-zinc-400 border border-zinc-700/50 truncate">${m.badge}</span>
            ${isPassed ? '<span class="text-[9px] text-emerald-400 font-mono">CERTIFIED</span>' : ''}
          </div>
        </div>
      </button>
    `;
  }).join('');
}

// Select Module
function setModule(id) {
  currentModuleId = id;
  currentSlideIdx = 0;
  renderSidebar();
  renderModuleHeader();
  setTab(currentTab);
}

// Render Active Module Header
function renderModuleHeader() {
  const m = MODULES_DATA.find(x => x.id === currentModuleId);
  const header = document.getElementById('active-module-header');
  if (!header) return;

  const isCertified = passedExams.has(m.id);

  header.innerHTML = `
    <div class="p-6 bg-gradient-to-r from-zinc-950 via-zinc-900 to-zinc-950 border-b border-zinc-800 flex flex-col md:flex-row md:items-center justify-between gap-4">
      <div class="space-y-1.5">
        <div class="flex items-center space-x-2.5">
          <span class="px-2 py-0.5 rounded text-[11px] font-mono font-bold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
            MODULE 0${m.id}
          </span>
          <span class="text-xs text-zinc-400 font-mono">⏱️ ${m.duration}</span>
          ${isCertified ? `
            <span class="px-2 py-0.5 rounded text-[11px] font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 flex items-center gap-1">
              <span>✓</span> Certified Master Instructor
            </span>
          ` : `
            <span class="px-2 py-0.5 rounded text-[11px] font-mono bg-amber-500/10 text-amber-300 border border-amber-500/20">
              Exam Pending
            </span>
          `}
        </div>
        <h1 class="text-xl md:text-2xl font-extrabold text-white tracking-tight">${m.title}</h1>
        <p class="text-xs text-zinc-300 max-w-3xl leading-relaxed">${m.objective}</p>
      </div>

      <div class="flex items-center gap-2 flex-shrink-0">
        <button onclick="launchProjectorMode()" class="px-3.5 py-2 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-xs font-semibold text-white flex items-center space-x-1.5 shadow-lg shadow-indigo-500/20 transition-all">
          <span>📽️</span>
          <span>Projector Mode</span>
        </button>
        <button onclick="setTab('exam')" class="px-3.5 py-2 rounded-lg bg-cyan-600 hover:bg-cyan-500 text-xs font-semibold text-white flex items-center space-x-1.5 shadow-lg shadow-cyan-500/20 transition-all">
          <span>🎓</span>
          <span>Take Exam</span>
        </button>
      </div>
    </div>
  `;
}

// Select Tab
function setTab(tab) {
  currentTab = tab;
  const tabs = ['lecture', 'notes', 'slides', 'sim', 'lab', 'exam'];
  tabs.forEach(t => {
    const btn = document.getElementById(`tab-btn-${t}`);
    if (btn) {
      if (t === tab) {
        btn.className = "px-4 py-2.5 text-xs font-semibold rounded-lg bg-zinc-800 text-white border border-zinc-700 shadow-sm flex items-center gap-2 transition-all";
      } else {
        btn.className = "px-4 py-2.5 text-xs font-medium rounded-lg text-zinc-400 hover:text-zinc-200 hover:bg-zinc-900/60 flex items-center gap-2 transition-all";
      }
    }
  });

  const m = MODULES_DATA.find(x => x.id === currentModuleId);
  const content = document.getElementById('tab-content');

  if (tab === 'lecture') {
    renderLectureTab(m, content);
  } else if (tab === 'notes') {
    renderNotesTab(m, content);
  } else if (tab === 'slides') {
    renderSlidesTab(m, content);
  } else if (tab === 'sim') {
    renderSimulationTab(m, content);
  } else if (tab === 'lab') {
    renderLabTab(m, content);
  } else if (tab === 'exam') {
    renderExamTab(m, content);
  }
}

// 1. MASTER LECTURE TAB (Comprehensive, rich textbook depth)
function renderLectureTab(m, content) {
  content.innerHTML = `
    <div class="space-y-6">
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6">
        <span class="text-xs uppercase font-bold text-cyan-400 block mb-1">Study Guide & Technical Grounding</span>
        <h3 class="text-xl font-bold text-white mb-1">${m.lecture.title}</h3>
        <p class="text-xs text-zinc-400 mb-6 italic">${m.lecture.subtitle || ''}</p>

        <div class="space-y-6">
          ${m.lecture.sections.map((sec, idx) => `
            <div class="border-t border-zinc-800/80 pt-5 space-y-3">
              <h4 class="text-sm font-bold text-zinc-100 flex items-center gap-2">
                <span class="text-cyan-400 font-mono text-xs">Section ${idx + 1}:</span>
                <span>${sec.heading}</span>
              </h4>
              <p class="text-xs text-zinc-300 leading-relaxed whitespace-pre-line">${sec.content}</p>
              
              ${sec.formula ? `
                <div class="p-3 bg-indigo-950/30 border border-indigo-500/30 rounded-lg text-xs font-mono text-indigo-300 flex items-center gap-2">
                  <span class="text-indigo-400 font-bold">📐 Formula:</span>
                  <span>${sec.formula}</span>
                </div>
              ` : ''}

              ${sec.code ? `
                <pre class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed">${sec.code}</pre>
              ` : ''}
            </div>
          `).join('')}
        </div>

        ${m.lecture.caseStudy ? `
          <div class="bg-gradient-to-br from-zinc-900 to-zinc-950 border border-cyan-500/30 rounded-xl p-5 space-y-3 mt-8">
            <span class="text-xs font-bold uppercase tracking-wider text-cyan-400 flex items-center gap-1.5">
              <span>🏭 Enterprise Case Study: ${m.lecture.caseStudy.title}</span>
            </span>
            <div class="space-y-2 text-xs">
              <p class="text-zinc-300"><strong class="text-white">Deployment Scenario:</strong> ${m.lecture.caseStudy.scenario}</p>
              <p class="text-rose-300"><strong class="text-rose-400">Engineering Problem:</strong> ${m.lecture.caseStudy.problem}</p>
              <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-zinc-300 font-mono whitespace-pre-line leading-relaxed">
                <strong class="text-cyan-300">Solution Architecture:</strong><br/>
${m.lecture.caseStudy.architecture}
              </div>
              <p class="text-emerald-300"><strong class="text-emerald-400">Business & Technical Outcome:</strong> ${m.lecture.caseStudy.outcome}</p>
            </div>
          </div>
        ` : ''}

        ${m.lecture.workedExample ? `
          <div class="bg-gradient-to-br from-zinc-900 to-zinc-950 border border-emerald-500/30 rounded-xl p-5 space-y-3 mt-6">
            <span class="text-xs font-bold uppercase tracking-wider text-emerald-400 flex items-center gap-1.5">
              <span>🧮 Worked Numerical Calculation: ${m.lecture.workedExample.title}</span>
            </span>
            <div class="space-y-2 text-xs">
              <p class="text-zinc-300"><strong class="text-white">Problem Statement:</strong> ${m.lecture.workedExample.problem}</p>
              <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-emerald-300 font-mono whitespace-pre-line leading-relaxed">
${m.lecture.workedExample.stepByStepSolution}
              </div>
              <p class="text-zinc-300"><strong class="text-cyan-400">Pedagogical Conclusion:</strong> ${m.lecture.workedExample.conclusion}</p>
            </div>
          </div>
        ` : ''}
      </div>
    </div>
  `;
}

// 2. TEACHER NOTES & ELI5 TAB
function renderNotesTab(m, content) {
  content.innerHTML = `
    <div class="space-y-6">
      <!-- ELI5 Analogy Box -->
      <div class="bg-amber-950/20 border border-amber-500/40 rounded-xl p-5 space-y-2">
        <span class="text-xs font-bold uppercase tracking-wider text-amber-400 flex items-center gap-1.5">
          <span>👶 Explain Like I'm 5 (The Core Mental Model)</span>
        </span>
        <p class="text-xs text-amber-200 leading-relaxed font-mono">${m.teacherNotes.eli5}</p>
      </div>

      <!-- Classroom Icebreaker -->
      ${m.teacherNotes.icebreaker ? `
        <div class="bg-indigo-950/20 border border-indigo-500/30 rounded-xl p-5 space-y-2">
          <span class="text-xs font-bold uppercase tracking-wider text-indigo-400 flex items-center gap-1.5">
            <span>🎯 Socratic Classroom Icebreaker (Minute 0 Challenge)</span>
          </span>
          <p class="text-xs text-indigo-200 leading-relaxed">${m.teacherNotes.icebreaker}</p>
        </div>
      ` : ''}

      <!-- 5-Minute Live Teacher Demo Script -->
      ${m.teacherNotes.liveDemo ? `
        <div class="bg-emerald-950/20 border border-emerald-500/30 rounded-xl p-5 space-y-2">
          <span class="text-xs font-bold uppercase tracking-wider text-emerald-400 flex items-center gap-1.5">
            <span>⚡ 5-Minute Live Teacher Demo Script</span>
          </span>
          <p class="text-xs text-emerald-200 leading-relaxed font-mono">${m.teacherNotes.liveDemo}</p>
        </div>
      ` : ''}

      <!-- Whiteboard Drawing Guide -->
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-5 space-y-3">
        <span class="text-xs font-bold uppercase tracking-wider text-cyan-400 block">
          ✏️ What to Draw on the Whiteboard in Class
        </span>
        <pre class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-emerald-400 overflow-x-auto leading-relaxed">${m.teacherNotes.whiteboard}</pre>
      </div>

      <!-- Top Student Traps -->
      <div class="bg-rose-950/20 border border-rose-500/30 rounded-xl p-5 space-y-3">
        <span class="text-xs font-bold uppercase tracking-wider text-rose-400 block">
          ⚠️ Top Student Pitfalls & Misconceptions to Preempt
        </span>
        <ul class="space-y-2 text-xs text-rose-200 leading-relaxed list-disc list-inside">
          ${m.teacherNotes.traps.map(t => `<li>${t}</li>`).join('')}
        </ul>
      </div>

      <!-- Top Trainee FAQs & Responses -->
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-5 space-y-4">
        <span class="text-xs font-bold uppercase tracking-wider text-indigo-400 block">
          ❓ Top Trainee Questions & Authoritative Teacher Responses
        </span>
        <div class="space-y-3">
          ${m.teacherNotes.faqs.map(faq => `
            <div class="p-3.5 bg-zinc-950 border border-zinc-800 rounded-lg space-y-1.5">
              <p class="text-xs font-bold text-zinc-200">Q: "${faq.q}"</p>
              <p class="text-xs text-emerald-300 leading-relaxed"><strong>Teacher Response:</strong> ${faq.a}</p>
            </div>
          `).join('')}
        </div>
      </div>
    </div>
  `;
}

// 3. SLIDES TAB
function renderSlidesTab(m, content) {
  const currentSlide = m.slides[currentSlideIdx] || m.slides[0];
  content.innerHTML = `
    <div class="space-y-6">
      <div class="flex items-center justify-between">
        <div>
          <h3 class="text-base font-bold text-white">Classroom Slide Deck</h3>
          <p class="text-xs text-zinc-400">Projectable slide mode for presenting to the 25 trainees</p>
        </div>
        <button onclick="launchProjectorMode()" class="px-3 py-1.5 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-xs font-semibold text-white flex items-center space-x-1.5 shadow-lg shadow-indigo-500/20">
          <span>📽️ Enter Full-Screen Projector</span>
        </button>
      </div>

      <!-- Interactive Slide Card -->
      <div class="bg-zinc-900 border border-zinc-700 rounded-2xl p-6 shadow-2xl space-y-5">
        <div class="flex justify-between items-center border-b border-zinc-800 pb-3">
          <span class="text-xs font-mono text-cyan-400 font-bold">SLIDE ${currentSlideIdx + 1} OF ${m.slides.length}</span>
          <span class="text-xs text-zinc-400">${m.title}</span>
        </div>

        <h2 class="text-xl font-bold text-white">${currentSlide.title}</h2>

        <ul class="space-y-2 text-sm text-zinc-300 list-disc list-inside leading-relaxed">
          ${currentSlide.bullets.map(b => `<li>${b}</li>`).join('')}
        </ul>

        ${currentSlide.codeOrDiagram ? `
          <pre class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed">${currentSlide.codeOrDiagram}</pre>
        ` : ''}

        <!-- Secret Speaker Notes for Teacher -->
        <div class="p-4 bg-amber-950/20 border border-amber-500/30 rounded-xl text-xs space-y-1">
          <span class="font-bold text-amber-400 block uppercase tracking-wider">Teacher's Private Speaker Notes:</span>
          <p class="text-amber-200 leading-relaxed font-mono">${currentSlide.speakerNotes}</p>
        </div>

        <!-- Navigation buttons -->
        <div class="flex items-center justify-between pt-2 border-t border-zinc-800">
          <button onclick="prevSlide()" class="px-3 py-1.5 rounded bg-zinc-800 hover:bg-zinc-700 text-xs font-medium text-zinc-200">
            ← Previous Slide
          </button>
          <span class="text-xs font-mono text-zinc-500">${currentSlideIdx + 1} / ${m.slides.length}</span>
          <button onclick="nextSlide()" class="px-3 py-1.5 rounded bg-cyan-600 hover:bg-cyan-500 text-xs font-medium text-white">
            Next Slide →
          </button>
        </div>
      </div>
    </div>
  `;
}

// 5. LAB & TROUBLESHOOTING TAB
function renderLabTab(m, content) {
  content.innerHTML = `
    <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
      <div class="flex items-center justify-between border-b border-zinc-800 pb-3">
        <div>
          <h3 class="text-base font-bold text-white">${m.lab.title}</h3>
          <p class="text-xs text-zinc-400 mt-1">${m.lab.overview}</p>
        </div>
        <div class="flex items-center gap-1.5 bg-zinc-950 p-1 rounded-lg border border-zinc-800 text-xs">
          <button id="mode-virtual" onclick="setLabMode('virtual')" class="px-2.5 py-1 rounded font-medium transition-all ${currentLabMode === 'virtual' ? 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/30' : 'text-zinc-400 hover:text-zinc-200'}">
            Option A: Docker
          </button>
          <button id="mode-physical" onclick="setLabMode('physical')" class="px-2.5 py-1 rounded font-medium transition-all ${currentLabMode === 'physical' ? 'bg-amber-500/20 text-amber-300 border border-amber-500/30' : 'text-zinc-400 hover:text-zinc-200'}">
            Option B: Physical Bench
          </button>
        </div>
      </div>

      <!-- Topology Diagram -->
      <div class="space-y-2">
        <span class="text-xs font-semibold uppercase text-zinc-400">Architectural Topology:</span>
        <pre class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed">${m.lab.topology}</pre>
      </div>

      <!-- Execution Steps -->
      <div class="space-y-3">
        <span class="text-xs font-semibold uppercase text-zinc-400">Step-by-Step Hands-on Instructions:</span>
        <ol class="space-y-2 text-xs text-zinc-300 list-decimal list-inside leading-relaxed bg-zinc-950/60 p-4 rounded-lg border border-zinc-800">
          ${(currentLabMode === 'virtual' ? m.lab.virtualSteps : m.lab.physicalSteps).map(step => `<li>${step}</li>`).join('')}
        </ol>
      </div>

      <!-- Quick Command Execution -->
      <div class="space-y-2">
        <div class="flex items-center justify-between">
          <span class="text-xs font-semibold uppercase text-zinc-400">Terminal Verification Command:</span>
          <button onclick="copyToClipboard('${m.lab.verifyCommand}')" class="text-xs text-cyan-400 hover:text-cyan-300 font-mono">
            Copy Command
          </button>
        </div>
        <pre class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-emerald-400 overflow-x-auto">$ ${m.lab.verifyCommand}</pre>
      </div>

      <!-- Emergency Classroom Troubleshooting Matrix -->
      <div class="space-y-3 pt-3">
        <div class="flex items-center justify-between">
          <span class="text-xs font-bold uppercase tracking-wider text-rose-400">
            🚨 Emergency Troubleshooting Matrix ("Teacher, It's Not Working!")
          </span>
          <button onclick="copyToClipboard('python3 labs/emergency_troubleshooter.py')" class="text-xs text-cyan-400 hover:text-cyan-300 font-mono">
            Run Auto-Troubleshooter Script
          </button>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-left text-xs border border-zinc-800 rounded-lg overflow-hidden">
            <thead class="bg-zinc-950 text-zinc-400 uppercase font-mono text-[10px]">
              <tr>
                <th class="p-2.5 border-b border-zinc-800">Symptom</th>
                <th class="p-2.5 border-b border-zinc-800">Root Cause</th>
                <th class="p-2.5 border-b border-zinc-800">Diagnostic Test</th>
                <th class="p-2.5 border-b border-zinc-800">Instructor 1-Line Fix Command</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-zinc-800 bg-zinc-900/60 font-mono">
              ${m.lab.emergencyTable.map(t => `
                <tr>
                  <td class="p-2.5 text-rose-300">${t.symptom}</td>
                  <td class="p-2.5 text-zinc-400">${t.cause}</td>
                  <td class="p-2.5 text-indigo-300">${t.diagnosis || 'Inspect logs'}</td>
                  <td class="p-2.5 text-emerald-400 bg-zinc-950/80 font-bold">${t.quickFixCmd}</td>
                </tr>
              `).join('')}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  `;
}

// 6. TEACHER QUALIFICATION EXAM TAB
function renderExamTab(m, content) {
  const isCertified = passedExams.has(m.id);
  content.innerHTML = `
    <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
      <div class="flex items-center justify-between border-b border-zinc-800 pb-3">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Teacher Certification Exam: Module ${m.id === 0 ? '0 (Primer)' : m.id}</span>
            ${isCertified ? '<span class="text-xs px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">CERTIFIED (PASS)</span>' : ''}
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Score &ge; 80% on scenario-based questions to validate pedagogical mastery before teaching this module.</p>
        </div>
      </div>

      <form id="exam-form-${m.id}" onsubmit="event.preventDefault(); submitExam(${m.id});" class="space-y-6">
        ${m.exam.map((q, qIdx) => `
          <div class="bg-zinc-950 border border-zinc-800 rounded-xl p-4 space-y-3" id="exam-card-${m.id}-${qIdx}">
            <span class="text-xs font-bold text-cyan-400 font-mono">Question ${qIdx + 1} of ${m.exam.length}:</span>
            <p class="text-sm font-medium text-zinc-200 leading-relaxed">${q.q}</p>

            <div class="space-y-2 pt-1">
              ${q.options.map((opt, optIdx) => `
                <label class="flex items-start space-x-3 p-2.5 rounded-lg border border-zinc-800/80 hover:bg-zinc-900 cursor-pointer transition-all text-xs text-zinc-300">
                  <input type="radio" name="q_${qIdx}" value="${optIdx}" class="mt-0.5 text-cyan-500 bg-zinc-900 border-zinc-700" required>
                  <span>${opt}</span>
                </label>
              `).join('')}}
            </div>

            <!-- Graded Explanation Box (Initially Hidden) -->
            <div id="exam-expl-${m.id}-${qIdx}" class="hidden p-3 rounded-lg text-xs leading-relaxed mt-2"></div>
          </div>
        `).join('')}

        <div class="flex items-center justify-between pt-4 border-t border-zinc-800">
          <div id="exam-score-banner-${m.id}" class="text-sm font-mono font-bold"></div>
          <button type="submit" class="px-5 py-2.5 rounded-lg bg-gradient-to-r from-amber-500 to-cyan-500 hover:from-amber-400 hover:to-cyan-400 text-zinc-950 font-bold text-xs shadow-lg transition-all">
            Submit Exam & Grade Answers
          </button>
        </div>
      </form>
    </div>
  `;
}

function submitExam(moduleId) {
  const m = MODULES_DATA.find(x => x.id === moduleId);
  let correctCount = 0;
  const form = document.getElementById(`exam-form-${moduleId}`);

  m.exam.forEach((q, qIdx) => {
    const selected = form.querySelector(`input[name="q_${qIdx}"]:checked`);
    const card = document.getElementById(`exam-card-${moduleId}-${qIdx}`);
    const explBox = document.getElementById(`exam-expl-${moduleId}-${qIdx}`);

    explBox.classList.remove('hidden');
    if (selected && parseInt(selected.value) === q.correctIndex) {
      correctCount++;
      card.className = "bg-zinc-950 border border-emerald-500/50 rounded-xl p-4 space-y-3";
      explBox.className = "p-3 rounded-lg text-xs leading-relaxed mt-2 bg-emerald-950/30 border border-emerald-500/30 text-emerald-200";
      explBox.innerHTML = `<strong>✓ Correct! Instructor Rationale:</strong> ${q.explanation}`;
    } else {
      card.className = "bg-zinc-950 border border-rose-500/50 rounded-xl p-4 space-y-3";
      explBox.className = "p-3 rounded-lg text-xs leading-relaxed mt-2 bg-rose-950/30 border border-rose-500/30 text-rose-200";
      explBox.innerHTML = `<strong>✗ Incorrect. Correct Option: "${q.options[q.correctIndex]}".</strong><br/><em>Rationale:</em> ${q.explanation}`;
    }
  });

  const pct = Math.round((correctCount / m.exam.length) * 100);
  const banner = document.getElementById(`exam-score-banner-${moduleId}`);

  if (pct >= 80) {
    passedExams.add(moduleId);
    banner.className = "text-sm font-mono font-bold text-emerald-400";
    banner.innerHTML = `🎉 PASSED: ${pct}% (${correctCount}/${m.exam.length}) - Module Certification Granted!`;
    copyToClipboard(`Certified: Module ${moduleId} passed with ${pct}%`);
  } else {
    banner.className = "text-sm font-mono font-bold text-rose-400";
    banner.innerHTML = `⚠️ SCORE: ${pct}% (${correctCount}/${m.exam.length}) - Review Master Lecture and Retake.`;
  }

  updateCertificationProgress();
  renderSidebar();
}

function updateCertificationProgress() {
  const count = passedExams.size;
  const total = MODULES_DATA.length;
  const pct = Math.round((count / total) * 100);

  const bar = document.getElementById('cohort-progress-bar');
  const txt = document.getElementById('cohort-progress-text');
  const badge = document.getElementById('badge-cert-status');

  if (bar) bar.style.width = pct + '%';
  if (txt) txt.innerText = `${count}/${total} Certified`;
  if (badge) {
    if (count >= 10) badge.innerText = "Level: Master Instructor (100%)";
    else if (count >= 7) badge.innerText = "Level: Senior Instructor";
    else if (count >= 3) badge.innerText = "Level: Certified Trainer";
    else if (count >= 1) badge.innerText = "Level: Associate Trainer";
    else badge.innerText = "Level: Candidate";
  }
}

// --- PROJECTOR SLIDE CONTROLS ---
function launchProjectorMode() {
  const modal = document.getElementById('projector-modal');
  if (!modal) return;
  modal.classList.remove('hidden');
  updateProjectorSlide();
}

function closeProjectorMode() {
  const modal = document.getElementById('projector-modal');
  if (modal) modal.classList.add('hidden');
}

function nextSlide() {
  const m = MODULES_DATA.find(x => x.id === currentModuleId);
  if (currentSlideIdx < m.slides.length - 1) {
    currentSlideIdx++;
    updateProjectorSlide();
    if (currentTab === 'slides') renderSlidesTab(m, document.getElementById('tab-content'));
  }
}

function prevSlide() {
  const m = MODULES_DATA.find(x => x.id === currentModuleId);
  if (currentSlideIdx > 0) {
    currentSlideIdx--;
    updateProjectorSlide();
    if (currentTab === 'slides') renderSlidesTab(m, document.getElementById('tab-content'));
  }
}

function toggleProjectorNotes() {
  const box = document.getElementById('proj-speaker-notes-box');
  if (box) box.classList.toggle('hidden');
}

function updateProjectorSlide() {
  const m = MODULES_DATA.find(x => x.id === currentModuleId);
  const slide = m.slides[currentSlideIdx] || m.slides[0];

  document.getElementById('proj-module-badge').innerText = `Module 0${m.id}`;
  document.getElementById('proj-module-title').innerText = m.title;
  document.getElementById('proj-slide-counter').innerText = `Slide ${currentSlideIdx + 1} of ${m.slides.length}`;

  const card = document.getElementById('proj-slide-card');
  card.innerHTML = `
    <h1 class="text-3xl font-extrabold text-white tracking-tight">${slide.title}</h1>
    <ul class="space-y-3 text-lg text-zinc-200 list-disc list-inside leading-relaxed">
      ${slide.bullets.map(b => `<li>${b}</li>`).join('')}
    </ul>
    ${slide.codeOrDiagram ? `
      <pre class="p-4 bg-zinc-950 border border-zinc-700 rounded-xl text-sm font-mono text-cyan-300 overflow-x-auto leading-relaxed">${slide.codeOrDiagram}</pre>
    ` : ''}
  `;

  document.getElementById('proj-speaker-notes-text').innerText = slide.speakerNotes;
}

// =========================================================================
// 4. SIMULATION RENDER DISPATCHER - ALL 10 MODULES IMPLEMENTED
// =========================================================================
function renderSimulationTab(m, container) {
  if (m.id === 0) {
    // Module 0 Simulator: Signal-to-Cloud Physical Bit Journey
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Signal-to-Cloud: The Physical Bit Journey Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 0 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Adjust temperature and ADC resolution. Observe continuous physics turn into discrete voltages, registers, bus frames, and cloud packets.</p>
        </div>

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
              <option value="16">16-bit ADC (65,536 steps - Industrial)</option>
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
            <span id="primer-out-busdetail" class="text-[11px] text-zinc-400 block">I2C Slave 0x48 + Reg 0x00</span>
          </div>

          <div class="p-3.5 bg-zinc-950 border border-purple-500/30 rounded-lg space-y-1">
            <span class="text-[10px] uppercase font-bold text-purple-400 block">Step 4: Cloud Wire Payload</span>
            <span id="primer-out-payload" class="text-lg font-mono font-bold text-purple-300">29 Bytes</span>
            <span class="text-[11px] text-zinc-400 block">MQTT Binary vs 208B HTTP</span>
          </div>
        </div>

        <div id="primer-narrative" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300 leading-relaxed"></div>
      </div>
    `;
    updatePrimerSim();
  } else if (m.id === 1) {
    // Module 1 Simulator: Fleet TCO & Cellular Bill Shock Calculator
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Fleet TCO & Cellular Bill Shock Calculator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 1 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Adjust fleet size, reporting interval, and payload size. Watch the 5-year CapEx/OpEx breakeven curve between Cellular and Private LoRaWAN.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Fleet Size (Devices):</span>
              <span id="tco-val-devices" class="text-cyan-400 font-mono font-bold">50,000</span>
            </div>
            <input type="range" id="tco-devices" min="1000" max="250000" step="5000" value="50000" oninput="updateTcoSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Uplink Interval (sec):</span>
              <span id="tco-val-interval" class="text-cyan-400 font-mono font-bold">60s</span>
            </div>
            <input type="range" id="tco-interval" min="5" max="300" step="5" value="60" oninput="updateTcoSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Payload Size (Bytes):</span>
              <span id="tco-val-bytes" class="text-cyan-400 font-mono font-bold">250 B</span>
            </div>
            <input type="range" id="tco-bytes" min="20" max="1000" step="10" value="250" oninput="updateTcoSim()" class="w-full sim-slider">
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
            <span class="text-[11px] text-zinc-500 uppercase block mb-1">Monthly Fleet Data Volume</span>
            <span id="tco-data-vol" class="text-xl font-bold font-mono text-white">504 GB</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-rose-500/20 rounded-lg">
            <span class="text-[11px] text-rose-400 uppercase block mb-1">5-Yr Cellular OpEx Bill</span>
            <span id="tco-cellular-cost" class="text-xl font-bold font-mono text-rose-400">$2,550,000</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-emerald-500/20 rounded-lg">
            <span class="text-[11px] text-emerald-400 uppercase block mb-1">5-Yr Private LoRaWAN CapEx+OpEx</span>
            <span id="tco-lora-cost" class="text-xl font-bold font-mono text-emerald-400">$61,250</span>
          </div>
        </div>

        <div id="tco-verdict" class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-xs text-zinc-300 font-mono"></div>
      </div>
    `;
    updateTcoSim();
  } else if (m.id === 2) {
    // Module 2 Simulator: Sensor Deadband Edge Filter & Spooling Buffer
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Sensor Deadband Filter & Spooling Buffer Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 2 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Adjust deadband threshold and sensor noise. Watch how edge filtering suppresses redundant steady-state telemetry while logging significant anomalies.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Deadband Threshold (Epsilon):</span>
              <span id="db-val-thresh" class="text-cyan-400 font-mono font-bold">&plusmn;1.0 &deg;C</span>
            </div>
            <input type="range" id="db-thresh" min="0.1" max="5.0" step="0.1" value="1.0" oninput="updateDeadbandSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Sensor Noise Amplitude:</span>
              <span id="db-val-noise" class="text-cyan-400 font-mono font-bold">&plusmn;0.4 &deg;C</span>
            </div>
            <input type="range" id="db-noise" min="0.0" max="2.0" step="0.1" value="0.4" oninput="updateDeadbandSim()" class="w-full sim-slider">
          </div>

          <div>
            <label class="text-xs text-zinc-400 block mb-1">Network WAN State:</label>
            <select id="db-wan-state" onchange="updateDeadbandSim()" class="w-full bg-zinc-900 border border-zinc-700 rounded p-2 text-xs text-zinc-200">
              <option value="online" selected>WAN Online (Live MQTT Ingress)</option>
              <option value="offline">WAN Offline (Spooling to SQLite Disk)</option>
            </select>
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
            <span class="text-[11px] text-zinc-500 uppercase block mb-1">Raw Sensor Samples (10 Hz)</span>
            <span class="text-xl font-bold font-mono text-white">100 Samples</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-emerald-500/20 rounded-lg">
            <span class="text-[11px] text-emerald-400 uppercase block mb-1">Published Packets</span>
            <span id="db-out-published" class="text-xl font-bold font-mono text-emerald-400">12 Packets</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-cyan-500/20 rounded-lg">
            <span class="text-[11px] text-cyan-400 uppercase block mb-1">Bandwidth Savings</span>
            <span id="db-out-savings" class="text-xl font-bold font-mono text-cyan-300">88.0%</span>
          </div>
        </div>

        <div id="db-verdict" class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-xs text-zinc-300 font-mono"></div>
      </div>
    `;
    updateDeadbandSim();
  } else if (m.id === 3) {
    // Module 3 Simulator: Payload Serialization Inspector (JSON vs CBOR vs Protobuf)
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Binary Serialization & Airtime Inspector</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 3 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Compare on-the-wire payload sizes, radio Time-on-Air (ToA), and cellular fleet costs between JSON, CBOR, and Protocol Buffers.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Fleet Size:</span>
              <span id="ser-val-devices" class="text-cyan-400 font-mono font-bold">50,000 Nodes</span>
            </div>
            <input type="range" id="ser-devices" min="5000" max="100000" step="5000" value="50000" oninput="updateSerSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Reporting Frequency:</span>
              <span id="ser-val-rate" class="text-cyan-400 font-mono font-bold">Every 60 Seconds</span>
            </div>
            <input type="range" id="ser-rate" min="10" max="300" step="10" value="60" oninput="updateSerSim()" class="w-full sim-slider">
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-rose-500/30 rounded-lg space-y-2">
            <span class="text-xs font-bold text-rose-400 uppercase block">1. JSON (Text ASCII)</span>
            <div class="text-2xl font-bold font-mono text-white">280 Bytes</div>
            <p class="text-[11px] text-zinc-400 font-mono">Repeats text keys on every message</p>
            <div id="ser-cost-json" class="text-sm font-mono text-rose-300 font-bold">$9,855,000 / yr</div>
          </div>

          <div class="p-4 bg-zinc-950 border border-amber-500/30 rounded-lg space-y-2">
            <span class="text-xs font-bold text-amber-400 uppercase block">2. CBOR (Binary JSON)</span>
            <div class="text-2xl font-bold font-mono text-amber-300">62 Bytes</div>
            <p class="text-[11px] text-zinc-400 font-mono">Binary type-tags without text encoding</p>
            <div id="ser-cost-cbor" class="text-sm font-mono text-amber-300 font-bold">$2,182,250 / yr</div>
          </div>

          <div class="p-4 bg-zinc-950 border border-emerald-500/30 rounded-lg space-y-2">
            <span class="text-xs font-bold text-emerald-400 uppercase block">3. Protobuf (Compiled Binary)</span>
            <div class="text-2xl font-bold font-mono text-emerald-300">28 Bytes</div>
            <p class="text-[11px] text-zinc-400 font-mono">Field tags + ZigZag integer varints</p>
            <div id="ser-cost-proto" class="text-sm font-mono text-emerald-300 font-bold">$985,500 / yr</div>
          </div>
        </div>

        <div id="ser-verdict" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300"></div>
      </div>
    `;
    updateSerSim();
  } else if (m.id === 4) {
    // Module 4 Simulator: Kafka Partition & Consumer Group Rebalancing Simulator
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Kafka Partition & Consumer Group Rebalancing Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 4 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Adjust message ingress rate, number of Kafka partitions, and active consumer worker pods. Observe consumer lag and system throughput headroom.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Ingress Rate (msgs/sec):</span>
              <span id="kafka-val-ingress" class="text-cyan-400 font-mono font-bold">20,000 msgs/s</span>
            </div>
            <input type="range" id="kafka-ingress" min="5000" max="100000" step="5000" value="20000" oninput="updateKafkaSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Topic Partitions:</span>
              <span id="kafka-val-parts" class="text-cyan-400 font-mono font-bold">8 Partitions</span>
            </div>
            <input type="range" id="kafka-parts" min="2" max="32" step="2" value="8" oninput="updateKafkaSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Active Consumer Pods:</span>
              <span id="kafka-val-pods" class="text-cyan-400 font-mono font-bold">8 Pods</span>
            </div>
            <input type="range" id="kafka-pods" min="1" max="32" step="1" value="8" oninput="updateKafkaSim()" class="w-full sim-slider">
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
            <span class="text-[11px] text-zinc-500 uppercase block mb-1">Total Processing Capacity</span>
            <span id="kafka-out-capacity" class="text-xl font-bold font-mono text-white">20,000 msgs/s</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-cyan-500/20 rounded-lg">
            <span class="text-[11px] text-cyan-400 uppercase block mb-1">Effective Parallel Workers</span>
            <span id="kafka-out-workers" class="text-xl font-bold font-mono text-cyan-300">8 Active (0 Idle)</span>
          </div>

          <div class="p-4 bg-zinc-950 border rounded-lg" id="kafka-lag-card">
            <span class="text-[11px] uppercase block mb-1 text-zinc-400">Consumer Lag Status</span>
            <span id="kafka-out-lag" class="text-xl font-bold font-mono text-emerald-400">STABLE (0 Lag)</span>
          </div>
        </div>

        <div id="kafka-verdict" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300"></div>
      </div>
    `;
    updateKafkaSim();
  } else if (m.id === 5) {
    // Module 5 Simulator: Predictive Maintenance Remaining Useful Life (RUL) & INT8 Quantization
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>TinyML INT8 Quantization & Bearing RUL Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 5 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Adjust industrial motor vibration and operating hours. Observe TinyML INT8 memory compaction and real-time Remaining Useful Life (RUL) estimation.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Measured Vibration RMS (mm/s):</span>
              <span id="rul-val-vib" class="text-cyan-400 font-mono font-bold">1.8 mm/s</span>
            </div>
            <input type="range" id="rul-vib" min="0.5" max="12.0" step="0.1" value="1.8" oninput="updateRulSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Accumulated Operating Hours:</span>
              <span id="rul-val-hours" class="text-cyan-400 font-mono font-bold">4,200 Hours</span>
            </div>
            <input type="range" id="rul-hours" min="100" max="25000" step="100" value="4200" oninput="updateRulSim()" class="w-full sim-slider">
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-indigo-500/30 rounded-lg">
            <span class="text-[11px] text-indigo-400 uppercase block mb-1">TinyML Model Memory (INT8)</span>
            <span class="text-xl font-bold font-mono text-indigo-300">1.05 MB (75% Saved)</span>
            <span class="text-[10px] text-zinc-500 block mt-1">Down from 4.2 MB in FP32</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-cyan-500/30 rounded-lg">
            <span class="text-[11px] text-cyan-400 uppercase block mb-1">ISO 10816 Severity Class</span>
            <span id="rul-out-class" class="text-xl font-bold font-mono text-emerald-400">Class A: Good</span>
            <span class="text-[10px] text-zinc-500 block mt-1">Normal continuous operation</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-amber-500/30 rounded-lg">
            <span class="text-[11px] text-amber-400 uppercase block mb-1">Estimated RUL</span>
            <span id="rul-out-rul" class="text-xl font-bold font-mono text-amber-300">12,400 Hours</span>
            <span class="text-[10px] text-zinc-500 block mt-1">Remaining Useful Life</span>
          </div>
        </div>

        <div id="rul-verdict" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300"></div>
      </div>
    `;
    updateRulSim();
  } else if (m.id === 6) {
    // Module 6 Simulator: Dual-Bank A/B Flash & Watchdog Rollback Simulator
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Dual-Bank A/B Flash & Watchdog Rollback Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 6 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Simulate an over-the-air firmware update. Test successful boot confirmation vs watchdog crash rollback.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div class="space-y-3">
            <label class="text-xs text-zinc-400 block font-semibold">Step 1: Firmware Image Integrity:</label>
            <div class="flex gap-2">
              <button onclick="setOtaTamper(false)" id="btn-ota-valid" class="px-3 py-1.5 rounded text-xs font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                Valid ECDSA Signature
              </button>
              <button onclick="setOtaTamper(true)" id="btn-ota-tamper" class="px-3 py-1.5 rounded text-xs font-semibold text-zinc-400 hover:text-zinc-200">
                Tampered Binary (Corrupt Signature)
              </button>
            </div>
          </div>

          <div class="space-y-3">
            <label class="text-xs text-zinc-400 block font-semibold">Step 2: Trial Boot Action:</label>
            <div class="flex gap-2">
              <button onclick="triggerOtaUpdate(true)" class="px-3 py-1.5 rounded text-xs font-semibold bg-cyan-600 hover:bg-cyan-500 text-white">
                Simulate Healthy Update (boot_confirm)
              </button>
              <button onclick="triggerOtaUpdate(false)" class="px-3 py-1.5 rounded text-xs font-semibold bg-rose-600 hover:bg-rose-500 text-white">
                Simulate Panic / Watchdog Timeout
              </button>
            </div>
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div class="p-4 bg-zinc-950 border border-cyan-500/40 rounded-xl space-y-2" id="flash-bank-a">
            <div class="flex justify-between items-center">
              <span class="text-xs font-bold text-cyan-400 uppercase font-mono">FLASH BANK A (512 KB)</span>
              <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 font-bold" id="badge-bank-a">ACTIVE</span>
            </div>
            <p class="text-sm font-mono text-zinc-200" id="desc-bank-a">Firmware: v1.0.0-RELEASE (SHA-256 Validated)</p>
          </div>

          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-xl space-y-2" id="flash-bank-b">
            <div class="flex justify-between items-center">
              <span class="text-xs font-bold text-zinc-400 uppercase font-mono">FLASH BANK B (512 KB)</span>
              <span class="text-[10px] px-2 py-0.5 rounded bg-zinc-800 text-zinc-400" id="badge-bank-b">PASSIVE</span>
            </div>
            <p class="text-sm font-mono text-zinc-400" id="desc-bank-b">Firmware: Staging (Empty / Standby)</p>
          </div>
        </div>

        <div id="ota-log" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300 space-y-1">
          <div>[BOOTLOADER READY] Active partition is Bank A. Hardware watchdog enabled.</div>
        </div>
      </div>
    `;
  } else if (m.id === 7) {
    // Module 7 Simulator: Fleet Device Rollout Canary Deployment Simulator
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Fleet DevSecOps Canary Rollout Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 7 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Simulate rolling out an edge container update to a 10,000-device fleet across progressive canary waves.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <label class="text-xs text-zinc-400 block mb-1">Injected Failure Rate in New Image:</label>
            <select id="canary-fail-rate" class="w-full bg-zinc-900 border border-zinc-700 rounded p-2 text-xs text-zinc-200">
              <option value="0.0">0.0% (Clean Stable Release)</option>
              <option value="0.003">0.3% (Normal Transient Noise - Below Circuit Breaker)</option>
              <option value="0.08" selected>8.0% (Critical Bug - Trips Circuit Breaker!)</option>
            </select>
          </div>

          <div class="flex items-end">
            <button onclick="runCanarySimulation()" class="w-full py-2.5 rounded bg-gradient-to-r from-cyan-600 to-indigo-600 hover:from-cyan-500 hover:to-indigo-500 text-white font-bold text-xs shadow-lg">
              Launch Automated Canary Rollout
            </button>
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-4 gap-3">
          <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg" id="canary-wave-1">
            <span class="text-[10px] uppercase font-bold text-cyan-400 block">Wave 1: Canaries (1%)</span>
            <span class="text-base font-bold font-mono text-white">100 Devices</span>
            <span class="text-[11px] text-zinc-400 block" id="canary-status-1">Pending</span>
          </div>

          <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg" id="canary-wave-2">
            <span class="text-[10px] uppercase font-bold text-indigo-400 block">Wave 2: Pioneers (5%)</span>
            <span class="text-base font-bold font-mono text-white">500 Devices</span>
            <span class="text-[11px] text-zinc-400 block" id="canary-status-2">Pending</span>
          </div>

          <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg" id="canary-wave-3">
            <span class="text-[10px] uppercase font-bold text-purple-400 block">Wave 3: Cohort (25%)</span>
            <span class="text-base font-bold font-mono text-white">2,500 Devices</span>
            <span class="text-[11px] text-zinc-400 block" id="canary-status-3">Pending</span>
          </div>

          <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg" id="canary-wave-4">
            <span class="text-[10px] uppercase font-bold text-emerald-400 block">Wave 4: Complete (69%)</span>
            <span class="text-base font-bold font-mono text-white">6,900 Devices</span>
            <span class="text-[11px] text-zinc-400 block" id="canary-status-4">Pending</span>
          </div>
        </div>

        <div id="canary-narrative" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300">
          Click 'Launch Automated Canary Rollout' to observe the progressive delivery pipeline.
        </div>
      </div>
    `;
  } else if (m.id === 8) {
    // Module 8 Simulator: Federated Learning Decentralized FedAvg Simulator
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Federated Learning Decentralized FedAvg Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 8 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Simulate 5 distributed industrial plant nodes training locally on private data and uploading weight deltas to a central FedAvg aggregation engine.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Communication Rounds:</span>
              <span id="fl-val-rounds" class="text-cyan-400 font-mono font-bold">5 Rounds</span>
            </div>
            <input type="range" id="fl-rounds" min="1" max="10" step="1" value="5" oninput="updateFlSim()" class="w-full sim-slider">
          </div>

          <div class="flex items-end">
            <button onclick="runFlTraining()" class="w-full py-2.5 rounded bg-cyan-600 hover:bg-cyan-500 text-white font-bold text-xs shadow-lg">
              Execute FedAvg Aggregation Round
            </button>
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
            <span class="text-[11px] text-zinc-500 uppercase block mb-1">Global Model Loss</span>
            <span id="fl-out-loss" class="text-xl font-bold font-mono text-white">0.6842</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-emerald-500/20 rounded-lg">
            <span class="text-[11px] text-emerald-400 uppercase block mb-1">Global Classification Accuracy</span>
            <span id="fl-out-acc" class="text-xl font-bold font-mono text-emerald-400">76.4%</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-purple-500/20 rounded-lg">
            <span class="text-[11px] text-purple-400 uppercase block mb-1">Raw Private Data Kept at Edge</span>
            <span class="text-xl font-bold font-mono text-purple-300">100% (0 Bytes Leaked)</span>
          </div>
        </div>

        <div id="fl-narrative" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300"></div>
      </div>
    `;
    updateFlSim();
  } else if (m.id === 9) {
    // Module 9 Simulator: Battery Duty-Cycling & Energy Harvesting Calculator
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Battery Duty-Cycling & Energy Harvesting Calculator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 9 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Adjust active transmission time, deep sleep current, and solar energy harvesting. Compute total operational battery lifespan in years.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Active Tx Duration (ms):</span>
              <span id="pwr-val-tx" class="text-cyan-400 font-mono font-bold">100 ms</span>
            </div>
            <input type="range" id="pwr-tx" min="20" max="2000" step="20" value="100" oninput="updatePowerSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Deep Sleep Interval (sec):</span>
              <span id="pwr-val-sleep" class="text-cyan-400 font-mono font-bold">600s (10 min)</span>
            </div>
            <input type="range" id="pwr-sleep" min="10" max="3600" step="10" value="600" oninput="updatePowerSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Solar Harvesting (mW):</span>
              <span id="pwr-val-solar" class="text-cyan-400 font-mono font-bold">0.0 mW (None)</span>
            </div>
            <input type="range" id="pwr-solar" min="0" max="10" step="0.5" value="0" oninput="updatePowerSim()" class="w-full sim-slider">
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
            <span class="text-[11px] text-zinc-500 uppercase block mb-1">Average Current Draw</span>
            <span id="pwr-out-iavg" class="text-xl font-bold font-mono text-white">0.018 mA</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-cyan-500/20 rounded-lg">
            <span class="text-[11px] text-cyan-400 uppercase block mb-1">Duty Cycle (D)</span>
            <span id="pwr-out-duty" class="text-xl font-bold font-mono text-cyan-300">0.017%</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-emerald-500/20 rounded-lg">
            <span class="text-[11px] text-emerald-400 uppercase block mb-1">Projected Battery Lifespan</span>
            <span id="pwr-out-life" class="text-xl font-bold font-mono text-emerald-400">12.8 Years</span>
          </div>
        </div>

        <div id="pwr-verdict" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300"></div>
      </div>
    `;
    updatePowerSim();
  }
}

// -------------------------------------------------------------------------
// SIMULATION ENGINE LOGIC FUNCTIONS
// -------------------------------------------------------------------------

// Module 0: Primer Sim
function updatePrimerSim() {
  const temp = parseFloat(document.getElementById('primer-temp')?.value || 65);
  const bits = parseInt(document.getElementById('primer-adc-bits')?.value || 10);
  const bus = document.getElementById('primer-bus')?.value || 'i2c';

  const valTempEl = document.getElementById('primer-val-temp');
  if (valTempEl) valTempEl.innerText = temp.toFixed(1) + ' °C';

  const analogV = 0.5 + (temp / 100.0) * 2.5;
  const maxCounts = (1 << bits) - 1;
  const rawCount = Math.round((analogV / 3.3) * maxCounts);
  const measV = (rawCount / maxCounts) * 3.3;
  const reconTemp = ((measV - 0.5) / 2.5) * 100.0;
  const tempErr = Math.abs(temp - reconTemp);

  const voltEl = document.getElementById('primer-out-voltage');
  if (voltEl) voltEl.innerText = analogV.toFixed(4) + ' V';
  const rawEl = document.getElementById('primer-out-raw');
  if (rawEl) rawEl.innerText = `0x${rawCount.toString(16).toUpperCase().padStart(bits > 8 ? 4 : 2, '0')} (${rawCount})`;
  const errEl = document.getElementById('primer-out-err');
  if (errEl) errEl.innerText = `Quantization Err: ±${tempErr.toFixed(3)} °C`;

  const frameEl = document.getElementById('primer-out-busframe');
  const busDetailEl = document.getElementById('primer-out-busdetail');
  const hexVal = rawCount.toString(16).toUpperCase().padStart(4, '0');
  const hiByte = hexVal.substring(0, 2);
  const loByte = hexVal.substring(2, 4);

  if (frameEl && busDetailEl) {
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
  }

  const narrative = document.getElementById('primer-narrative');
  if (narrative) {
    narrative.innerHTML = `
      <strong>Classroom Insight for Trainees:</strong><br/>
      • At <strong>${temp.toFixed(1)}°C</strong>, the sensor outputs an analog continuous voltage of <strong>${analogV.toFixed(4)}V</strong>.<br/>
      • Your <strong>${bits}-bit ADC</strong> divides the 3.3V range into <strong>${maxCounts.toLocaleString()} discrete steps</strong>, resulting in a step resolution of <strong>${((3.3 / maxCounts)*1000).toFixed(2)} mV/step</strong>.<br/>
      • Notice how an 8-bit ADC produces noticeable quantization error (&plusmn;0.23°C), while a 12-bit ADC provides high precision (&plusmn;0.016°C).<br/>
      • When transmitting this reading, standard HTTP JSON sends <strong>208 bytes</strong> of verbose ASCII headers, whereas IoT Binary MQTT sends only <strong>29 bytes</strong> on the wire—cutting cellular data consumption by <strong>86%</strong>!
    `;
  }
}

// Module 1: Fleet TCO Sim
function updateTcoSim() {
  const devices = parseInt(document.getElementById('tco-devices')?.value || 50000);
  const interval = parseInt(document.getElementById('tco-interval')?.value || 60);
  const bytes = parseInt(document.getElementById('tco-bytes')?.value || 250);

  const devEl = document.getElementById('tco-val-devices');
  if (devEl) devEl.innerText = devices.toLocaleString();
  const intEl = document.getElementById('tco-val-interval');
  if (intEl) intEl.innerText = interval + 's';
  const byteEl = document.getElementById('tco-val-bytes');
  if (byteEl) byteEl.innerText = bytes + ' B';

  const dailyMsgs = 86400 / interval;
  const monthlyMb = (devices * dailyMsgs * bytes * 30) / (1024 * 1024);
  const monthlyGb = monthlyMb / 1024;
  
  const cellularCost5Yr = devices * 0.85 * 60;
  const gatewaysNeeded = Math.ceil(devices / 2000);
  const loraCost5Yr = (gatewaysNeeded * 1200) + (gatewaysNeeded * 50 * 5);

  const volEl = document.getElementById('tco-data-vol');
  if (volEl) volEl.innerText = Math.round(monthlyGb).toLocaleString() + ' GB';
  const cellEl = document.getElementById('tco-cellular-cost');
  if (cellEl) cellEl.innerText = '$' + Math.round(cellularCost5Yr).toLocaleString();
  const loraEl = document.getElementById('tco-lora-cost');
  if (loraEl) loraEl.innerText = '$' + Math.round(loraCost5Yr).toLocaleString();

  const savings = cellularCost5Yr - loraCost5Yr;
  const verdict = document.getElementById('tco-verdict');
  if (verdict) {
    verdict.innerHTML = `
      <strong>Instructor Takeaway:</strong> For a fleet of ${devices.toLocaleString()} devices at ${interval}s reporting, 
      deploying a private LoRaWAN network saves <strong>$${Math.round(savings).toLocaleString()}</strong> over 5 years compared to public cellular SIMs.
    `;
  }
}

// Module 2: Deadband Sim
function updateDeadbandSim() {
  const thresh = parseFloat(document.getElementById('db-thresh')?.value || 1.0);
  const noise = parseFloat(document.getElementById('db-noise')?.value || 0.4);
  const wanState = document.getElementById('db-wan-state')?.value || 'online';

  const threshEl = document.getElementById('db-val-thresh');
  if (threshEl) threshEl.innerText = `±${thresh.toFixed(1)} °C`;
  const noiseEl = document.getElementById('db-val-noise');
  if (noiseEl) noiseEl.innerText = `±${noise.toFixed(1)} °C`;

  // Simulate 100 samples with noise around steady state
  let published = 0;
  let lastVal = 65.0;
  for (let i = 0; i < 100; i++) {
    const rawVal = 65.0 + (Math.random() - 0.5) * noise * 2;
    if (Math.abs(rawVal - lastVal) >= thresh || i % 25 === 0) {
      published++;
      lastVal = rawVal;
    }
  }

  const pubEl = document.getElementById('db-out-published');
  if (pubEl) pubEl.innerText = `${published} Packets`;
  const savEl = document.getElementById('db-out-savings');
  const savingsPct = ((100 - published) / 100) * 100;
  if (savEl) savEl.innerText = `${savingsPct.toFixed(1)}%`;

  const verdictEl = document.getElementById('db-verdict');
  if (verdictEl) {
    if (wanState === 'online') {
      verdictEl.innerHTML = `
        <strong>Gateway Status: ONLINE</strong><br/>
        • Raw sampling at 10 Hz produced 100 readings.<br/>
        • Deadband filter suppressed <strong>${100 - published} identical readings</strong>, cutting cellular traffic by <strong>${savingsPct.toFixed(1)}%</strong>.<br/>
        • Heartbeat timer ensured sensor vitality every 25 samples.
      `;
    } else {
      verdictEl.innerHTML = `
        <strong class="text-amber-400">Gateway Status: OFFLINE (Store-and-Forward Active)</strong><br/>
        • Network drop detected. <strong>${published} filtered readings</strong> successfully spooled to local SQLite WAL disk buffer.<br/>
        • Flash writes committed with zero locks. Zero data loss during network outage!
      `;
    }
  }
}

// Module 3: Serialization Sim
function updateSerSim() {
  const devices = parseInt(document.getElementById('ser-devices')?.value || 50000);
  const rate = parseInt(document.getElementById('ser-rate')?.value || 60);

  const devEl = document.getElementById('ser-val-devices');
  if (devEl) devEl.innerText = `${devices.toLocaleString()} Nodes`;
  const rateEl = document.getElementById('ser-val-rate');
  if (rateEl) rateEl.innerText = `Every ${rate} Seconds`;

  const msgsPerYear = (86400 / rate) * 365 * devices;
  const costPerMb = 1.25 / (1024 * 1024); // $1.25 per MB

  const costJson = Math.round(msgsPerYear * 280 * costPerMb);
  const costCbor = Math.round(msgsPerYear * 62 * costPerMb);
  const costProto = Math.round(msgsPerYear * 28 * costPerMb);

  const jsonEl = document.getElementById('ser-cost-json');
  if (jsonEl) jsonEl.innerText = `$${costJson.toLocaleString()} / yr`;
  const cborEl = document.getElementById('ser-cost-cbor');
  if (cborEl) cborEl.innerText = `$${costCbor.toLocaleString()} / yr`;
  const protoEl = document.getElementById('ser-cost-proto');
  if (protoEl) protoEl.innerText = `$${costProto.toLocaleString()} / yr`;

  const verdict = document.getElementById('ser-verdict');
  if (verdict) {
    verdict.innerHTML = `
      <strong>Pedagogical Analysis for Fleet Architects:</strong><br/>
      • Transmitting JSON strings over cellular costs an astounding <strong>$${costJson.toLocaleString()}</strong> per year.<br/>
      • Compiling into Protocol Buffers binary slashes the bill down to <strong>$${costProto.toLocaleString()}</strong> per year.<br/>
      • Net corporate savings: <strong>$${(costJson - costProto).toLocaleString()} annually</strong>—paying for the entire engineering team!
    `;
  }
}

// Module 4: Kafka Sim
function updateKafkaSim() {
  const ingress = parseInt(document.getElementById('kafka-ingress')?.value || 20000);
  const parts = parseInt(document.getElementById('kafka-parts')?.value || 8);
  const pods = parseInt(document.getElementById('kafka-pods')?.value || 8);

  const ingEl = document.getElementById('kafka-val-ingress');
  if (ingEl) ingEl.innerText = `${ingress.toLocaleString()} msgs/s`;
  const partEl = document.getElementById('kafka-val-parts');
  if (partEl) partEl.innerText = `${parts} Partitions`;
  const podEl = document.getElementById('kafka-val-pods');
  if (podEl) podEl.innerText = `${pods} Pods`;

  const workerCapacity = 2500; // 2,500 msgs/sec per worker pod
  const effectiveWorkers = Math.min(parts, pods);
  const idlePods = Math.max(0, pods - parts);
  const totalCapacity = effectiveWorkers * workerCapacity;

  const capEl = document.getElementById('kafka-out-capacity');
  if (capEl) capEl.innerText = `${totalCapacity.toLocaleString()} msgs/s`;

  const workEl = document.getElementById('kafka-out-workers');
  if (workEl) workEl.innerText = `${effectiveWorkers} Active (${idlePods} Idle)`;

  const lagEl = document.getElementById('kafka-out-lag');
  const lagCard = document.getElementById('kafka-lag-card');
  const verdict = document.getElementById('kafka-verdict');

  if (totalCapacity >= ingress) {
    const headroom = Math.round(((totalCapacity - ingress) / totalCapacity) * 100);
    if (lagEl) {
      lagEl.className = "text-xl font-bold font-mono text-emerald-400";
      lagEl.innerText = `STABLE (${headroom}% Headroom)`;
    }
    if (lagCard) lagCard.className = "p-4 bg-zinc-950 border border-emerald-500/30 rounded-lg";
    if (verdict) {
      verdict.innerHTML = `
        <strong>Cluster Health: OPTIMAL</strong><br/>
        • Ingress of ${ingress.toLocaleString()} msgs/sec is fully handled by ${effectiveWorkers} active consumer workers.<br/>
        ${idlePods > 0 ? `• <span class="text-amber-400">Warning:</span> You deployed ${pods} pods for ${parts} partitions. ${idlePods} pod(s) sit idle because a Kafka partition cannot be split across consumers in the same group.` : '• All consumer pods are assigned 1 partition with zero idle waste.'}
      `;
    }
  } else {
    const lagRate = ingress - totalCapacity;
    if (lagEl) {
      lagEl.className = "text-xl font-bold font-mono text-rose-400";
      lagEl.innerText = `FALLING BEHIND (+${lagRate.toLocaleString()}/s)`;
    }
    if (lagCard) lagCard.className = "p-4 bg-zinc-950 border border-rose-500/30 rounded-lg";
    if (verdict) {
      verdict.innerHTML = `
        <strong class="text-rose-400">Cluster Alert: CRITICAL CONSUMER LAG DETECTED</strong><br/>
        • Workers can only process ${totalCapacity.toLocaleString()} msgs/sec, but ingress is ${ingress.toLocaleString()} msgs/sec.<br/>
        • Lag is accumulating at <strong>+${lagRate.toLocaleString()} records every second</strong>!<br/>
        • Solution: Increase partitions to at least ${Math.ceil(ingress / workerCapacity)} and scale consumer pods to match.
      `;
    }
  }
}

// Module 5: RUL Sim
function updateRulSim() {
  const vib = parseFloat(document.getElementById('rul-vib')?.value || 1.8);
  const hours = parseInt(document.getElementById('rul-hours')?.value || 4200);

  const vibEl = document.getElementById('rul-val-vib');
  if (vibEl) vibEl.innerText = `${vib.toFixed(1)} mm/s`;
  const hoursEl = document.getElementById('rul-val-hours');
  if (hoursEl) hoursEl.innerText = `${hours.toLocaleString()} Hours`;

  let isoClass = "Class A: Good";
  let isoColor = "text-emerald-400";
  let rulHours = Math.max(0, Math.round(20000 - (hours * 0.8) - (vib * 1200)));

  if (vib > 7.1) {
    isoClass = "Class D: Unacceptable (DANGER)";
    isoColor = "text-rose-500";
    rulHours = Math.min(rulHours, 48);
  } else if (vib > 4.5) {
    isoClass = "Class C: Unsatisfactory (Alert)";
    isoColor = "text-amber-400";
    rulHours = Math.min(rulHours, 500);
  } else if (vib > 2.8) {
    isoClass = "Class B: Acceptable (Wear)";
    isoColor = "text-cyan-300";
  }

  const classEl = document.getElementById('rul-out-class');
  if (classEl) {
    classEl.className = `text-xl font-bold font-mono ${isoColor}`;
    classEl.innerText = isoClass;
  }
  const rulEl = document.getElementById('rul-out-rul');
  if (rulEl) {
    rulEl.className = `text-xl font-bold font-mono ${isoColor}`;
    rulEl.innerText = `${rulHours.toLocaleString()} Hours`;
  }

  const verdict = document.getElementById('rul-verdict');
  if (verdict) {
    verdict.innerHTML = `
      <strong>ISO 10816 Predictive Diagnostics:</strong><br/>
      • At <strong>${vib.toFixed(1)} mm/s RMS vibration</strong>, the motor is operating in <strong>${isoClass}</strong>.<br/>
      • The TinyML autoencoder predicts <strong>${rulHours.toLocaleString()} operational hours</strong> remaining before catastrophic bearing seizure.<br/>
      • Running inference locally via INT8 quantization avoids uploading raw 12.8 kHz accelerometer streams, saving $4,000/month in satellite bandwidth.
    `;
  }
}

// Module 6: OTA Simulator State
let isOtaTampered = false;
function setOtaTamper(val) {
  isOtaTampered = val;
  const btnV = document.getElementById('btn-ota-valid');
  const btnT = document.getElementById('btn-ota-tamper');
  if (btnV && btnT) {
    if (val) {
      btnT.className = "px-3 py-1.5 rounded text-xs font-semibold bg-rose-500/20 text-rose-300 border border-rose-500/30";
      btnV.className = "px-3 py-1.5 rounded text-xs font-semibold text-zinc-400 hover:text-zinc-200";
    } else {
      btnV.className = "px-3 py-1.5 rounded text-xs font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30";
      btnT.className = "px-3 py-1.5 rounded text-xs font-semibold text-zinc-400 hover:text-zinc-200";
    }
  }
}

function triggerOtaUpdate(shouldConfirm) {
  const log = document.getElementById('ota-log');
  const badgeA = document.getElementById('badge-bank-a');
  const badgeB = document.getElementById('badge-bank-b');
  const bankACard = document.getElementById('flash-bank-a');
  const bankBCard = document.getElementById('flash-bank-b');

  if (isOtaTampered) {
    if (log) {
      log.innerHTML = `
        <div class="text-cyan-400">[OTA RECV] Downloaded 512 KB firmware bundle to Bank B.</div>
        <div class="text-amber-400">[BOOTLOADER] Verifying ECDSA NIST P-256 digital signature...</div>
        <div class="text-rose-400 font-bold">[SECURITY FAULT] Signature verification FAILED! Hash mismatch (Avalanche effect).</div>
        <div class="text-rose-300">[REJECTED] Erasing corrupted Bank B staging area. Boot pointer remains firmly on Bank A!</div>
      `;
    }
    return;
  }

  if (shouldConfirm) {
    if (badgeA && badgeB && bankACard && bankBCard) {
      badgeA.className = "text-[10px] px-2 py-0.5 rounded bg-zinc-800 text-zinc-400";
      badgeA.innerText = "PASSIVE";
      bankACard.className = "p-4 bg-zinc-950 border border-zinc-800 rounded-xl space-y-2";

      badgeB.className = "text-[10px] px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 font-bold";
      badgeB.innerText = "ACTIVE (v2.0.0)";
      bankBCard.className = "p-4 bg-zinc-950 border border-emerald-500/40 rounded-xl space-y-2";
    }

    if (log) {
      log.innerHTML = `
        <div class="text-cyan-400">[OTA RECV] Downloaded 512 KB firmware bundle to Bank B.</div>
        <div class="text-emerald-400">[BOOTLOADER] ECDSA signature VERIFIED via burned OTP eFuse public key.</div>
        <div class="text-cyan-300">[TRIAL BOOT] Swapped boot pointer to Bank B. Starting 60s Watchdog timer...</div>
        <div class="text-zinc-300">• Wi-Fi Connection Established (RSSI: -58 dBm)</div>
        <div class="text-zinc-300">• mTLS Handshake Completed with EMQX Broker (Port 8883)</div>
        <div class="text-emerald-300 font-bold">[SUCCESS] Application called boot_confirm()! Bank B marked permanent.</div>
      `;
    }
  } else {
    if (log) {
      log.innerHTML = `
        <div class="text-cyan-400">[OTA RECV] Downloaded 512 KB firmware bundle to Bank B.</div>
        <div class="text-emerald-400">[BOOTLOADER] ECDSA signature verified. Swapped boot pointer to Bank B.</div>
        <div class="text-amber-300">[TRIAL BOOT] Rebooted into Bank B. Watchdog counting down (60s)...</div>
        <div class="text-rose-400 font-bold">[PANIC] Kernel crash! Null pointer exception in Wi-Fi driver!</div>
        <div class="text-rose-300">• Firmware failed to call boot_confirm()</div>
        <div class="text-amber-400 font-bold">[HARDWARE WATCHDOG EXPIRED] Hardware reset triggered!</div>
        <div class="text-emerald-400 font-bold">[SAFE RECOVERY] Bootloader reverted boot pointer back to Bank A (v1.0.0)! Zero bricking.</div>
      `;
    }
  }
}

// Module 7: Canary Sim
function runCanarySimulation() {
  const failRate = parseFloat(document.getElementById('canary-fail-rate')?.value || 0.08);
  const narrative = document.getElementById('canary-narrative');

  const s1 = document.getElementById('canary-status-1');
  const s2 = document.getElementById('canary-status-2');
  const s3 = document.getElementById('canary-status-3');
  const s4 = document.getElementById('canary-status-4');

  if (s1) s1.innerText = "Deploying...";

  setTimeout(() => {
    if (failRate > 0.01) {
      if (s1) {
        s1.className = "text-[11px] text-rose-400 font-bold block";
        s1.innerText = `TRIPPED (${(failRate*100).toFixed(1)}% Errors)`;
      }
      if (s2) s2.innerText = "Aborted (Halted)";
      if (s3) s3.innerText = "Aborted (Halted)";
      if (s4) s4.innerText = "Aborted (Halted)";

      if (narrative) {
        narrative.innerHTML = `
          <strong class="text-rose-400">🚨 AUTOMATED CIRCUIT BREAKER TRIPPED IN WAVE 1!</strong><br/>
          • Prometheus detected error rate of <strong>${(failRate*100).toFixed(1)}%</strong> on 100 canary devices (exceeded 0.5% threshold).<br/>
          • ArgoCD immediately halted rollout. Waves 2, 3, and 4 were <strong>NEVER DEPLOYED</strong>.<br/>
          • Automated rollback executed: 100 canaries reverted to v2.0 in 45 seconds.<br/>
          • <strong>9,900 devices saved from disruption</strong> (99.0% blast radius reduction!).
        `;
      }
    } else {
      if (s1) { s1.className = "text-[11px] text-emerald-400 font-bold block"; s1.innerText = "Passed (100% OK)"; }
      if (s2) { s2.className = "text-[11px] text-emerald-400 font-bold block"; s2.innerText = "Passed (100% OK)"; }
      if (s3) { s3.className = "text-[11px] text-emerald-400 font-bold block"; s3.innerText = "Passed (100% OK)"; }
      if (s4) { s4.className = "text-[11px] text-emerald-400 font-bold block"; s4.innerText = "Passed (100% OK)"; }

      if (narrative) {
        narrative.innerHTML = `
          <strong class="text-emerald-400">🎉 SUCCESSFUL FLEET-WIDE CANARY ROLLOUT!</strong><br/>
          • Wave 1 (100 nodes), Wave 2 (500 nodes), Wave 3 (2,500 nodes), and Wave 4 (6,900 nodes) completed cleanly.<br/>
          • Total Fleet: 10,000 devices successfully running new container image with zero downtime.
        `;
      }
    }
  }, 600);
}

// Module 8: Federated Learning Sim
let flRound = 1;
function updateFlSim() {
  const r = parseInt(document.getElementById('fl-rounds')?.value || 5);
  const rEl = document.getElementById('fl-val-rounds');
  if (rEl) rEl.innerText = `${r} Rounds`;
}

function runFlTraining() {
  flRound++;
  const loss = Math.max(0.12, 0.6842 * Math.exp(-0.25 * flRound)).toFixed(4);
  const acc = Math.min(96.8, 76.4 + (flRound * 3.8)).toFixed(1);

  const lossEl = document.getElementById('fl-out-loss');
  if (lossEl) lossEl.innerText = loss;
  const accEl = document.getElementById('fl-out-acc');
  if (accEl) accEl.innerText = `${acc}%`;

  const narrative = document.getElementById('fl-narrative');
  if (narrative) {
    narrative.innerHTML = `
      <strong>Communication Round ${flRound} Completed:</strong><br/>
      • 5 Edge Plants (Berlin: 5k samples, Austin: 12k, Tokyo: 3k, Munich: 8k, London: 4k) trained locally for 2 epochs.<br/>
      • Uploaded 3 weight deltas per node to central parameter server.<br/>
      • FedAvg aggregated global weights: <strong>θ = ∑ (n_k / 32,000) × θ_k</strong>.<br/>
      • Global model loss converged from 0.6842 down to <strong>${loss}</strong> with accuracy reaching <strong>${acc}%</strong>.<br/>
      • 100% compliance with GDPR and industrial IP security.
    `;
  }
}

// Module 9: Power Sim
function updatePowerSim() {
  const txMs = parseInt(document.getElementById('pwr-tx')?.value || 100);
  const sleepSec = parseInt(document.getElementById('pwr-sleep')?.value || 600);
  const solarMw = parseFloat(document.getElementById('pwr-solar')?.value || 0);

  const txEl = document.getElementById('pwr-val-tx');
  if (txEl) txEl.innerText = `${txMs} ms`;
  const sleepEl = document.getElementById('pwr-val-sleep');
  if (sleepEl) sleepEl.innerText = `${sleepSec}s (${Math.round(sleepSec/60)} min)`;
  const solarEl = document.getElementById('pwr-val-solar');
  if (solarEl) solarEl.innerText = `${solarMw.toFixed(1)} mW`;

  const tActive = txMs / 1000.0;
  const tTotal = tActive + sleepSec;
  const duty = tActive / tTotal;

  const iActive = 80.0; // 80 mA active
  const iSleep = 0.005; // 5 µA sleep
  let iAvg = (iActive * duty) + (iSleep * (1.0 - duty));

  // Subtract solar harvesting
  const solarCurrentMa = (solarMw / 3.3); // P = V * I -> I = P / 3.3V
  iAvg = Math.max(0.0001, iAvg - (solarCurrentMa * 0.25)); // assume 6h sun/day

  const batteryCapMah = 2400 * 0.85; // 2040 mAh usable
  const hours = batteryCapMah / iAvg;
  const years = hours / 8760.0;

  const iavgEl = document.getElementById('pwr-out-iavg');
  if (iavgEl) iavgEl.innerText = `${iAvg.toFixed(3)} mA`;
  const dutyEl = document.getElementById('pwr-out-duty');
  if (dutyEl) dutyEl.innerText = `${(duty * 100).toFixed(3)}%`;
  const lifeEl = document.getElementById('pwr-out-life');
  if (lifeEl) {
    if (solarMw >= 2.0 && years > 20) {
      lifeEl.innerText = "PERPETUAL (∞)";
    } else {
      lifeEl.innerText = `${years.toFixed(1)} Years`;
    }
  }

  const verdict = document.getElementById('pwr-verdict');
  if (verdict) {
    verdict.innerHTML = `
      <strong>Power Architecture Assessment:</strong><br/>
      • Duty cycle of <strong>${(duty*100).toFixed(3)}%</strong> keeps average current down to <strong>${iAvg.toFixed(3)} mA</strong>.<br/>
      ${solarMw > 0 ? `• Solar harvesting provides <strong>+${solarMw.toFixed(1)} mW</strong>, replenishing supercapacitors during daylight.<br/>` : ''}
      • Expected field maintenance interval: <strong>${solarMw >= 2.0 && years > 20 ? 'Perpetual (Exceeds hardware silicon lifespan)' : `${years.toFixed(1)} years on a single Li-SOCl2 cell`}</strong>.
    `;
  }
}

// Utilities
function setLabMode(mode) {
  currentLabMode = mode;
  const m = MODULES_DATA.find(x => x.id === currentModuleId);
  renderLabTab(m, document.getElementById('tab-content'));
}

function copyToClipboard(text) {
  navigator.clipboard.writeText(text).then(() => {
    const toast = document.getElementById('toast');
    if (toast) {
      toast.classList.remove('opacity-0');
      setTimeout(() => toast.classList.add('opacity-0'), 2200);
    }
  });
}

window.addEventListener('DOMContentLoaded', initApp);
