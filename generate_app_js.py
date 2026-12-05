#!/usr/bin/env python3
"""
Master data generator for IoT Solutions Teacher Companion WebApp.
Constructs app.js with full curriculum data, simulations, and lab guides.
"""

import os
import json

TARGET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.js")

# Let's write the JavaScript file with modular sections
with open(TARGET, "w", encoding="utf-8") as f:
    f.write("""// IoT Solutions Master Companion - Core Application & Simulation Engine
// Built for Advanced-to-Expert cohorts (25 trainees)

let currentModuleId = 0;
let currentTab = 'intuition';
let currentLabMode = 'virtual'; // 'virtual' or 'physical'
let completedModules = new Set([0]); // Default 1 completed

// --- CURRICULUM MODULE DATA ---
const MODULES_DATA = [
  {
    id: 0,
    title: "Foundational Recap & Conceptual Ramp-Up",
    duration: "2 Hours (Bridge / Baseline Alignment)",
    objective: "Bridge the gap between pure software and hardware physics: scaffold from physical transducers, analog voltages, and ADC quantization up through serial buses (UART/I2C/SPI/RS-485) and protocol differences (HTTP vs MQTT) to enterprise streaming architectures.",
    badge: "Foundations & Primer",
    intuition: {
      tension: "Why is IoT fundamentally different from web, mobile, or cloud software engineering? In cloud engineering, you take the physical world for granted: your server has infinite AC power, gigabit fiber, and virtually unlimited RAM. In IoT, software interfaces directly with the messy, continuous physical universe: fluctuating temperatures, thermal noise, 2KB microcontroller RAM, noisy electrical factory interference, and batteries that cannot be replaced for 10 years.",
      mentalModel: "The 6-Step Journey of a Physical Bit: Think of an IoT solution as a continuous physical signal that gets progressively compressed, packetized, and abstracted: (1) Physical Universe (Heat, Vibration, Pressure) -> (2) Transducer (Converts to 0-3.3V analog continuous voltage) -> (3) Microcontroller ADC (Quantizes voltage into binary integers) -> (4) Local Bus Wires (GPIO, I2C, SPI, or RS-485 differential signals) -> (5) Radio Wave Modulation (Wi-Fi, BLE, LoRa CSS chirps, or Cellular QAM) -> (6) Distributed Cloud Pipeline (MQTT Broker, Stream Buffer, Time-Series TSDB, Grafana Pixel).",
      scaffolding: [
        { step: "Level 1: Transducers & ADC Quantization", text: "Understand Ohm's law and thermistors: continuous heat produces continuous voltage. Microcontroller ADCs chop continuous voltage into 2^N discrete steps (8-bit = 256, 10-bit = 1024, 12-bit = 4096). Every step introduces quantization error." },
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
      hook: "\\\"Good morning everyone, welcome to the IoT Solutions Master Program. Before we touch Kafka partitions, cryptographic X.509 certificates, or 5G network slicing today, look at this tiny 8-pin chip on the desk. It has no keyboard, no monitor, no operating system, and only 2,048 bytes of RAM. If you breathe on it, its voltage changes by 4 millivolts. How does that 4-millivolt twitch travel 5,000 miles to become an emergency alarm on a cloud dashboard in Frankfurt? Today, we demystify the entire journey from the simplest physical atom to the cloud pixel.\\\"",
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
  {
    id: 1,
    title: "Foundations & Ecosystem Overview",
    duration: "4 Hours (40% Lecture / 60% Active)",
    objective: "Deconstruct multi-tier IoT architectures, reference frameworks (ITU-T, ISO/IEC, oneM2M, TM Forum ODA), and establish financial TCO modeling to prevent fleet economics failure.",
    badge: "Architecture & Economics",
    intuition: {
      tension: "Why does 74% of enterprise IoT initiatives fail at the Proof-of-Concept (PoC) stage? Not because the firmware crashed or the radio didn't link, but because engineers design for technical feasibility instead of multi-tier stakeholder economics. When you scale from 10 bench prototypes to 50,000 field units, a $1.20/month cellular SIM or a 20-byte JSON bloat transforms into a multi-million-dollar operational cash drain.",
      mentalModel: "The Restaurant Kitchen vs The Vending Machine Fleet: In web engineering, your server has infinite wall power and gigabit fiber; if a database query is slow, you throw compute at it. In IoT, your edge device is an unmanned vending machine stranded in a basement running on an AA battery with 2G roaming. Every single transmitted byte and clock cycle consumes physical chemical energy and cellular balance.",
      scaffolding: [
        { step: "Step 1: Reference Frameworks Mapping", text: "Map abstract reference models: ITU-T Y.2060 (Device, Network, Service/App Support, Application), ISO/IEC 30141 (Trustworthiness, Physical/Digital domains), oneM2M (Common Service Entities CSE), and TM Forum ODA (Open Digital Architecture for telco OSS/BSS integration)." },
        { step: "Step 2: Multi-Tier Stakeholder Value Chain", text: "Trace data flow from Sensor Silicon -> Module OEM -> Connectivity Provider (MVNO/eSIM) -> Device Management Platform -> Ingestion Pipeline -> Enterprise ERP/Billing." },
        { step: "Step 3: CapEx vs. OpEx Tradeoff", text: "Evaluate Private LPWAN (High Gateway CapEx, zero recurring SIM OpEx) vs. Public Cellular NB-IoT/LTE-M (Zero gateway CapEx, perpetual monthly SIM OpEx)." }
      ],
      standards: [
        { name: "ITU-T Y.2060", role: "Global telecommunication union baseline: 4-layer taxonomy (Device, Network, Service/Application Support, Application)." },
        { name: "ISO/IEC 30141", role: "International IoT reference architecture focusing on System Trustworthiness (Safety, Security, Privacy, Resilience)." },
        { name: "oneM2M", role: "Standardized M2M service layer (CSEs) decoupling underlying radio transport from application logic." },
        { name: "TM Forum ODA", role: "Telco Open Digital Architecture standardizing API-first charging, mediation, and zero-touch service orchestration." }
      ]
    },
    stageScript: {
      hook: "\\"Good morning engineers. Before we touch a single line of C or Docker Compose today, answer me this: You have deployed 50,000 smart water meters across the municipality. They work flawlessly on day 1. On day 30, your CFO barges into your office holding a $180,000 telecom invoice instead of the expected $5,000. What single architectural mistake did you make?\\"",
      analogy: "The 'Water Leak in the Cloud': Imagine leaving a garden hose running in your backyard. If water costs $0.001 per gallon, you don't notice it for an hour. But run 50,000 hoses transmitting verbose JSON headers with timestamp strings every 10 seconds over commercial LTE roaming, and your bandwidth bill will bankrupt the venture before your first product warranty expires.",
      trap: "The 'PoC-to-Production Amnesia': Novice engineers test on unlimited university Wi-Fi or developer cellular SIMs with flat-rate developer quotas. They benchmark JSON payloads over HTTP POST and calculate success. In production over cellular NB-IoT, telecom carriers bill per kilobyte block with minimum session rounding. An unoptimized 300-byte JSON payload billed in 1KB increments 2,880 times a day costs 3.4x more than the hardware bill-of-materials over 5 years.",
      predictQuestions: [
        {
          q: "Predict: A sensor sends 100 bytes every 10 seconds over cellular NB-IoT. A colleague suggests sending every 60 seconds with 600 bytes batched. Will the battery life improve or degrade?",
          answer: "Improve dramatically (by ~500%). The radio modem takes 300mA during modem wake-up, cell search, RRC connection establishment, and PSM entry. Transmitting 6x less frequently cuts radio power cycling overhead by over 80%, despite the slightly longer transmit duration."
        },
        {
          q: "Predict: Why do telecom operators prefer oneM2M or TM Forum ODA interfaces over custom proprietary MQTT topics for smart city tenders?",
          answer: "Carrier billing, mediation, SLA enforcement, and multi-vendor interop. TM Forum ODA enables automated BSS/OSS billing rating and zero-touch provisioning across disparate device manufacturers without rewriting backend microservices."
        }
      ]
    },
    simComponent: "simModule1",
    caseStudy: {
      title: "Municipal Smart Water Grid (2.4M Smart Meters)",
      context: "A national utility deployed 2,400,000 battery-operated ultrasonic water meters across 14 cities with a mandatory 15-year operational lifespan without battery replacement.",
      architecture: "Ultrasonic flow sensor -> STM32L4 Ultra-Low-Power MCU -> Private LoRaWAN 868MHz + Fallback NB-IoT (eSIM) -> Dual Gateway Base Stations -> TM Forum ODA Billing Integration.",
      failureMode: "During the pilot, a software defect caused 40,000 meters to retry failed uplinks every 15 seconds instead of exponential backoff with jitter when a local cell tower rebooted. This caused severe battery drain (18 months battery capacity lost in 48 hours) and an uplink collision storm that knocked down 3 neighboring cell sectors.",
      mitigation: "Implemented TR-069/LwM2M retry backoff policies with randomized jitter, dynamic spreading factor regulation (ADR), and batched daily delta-compressed payloads."
    },
    lab: {
      title: "Lab 1: Fleet TCO & Bandwidth ROI Simulator",
      virtualSummary: "Deploy a fleet modeling simulator in Python to calculate 5-year CapEx/OpEx breakeven curves across Cellular NB-IoT, Private LoRaWAN, and Satellite NTN.",
      physicalSummary: "Set up power consumption profiling on ESP32 / Raspberry Pi using a digital multimeter or USB power meter to measure active TX current vs deep sleep current.",
      commands: "python3 labs/serialization_benchmark.py",
      codeSnippet: `# Python Fleet TCO Calculator Example
def calculate_iot_tco(devices, msg_bytes, interval_sec, sim_monthly_fee, gateway_cost, gw_coverage_devices):
    daily_msgs = 86400 / interval_sec
    monthly_mb_per_device = (daily_msgs * msg_bytes * 30) / (1024 * 1024)
    # 5-Year Cellular Cost
    cellular_5yr = (devices * sim_monthly_fee * 60)
    # 5-Year LoRaWAN Cost (Gateway CapEx + Maintenance)
    gateways_needed = (devices / gw_coverage_devices)
    lora_5yr = (gateways_needed * gateway_cost) + (gateways_needed * 50 * 5)
    return {"cellular_cost": cellular_5yr, "lora_cost": lora_5yr}
print(calculate_iot_tco(devices=50000, msg_bytes=250, interval_sec=60, sim_monthly_fee=0.85, gateway_cost=1200, gw_coverage_devices=2000))`
    }
  },
  {
    id: 2,
    title: "Architecture, Edge Computing & Frameworks",
    duration: "5 Hours (30% Lecture / 70% Hands-On)",
    objective: "Master the 3 core layers (Perception, Network, Application), firmware constraints (FreeRTOS vs Embedded Linux), protocol translation (Modbus-to-MQTT), and edge deadband filtering.",
    badge: "Edge & Embedded",
    intuition: {
      tension: "Industrial machines speak ancient, deterministic, unencrypted protocols over RS-485 serial buses (Modbus RTU from 1979). Cloud platforms speak JSON over encrypted TCP (MQTT/TLS). You cannot run a TLS 1.3 stack on an 8-bit PLC with 2KB of RAM, and you cannot let an unstable 4G backhaul pause a high-speed stamping press.",
      mentalModel: "The Bilingual Translator at the Border: The Edge Gateway sits between the harsh, real-time physical realm (microsecond timing, cyclic polling) and the asynchronous, elastic cloud realm. It buffers, filters out noise, translates industrial dialects into modern telemetry, and ensures the plant continues operating when the internet goes dark.",
      scaffolding: [
        { step: "Step 1: Perception vs Application Layer Split", text: "Contrast RTOS (FreeRTOS/Zephyr: deterministic microsecond interrupt latencies, static memory allocation) with Embedded Linux (Yocto/Buildroot: preemptive multitasking, multi-megabyte footprint, containerization)." },
        { step: "Step 2: Industrial Protocol Translation", text: "Map Modbus 16-bit Holding Registers (Function Codes 03/04) to structured JSON/Protobuf MQTT topics with engineering unit conversions." },
        { step: "Step 3: Edge Buffering & Deadband Filtering", text: "Implement relative and absolute deadbands to filter 80-90% of steady-state sensor noise, and configure SQLite WAL ring buffers for store-and-forward resilience." }
      ],
      standards: [
        { name: "Modbus RTU / TCP", role: "De-facto industrial serial protocol; 16-bit register addressing, CRC-16 error checking, Master-Slave topology." },
        { name: "OPC UA (IEC 62541)", role: "Open Platform Communications Unified Architecture for semantic object modeling, complex types, and built-in secure sessions." },
        { name: "POSIX / RT-Preempt", role: "Real-time patch for Linux kernel enabling bounded latency scheduling for edge gateways." }
      ]
    },
    stageScript: {
      hook: "\\"Look at your laptop right now. It has 16GB of RAM and 8 CPU cores. The industrial gateway controlling an offshore turbine's yaw motor has a 400MHz Cortex-A7 with 128MB of RAM. If you write an edge service in Python that leaks 10 megabytes of memory an hour, how many days until the turbine catches fire?\\"",
      analogy: "The 'Deadband Bouncer': Imagine a security guard at a VIP club whose job is to shout every second whether anyone entered. If no one entered, he shouts '0' every second. That's a naive sensor. A 'deadband' bouncer stays silent until someone actually enters, or until 5 minutes pass (heartbeat). He preserves his voice and your sanity.",
      trap: "The 'Polling in Cloud' Anti-Pattern: Trainees often write cloud lambda functions that query industrial gateways over cellular for register values on demand. This fails catastrophically when 100 gateways drop offline, causing connection pool exhaustion, timeout cascades, and sky-high cellular polling charges. Always use Edge-Initiated Push with local buffering.",
      predictQuestions: [
        {
          q: "Predict: A temperature sensor oscillates between 20.01°C and 20.03°C due to 12-bit ADC thermal noise. What happens if you send every reading to InfluxDB over cellular?",
          answer: "You saturate the cellular link, waste battery, and fill the time-series database with meaningless quantization noise. A 0.2°C deadband eliminates 98% of transmissions with zero loss of physical process insight."
        },
        {
          q: "Predict: Why must an edge gateway use Write-Ahead Logging (WAL) in its local SQLite buffer instead of standard journal mode?",
          answer: "Power loss resilience and concurrent read/write performance. Standard rollback journal locks the database during disk writes; a sudden plant power cut during a transaction causes database corruption. SQLite WAL guarantees atomic, non-blocking writes."
        }
      ]
    },
    simComponent: "simModule2",
    caseStudy: {
      title: "Chemical Refinery Distributed Pump Monitoring",
      context: "A petrochemical processing plant with 320 centrifugal pumps equipped with vibration, bearing temperature, and suction pressure transmitters linked via RS-485 Modbus RTU loops.",
      architecture: "Pumps -> RS-485 2-wire bus -> Moxa UC-8100 ARM Gateway (Debian Embedded + Python Edge Daemon) -> Edge Deadband Filter -> Local SQLite Spool -> TLS 1.3 MQTT Uplink -> Central AWS IoT Core.",
      failureMode: "During an Ethernet switch failure on the plant floor, 32 gateways attempted to write sensor telemetry to raw JSON files in RAM (/tmp). Within 4 hours, RAM was exhausted, the Linux kernel Out-Of-Memory (OOM) killer killed the edge gateway daemon, and 12 hours of pump vibration data preceding a critical seal failure was lost forever.",
      mitigation: "Deployed an on-disk ring buffer with strict size capping (500MB max) using SQLite WAL mode, guaranteed FIFO eviction, and deadband filtering that reduced nominal data generation by 88%."
    },
    lab: {
      title: "Lab 2: Edge Deadband Filter & Store-and-Forward Gateway",
      virtualSummary: "Execute our Python edge gateway simulator (`edge_deadband_gateway.py`). Inject synthetic Modbus RTU telemetry, simulate backhaul network link cuts, observe local SQLite queueing, and watch the automatic burst flush upon link restoration.",
      physicalSummary: "Connect an ESP32 or Raspberry Pi to an I2C sensor (e.g. BME280 / MPU6050) or RS-485 USB dongle. Run the filtering daemon, disconnect the Ethernet/Wi-Fi cable, and observe local persistent buffering.",
      commands: "python3 labs/edge_deadband_gateway.py",
      codeSnippet: `# Deadband & Store-and-Forward Core Logic
def evaluate_reading(current_val, last_sent_val, threshold=0.8):
    if last_sent_val is None or abs(current_val - last_sent_val) >= threshold:
        return True # Trigger Uplink
    return False # Suppress Noise`
    }
  },
  {
    id: 3,
    title: "Connectivity, Networking & Protocols",
    duration: "6 Hours (35% Lecture / 65% Hands-On)",
    objective: "Deep-dive into LPWAN (LoRaWAN Classes/SF, NB-IoT PSM/eDRX, 5G mMTC/URLLC), compare MQTT v3.1.1 vs v5.0, CoAP, AMQP, DDS, and benchmark JSON vs CBOR vs Protobuf serialization under TLS/DTLS.",
    badge: "Telecom & Protocols",
    intuition: {
      tension: "The laws of physics are uncompromising: you cannot simultaneously achieve infinite range, infinite bandwidth, and zero power consumption. Every networking choice is a brutal compromise. If you want 10km range on a coin cell, you must accept 50 bytes per hour. If you want 1 millisecond URLLC latency for robotic safety, you need continuous high-power radio synchronization.",
      mentalModel: "The Courier vs The Postcard vs The Radio Broadcaster: HTTP is a courier who knocks on your door, hands you an envelope inside three nested boxes, asks for your signature, and leaves. CoAP is a quick postcard tossed through your mail slot. MQTT is a town crier with a bulletin board: anyone interested in 'temperature' checks the board without ever speaking to the courier directly.",
      scaffolding: [
        { step: "Step 1: LPWAN vs Cellular Tradeoffs", text: "Deconstruct LoRaWAN Chirp Spread Spectrum (CSS), Spreading Factors (SF7 = fast & short range vs SF12 = slow, 20x longer Time-on-Air, long range), and regional 1% duty cycle laws. Contrast with NB-IoT Power Saving Mode (PSM) and eDRX paging windows." },
        { step: "Step 2: Protocol Mechanics Deep Dive", text: "Contrast MQTT (TCP, broker-centric, QoS 0/1/2, retain, keep-alive) with CoAP (UDP, RFC 7252, RESTful verbs, Observe RFC 7641, Blockwise transfer RFC 7959) and DDS (Peer-to-peer RTPS for defense/automotive)." },
        { step: "Step 3: Wire Serialization & Cryptographic Overhead", text: "Analyze the byte-level representation of JSON (text, repeating keys) vs CBOR (binary JSON, RFC 8949) vs Protocol Buffers (compiled binary tags, varints). Add TLS 1.3 vs DTLS handshake overhead (3KB-6KB X.509 certificate exchange)." }
      ],
      standards: [
        { name: "MQTT v5.0 (OASIS)", role: "Introduces User Properties, Reason Codes, Session Expiry, Topic Aliases, and Shared Subscriptions." },
        { name: "CoAP (RFC 7252 / 7641)", role: "Constrained Application Protocol; 4-byte compact binary header, UDP transport, async Observe notifications." },
        { name: "3GPP Rel-15/16/17", role: "Defines 5G mMTC (massive machine-type) and URLLC (ultra-reliable low latency communications <1ms)." }
      ]
    },
    stageScript: {
      hook: "\\"Question for the room: An engineer configures 10,000 smart streetlights to report telemetry every 5 seconds using MQTT QoS 2 ('Exactly Once'). What happens when the cellular tower experiences 10% packet drop due to heavy rain?\\"",
      analogy: "The 'QoS 2 Four-Way Handshake Trap': QoS 0 is 'fire and forget'. QoS 1 is 'keep shouting until they acknowledge'. QoS 2 is a bureaucratic contract: PUBLISH -> PUBREC -> PUBREL -> PUBCOMP. Under 10% packet drop, QoS 2 enters recursive retry loops, multiplying radio traffic by 400% and completely collapsing the gateway's TCP transmission window.",
      trap: "The 'TCP Keepalive vs Cellular NAT Timeout' Blunder: On Wi-Fi, a TCP connection can stay idle for hours. On mobile cellular carrier networks, Carrier-Grade NAT (CGNAT) firewalls aggressively terminate idle TCP mapping states after 60 to 120 seconds. If your MQTT client sets keepalive to 300 seconds, the device will believe it's connected while the broker has already silently dropped the socket!",
      predictQuestions: [
        {
          q: "Predict: Why does increasing LoRaWAN Spreading Factor from SF7 to SF12 multiply packet Time-on-Air (ToA) by approximately 20 times?",
          answer: "Each increment in Spreading Factor halves the chirp sweep rate (doubles the duration per symbol). SF12 spreads the signal across 4096 chips per symbol, granting extreme sensitivity (-137 dBm) at the cost of massive transmission duration and battery drain."
        },
        {
          q: "Predict: If your sensor payload has 12 fields, why does Protocol Buffers (Protobuf) reduce payload size by 87% compared to standard JSON?",
          answer: "JSON repeats string field names ('temperature', 'timestamp') in plain ASCII text for every single packet. Protobuf strips all string keys entirely, replacing them with 1-byte field tag numbers and compact binary integer varints."
        }
      ]
    },
    simComponent: "simModule3",
    caseStudy: {
      title: "Connected Electric Fleet Telematics (50,000 Commercial Vans)",
      context: "An electric delivery logistics fleet transmitting battery pack state-of-charge, motor inverter temperatures, GPS vectors, and accelerometer telemetry over 4G LTE-M.",
      architecture: "Vehicle CAN-bus -> Teltonika FMB Telematics Unit -> MQTT v5.0 client -> Cellular TLS 1.3 Tunnel -> EMQX Enterprise Cluster -> Apache Kafka -> Real-time Dispatch Analytics.",
      failureMode: "The OEM initially deployed with standard unminified JSON payloads reporting at 1 Hz. When the fleet scaled from 200 pilot vehicles to 50,000 active delivery vans across Europe, the monthly cellular roaming data bill skyrocketed to $275,000/month, triggering an emergency architectural review.",
      mitigation: "Migrated from JSON to compiled Protocol Buffers schemas, implemented MQTT v5.0 Topic Aliases (reducing 40-byte topic strings to 2-byte integer IDs), and tuned TCP keep-alives to 55 seconds to match carrier CGNAT timers. Cut monthly fleet data consumption from 1,260 GB to 160 GB, saving $2.4M over 4 years."
    },
    lab: {
      title: "Lab 3: Serialization Benchmark & LoRaWAN Time-on-Air Calculation",
      virtualSummary: "Execute `labs/serialization_benchmark.py` to compare exact wire-level byte footprints of JSON, minified JSON, CBOR, and Protocol Buffers. Review the financial ROI table.",
      physicalSummary: "Flash an ESP32 or Raspberry Pi with Python/C++ code sending telemetry via MQTT. Capture packets on Wi-Fi/Ethernet interface using Wireshark to inspect raw MQTT CONNECT, PUBLISH, and TLS Handshake headers.",
      commands: "python3 labs/serialization_benchmark.py",
      codeSnippet: `// Protobuf Schema Definition (telemetry.proto)
syntax = "proto3";
package industrial.iot;

message TelemetryPacket {
  uint32 device_id = 1;
  uint64 timestamp_ms = 2;
  float temperature_c = 3;
  float vibration_rms = 4;
  uint32 rpm = 5;
  float pressure_kpa = 6;
  bool alarm_status = 7;
}`
    }
  },
  {
    id: 4,
    title: "Platforms, Data Management & Integration",
    duration: "5 Hours (30% Lecture / 70% Hands-On)",
    objective: "Design scalable multi-tenant platform tiers: Device Management, Ingestion Brokers (EMQX clustering), Streaming Pipelines (Apache Kafka partitions, backpressure), Rules Engines, and REST/WebSocket/GraphQL APIs.",
    badge: "Cloud & Streaming",
    intuition: {
      tension: "What happens when 500,000 smart meters simultaneously reconnect at 08:00 AM after a grid restoration event and each send an uplink within 2 seconds? If your ingestion architecture uses synchronous HTTP REST endpoints backed by a relational database, your database connection pool explodes, HTTP 504 timeouts cascade, and the entire platform collapses.",
      mentalModel: "The Flood Control Reservoir: An enterprise IoT platform is a hydraulic civil engineering system. Devices are torrential rainstorms. An MQTT Broker (EMQX) is the storm drain catchment basin. Apache Kafka is the massive flood control reservoir holding millions of gallons of water. Your analytics microservices and databases are the municipal water treatment pipes drinking calmly from the reservoir at their own controlled pace.",
      scaffolding: [
        { step: "Step 1: Platform Core Layers Breakdown", text: "Deconstruct the 4 core tiers: Device Management & Digital Shadow (LwM2M/ThingsBoard), Connectivity Ingestion (EMQX Mria cluster), Stream Ingestion (Kafka partitioned commit logs), and Application Enablement (GraphQL/REST APIs)." },
        { step: "Step 2: Message Brokers vs Streaming Platforms", text: "Distinguish MQTT Brokers (transient pub/sub, millions of concurrent persistent sockets, wildcards) from Apache Kafka (durable append-only distributed commit log, partitioned ordering, replayable offsets)." },
        { step: "Step 3: High-Throughput Partitioning & Consumer Lag", text: "Master Kafka partition assignment by device key hash, consumer group rebalancing, and handling downstream backpressure." }
      ],
      standards: [
        { name: "Apache Kafka Protocol", role: "Distributed, horizontally scalable commit log providing partitioned sequential ordering and offset commits." },
        { name: "EMQX Mria Architecture", role: "Erlang/OTP distributed actor model separating Core nodes (database) from Replicant nodes (stateless connection termination)." },
        { name: "NGSI-LD (ETSI / FIWARE)", role: "Standardized information model and context broker API based on linked data JSON-LD." }
      ]
    },
    stageScript: {
      hook: "\\"Trainees, you have a 12-core server running an MQTT broker. You expect 100,000 connected devices sending 10,000 messages per second. A senior engineer says: 'Let's just write an MQTT plugin that inserts each message directly into PostgreSQL.' What do you tell them?\\"",
      analogy: "The 'Water Drop vs The Dam': Inserting row-by-row into a relational database for high-throughput IoT telemetry is like using a separate forklift to carry a single brick into a construction site. You need a streaming buffer (Kafka) to batch 5,000 bricks onto a flatbed truck before offloading to storage.",
      trap: "The 'Kafka Partition Ordering Trap': Trainees often think Kafka guarantees global message ordering. In reality, Kafka ONLY guarantees strict ordering WITHIN A SINGLE PARTITION. If you partition randomly or by round-robin, telemetry packets from Device_001 will arrive out of order across consumer workers. You must ALWAYS use `device_id` as the Kafka message partition key!",
      predictQuestions: [
        {
          q: "Predict: You have 10 Kafka partitions on the `telemetry_raw` topic. You deploy a consumer group with 15 worker pods. How many worker pods will actively consume messages?",
          answer: "Exactly 10 pods. 5 pods will sit completely idle! In Kafka, a single partition can only be assigned to one consumer within the same consumer group at any given time. To utilize 15 workers, you must increase partition count to 15 or more."
        },
        {
          q: "Predict: Why does EMQX use Erlang/OTP actors to maintain 10+ million concurrent MQTT connections whereas Node.js or Python struggles past 50,000?",
          answer: "Erlang lightweight processes consume ~2KB of memory each and run on a preemptive BEAM virtual machine scheduler, avoiding OS thread context switching overhead and GIL bottlenecks."
        }
      ]
    },
    simComponent: "simModule4",
    caseStudy: {
      title: "Smart Airport Baggage & Asset Tracking (120,000 BLE/UWB Beacons)",
      context: "International hub airport tracking 120,000 ground support equipment, baggage carts, and staff tags reporting location coordinates every 500ms via 2,500 edge gateways.",
      architecture: "Asset Beacons -> BLE Gateway -> MQTT TLS -> 3-Node EMQX Cluster -> Kafka Ingestion Topic (32 Partitions) -> Apache Flink Stream Processor -> Redis GeoSpatial Cache -> Operations Dashboard.",
      failureMode: "During peak morning arrivals, a gateway burst generated 65,000 events/sec. The backend team used a single Kafka consumer worker group with 4 partitions, resulting in a 45-minute consumer lag accumulation and baggage dispatchers seeing stale phantom locations.",
      mitigation: "Scaled Kafka topic to 32 partitions keyed on `terminal_zone_id`, deployed 32 auto-scaling consumer worker containers, and configured InfluxDB batching (5,000 points/write)."
    },
    lab: {
      title: "Lab 4: High-Throughput Ingestion Stack (EMQX + Kafka + ThingsBoard)",
      virtualSummary: "Deploy the complete multi-container Docker Compose stack (`labs/docker-compose.yml`). Spin up EMQX v5 and Apache Kafka KRaft mode. Run a Python load generator pumping 1,000 synthetic sensor msgs/sec and monitor broker connection graphs.",
      physicalSummary: "Configure an edge gateway or PC to publish multi-topic telemetry (`plants/eu-central/line1/sensor42/state`) to the local EMQX broker on port 1883.",
      commands: "docker-compose -f labs/docker-compose.yml up -d emqx kafka",
      codeSnippet: `# Python High-Throughput MQTT Ingestion Producer
import paho.mqtt.client as mqtt
import time, json, random

client = mqtt.Client(client_id="gateway_injector_01")
client.connect("localhost", 1883, 60)

for i in range(500):
    payload = {
        "device_id": f"dev_{i%20:03d}",
        "ts": time.time(),
        "temperature": round(20 + random.uniform(-2, 8), 2),
        "pressure": round(101.3 + random.uniform(-1, 1), 3)
    }
    client.publish(f"telemetry/{payload['device_id']}/data", json.dumps(payload), qos=1)
print("Pushed 500 messages to EMQX!")`
    }
  },
  {
    id: 5,
    title: "Analytics, Intelligence & Visualization",
    duration: "5 Hours (30% Lecture / 70% Hands-On)",
    objective: "Master time-series storage engines (InfluxDB TSM, TimescaleDB hypertables vs Cassandra), streaming window semantics (tumbling, sliding, session in Flink/Spark), and deploy Edge AI (TinyML INT8 quantization, Remaining Useful Life RUL).",
    badge: "Analytics & Edge AI",
    intuition: {
      tension: "Relational B-Tree indexes fall off a performance cliff when ingesting 100,000 timestamped sensor writes per second. Conversely, streaming millions of raw audio or vibration samples to the cloud for AI inference costs thousands in bandwidth and induces 200ms latency when a manufacturing tool needs emergency shutdown in 5ms.",
      mentalModel: "The Sifter vs The Brain at the Finger: You don't send every raw neural impulse from your finger to your brain before pulling your hand off a burning stove; your spinal reflex arc acts immediately. Edge AI (TinyML) is the spinal cord: it executes a tiny 50KB quantized neural net directly on the Cortex-M4 microcontroller in 4 milliseconds to detect bearing seizure.",
      scaffolding: [
        { step: "Step 1: Time-Series Storage Architecture", text: "Analyze InfluxDB Time-Structured Merge (TSM) Tree & Gorilla delta-of-delta timestamp and XOR float compression vs TimescaleDB automatic PostgreSQL hypertable chunking." },
        { step: "Step 2: Stream Processing Window Semantics", text: "Differentiate Tumbling Windows (non-overlapping fixed periods), Sliding Windows (overlapping moving averages), and Session Windows (inactivity gaps) in Apache Flink and Kafka Streams." },
        { step: "Step 3: Edge AI & TinyML Quantization", text: "Convert 32-bit floating point weights (FP32) to 8-bit integers (INT8) using Post-Training Quantization (PTQ) to reduce model size by 75% and run on microcontrollers without an FPU." }
      ],
      standards: [
        { name: "Gorilla Compression (Facebook/InfluxDB)", role: "Bit-level delta-of-delta timestamp and IEEE-754 XOR floating point compression achieving >90% disk reduction." },
        { name: "TensorFlow Lite Micro / ONNX", role: "Embedded inference runtimes executing neural networks with zero dynamic memory allocation and <100KB binary footprints." },
        { name: "ISO 13373 (Condition Monitoring)", role: "International standard for vibration condition monitoring and diagnostics of industrial machines." }
      ]
    },
    stageScript: {
      hook: "\\"Class, you have 5,000 wind turbines each with a 3-axis accelerometer sampling at 20 kHz (20,000 samples per second). Can you stream all this raw vibration data to AWS S3 for deep learning? Let's do the math on the whiteboard right now.\\"",
      analogy: "The 'Whiteboard Math Wake-up Call': 20,000 samples * 3 axes * 4 bytes per float = 240,000 bytes/sec per turbine. Multiply by 5,000 turbines = 1.2 Gigabytes per second = 3.1 Petabytes per month! Cloud ingestion and storage alone would cost over $70,000 every single month. Edge AI performs Fast Fourier Transform (FFT) and Kurtosis scoring on the turbine nacelle, transmitting only 10 bytes: 'Bearing Wear Index = 0.88'.",
      trap: "The 'Unbounded Cardinality' Disaster in InfluxDB: Trainees love adding `device_uuid` or raw `timestamp` as an InfluxDB measurement 'tag'. In InfluxDB, tags are indexed in an in-memory inverted index (TSI). Creating 10 million unique tag values explodes the RAM usage of the server until the OS OOM killer terminates InfluxDB with code 137.",
      predictQuestions: [
        {
          q: "Predict: What is the key difference between a 1-minute Tumbling Window and a 1-minute Sliding Window with a 10-second slide in stream analytics?",
          answer: "Tumbling windows do not overlap; each event belongs to exactly one window, emitting once every 60s. Sliding windows overlap; an event belongs to multiple consecutive 60s windows, emitting a fresh moving aggregate every 10s."
        },
        {
          q: "Predict: When converting an AI model from FP32 to INT8 for TinyML, what is the impact on memory footprint and inference speed on an ARM Cortex-M4?",
          answer: "Memory footprint drops by 75% (from 4 bytes to 1 byte per weight). Inference speed increases by 2x to 4x because SIMD instructions can process four 8-bit integers in a single 32-bit register cycle."
        }
      ]
    },
    simComponent: "simModule5",
    caseStudy: {
      title: "High-Speed Rail Bogie Bearing Predictive Maintenance",
      context: "High-speed electric passenger train fleet monitoring axle-box bearings rotating at 2,200 RPM using tri-axial vibration and acoustic emission sensors.",
      architecture: "Piezoelectric Accelerometers -> Edge DSP Gateway (Cortex-M7) -> Edge FFT & Kurtosis Feature Extraction -> TinyML RUL Inference -> Cellular Alert to Train Control Center -> TimescaleDB historical telemetry.",
      failureMode: "Early trials attempted to send raw time-domain waveforms to the cloud over cellular. In mountain tunnels, cellular connection dropped for 15 minutes. A catastrophic bearing race spalling event occurred inside a tunnel, undetected by the cloud, causing an emergency derailment stop.",
      mitigation: "Moved Remaining Useful Life (RUL) inference to the local edge gateway DSP. Implemented on-edge peak acceleration thresholding that triggers immediate cab signaling within 12 milliseconds regardless of cellular coverage."
    },
    lab: {
      title: "Lab 5: Time-Series Storage & Edge TinyML RUL Simulation",
      virtualSummary: "Start InfluxDB v2 and Grafana using our Docker Compose stack. Run a Python script generating vibration features (RMS, Peak-to-Peak, Kurtosis), query InfluxDB using Flux, and visualize real-time motor degradation curves.",
      physicalSummary: "Flash an ESP32 or Raspberry Pi with an MPU6050 accelerometer. Compute onboard RMS vibration in C/Python and stream only anomalous FFT peak frequencies to the broker.",
      commands: "docker-compose -f labs/docker-compose.yml up -d influxdb grafana",
      codeSnippet: `# Edge Vibration Feature Extraction (RMS & Kurtosis)
import numpy as np

def extract_vibration_features(raw_accel_samples):
    rms = np.sqrt(np.mean(raw_accel_samples**2))
    mean = np.mean(raw_accel_samples)
    std = np.std(raw_accel_samples)
    kurtosis = np.mean(((raw_accel_samples - mean) / (std + 1e-9))**4)
    # Remaining Useful Life (RUL) heuristic indicator
    wear_index = min(1.0, (rms / 2.5) * (kurtosis / 3.0))
    return {"rms_g": round(rms, 3), "kurtosis": round(kurtosis, 2), "wear_index": round(wear_index, 3)}`
    }
  },
  {
    id: 6,
    title: "Security, Privacy & Trust Management",
    duration: "6 Hours (35% Lecture / 65% Hands-On)",
    objective: "Implement end-to-end IoT security: STRIDE threat modeling across 4 tiers, Hardware Root of Trust (TPM, ATECC608A, TrustZone), Cryptographic firmware signing, Dual-Bank A/B flash bootloader with rollback, and Zero-Trust mTLS.",
    badge: "Security & Zero Trust",
    intuition: {
      tension: "In enterprise IT, a compromised server is re-imaged in 10 minutes. In IoT, if an attacker compromises the bootloader of 100,000 smart gas meters installed across the country, you cannot send 100,000 technicians to replace them with screwdrivers. You face a $50 million hardware recall or physical sabotage.",
      mentalModel: "The Two-Lock Safe & The Reversible Bridge: A Secure Bootloader is a two-lock safe. Lock 1 is the immutable OEM public key etched into silicon at the factory (Hardware Root of Trust). Lock 2 is the cryptographic digital signature on the firmware file. If the signature doesn't match the public key, the device refuses to execute the code. The Dual-Bank A/B flash is a reversible bridge: if the new firmware fails to cross the bridge and signal the watchdog within 10 seconds, the bridge snaps back to the safe bank.",
      scaffolding: [
        { step: "Step 1: STRIDE Threat Modeling", text: "Map Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, and Elevation of Privilege across Physical Device, RF Network, Ingestion Broker, and Cloud Database." },
        { step: "Step 2: Hardware Root of Trust & Secure Elements", text: "Examine ATECC608A / NXP SE050 Secure Elements: tamper-resistant silicon protecting private ECC keys with active physical mesh shields against laser decapping and power side-channel attacks." },
        { step: "Step 3: Secure OTA & Dual-Bank Rollback Mechanics", text: "Walk through the state machine: Inactive Bank Flash Write -> SHA-256 Digest Check -> ECDSA Signature Verification -> Bootloader Flag Switch -> Watchdog Healthcheck -> Commit / Rollback." }
      ],
      standards: [
        { name: "NIST SP 800-193 / NIST IR 8259A", role: "Platform Firmware Resiliency Guidelines: Protection, Detection, Recovery, and IoT Device Cybersecurity Baseline." },
        { name: "ISO/IEC 27001 & ISA/IEC 62443", role: "Security for industrial automation and control systems (IACS): Security Levels SL 1 to SL 4." },
        { name: "EU Cyber Resilience Act (CRA)", role: "Mandates security-by-design, mandatory vulnerability disclosure, and cryptographic OTA update support." }
      ]
    },
    stageScript: {
      hook: "\\"Let's review the Mirai Botnet. 600,000 CCTV cameras and DVRs brought down Dyn DNS, knocking Twitter, Netflix, and GitHub offline. What was the sophisticated zero-day exploit used by the hackers? Answer: Telnet port 23 with username 'admin' and password 'admin'. Today, we guarantee no device leaving this classroom ever suffers that fate.\\"",
      analogy: "The 'Monotonic Security Counter': What stops an attacker from taking a legitimate, OEM-signed firmware from 2021 that had a known OpenSSL vulnerability, and flashing it onto your device in 2026? It has a valid signature! That is a Replay / Downgrade Attack. A hardware monotonic anti-rollback counter burned into One-Time Programmable (OTP) eFuses prevents older firmware version numbers from ever booting.",
      trap: "The 'Private Key Hardcoded in Git' Nightmare: Trainees frequently embed `client_private_key.pem` directly inside Python or C source code in an open repository. Attackers run automated scrapers, extract the private key within 14 seconds, and generate valid mTLS sessions impersonating thousands of legitimate gateways.",
      predictQuestions: [
        {
          q: "Predict: Why must an IoT device use mutual TLS (mTLS) instead of standard one-way HTTPS/TLS?",
          answer: "In one-way TLS, only the server proves its identity to the client via an X.509 certificate. In IoT, the server must ALSO verify the cryptographic identity of the device to prevent unauthorized rogue devices from publishing forged sensor telemetry or accessing private queues."
        },
        {
          q: "Predict: What happens if an edge device experiences a power outage while flashing a single-bank flash partition?",
          answer: "The device is permanently BRICKED. Half the flash contains old code, half contains new code; the CPU executes invalid opcodes and reboots in an infinite bootloop. Dual-Bank A/B flash partitions prevent this by keeping the active bank untouched until the new bank is 100% verified."
        }
      ]
    },
    simComponent: "simModule6",
    caseStudy: {
      title: "Smart Thermostat Botnet & Firmware Supply Chain Breach",
      context: "A commercial building automation vendor with 80,000 connected HVAC thermostats deployed across hospitals, universities, and corporate office campuses.",
      architecture: "Thermostat (ESP32-WROVER) -> Wi-Fi WPA2-Enterprise -> AWS IoT Core (mTLS with X.509 Device Certificates) -> Dual-bank Flash Partition Table.",
      failureMode: "An OEM build server was compromised via a poisoned npm dependency. The attackers injected a backdoor into the thermostat firmware binary. Because the company signed firmware using a static HMAC secret stored on the build server, the malicious update was signed with a 'valid' signature and pushed to 80,000 thermostats via OTA.",
      mitigation: "Replaced build-server software keys with a Hardware Security Module (HSM) requiring multi-party quorum authorization for release signing. Upgraded device bootloaders to use asymmetric ECDSA P-256 with hardware eFuse public key hashes and monotonic anti-rollback counters."
    },
    lab: {
      title: "Lab 6: Cryptographic Firmware Signing & Dual-Bank Bootloader",
      virtualSummary: "Execute `labs/secure_ota_signer.py`. Generate an asymmetric keypair, hash a mock firmware binary with SHA-256, sign it, and watch the edge device verify the signature, perform a simulated A/B bank swap, and test watchdog rollback under an injected crash.",
      physicalSummary: "Configure an ESP32 using ESP-IDF to enable Secure Boot v2 and Flash Encryption. Inspect the partition table (`nvs`, `otadata`, `app_0`, `app_1`) and flash over serial.",
      commands: "python3 labs/secure_ota_signer.py",
      codeSnippet: `# Cryptographic Firmware Verification Snippet
import hashlib, hmac

def verify_ota_payload(raw_binary, expected_sha256, expected_sig, public_key):
    calc_hash = hashlib.sha256(raw_binary).hexdigest()
    if calc_hash != expected_sha256:
        return False, "SHA256 Checksum Mismatch (Corrupted Download)"
    # Asymmetric verification against factory root-of-trust
    is_valid = hmac.compare_digest(hmac.new(public_key, raw_binary, hashlib.sha256).hexdigest(), expected_sig)
    return is_valid, "Signature Verified" if is_valid else "Untrusted / Forged Firmware Signature!"`
    }
  },
  {
    id: 7,
    title: "Operations, Lifecycle Management & DevSecOps",
    duration: "5 Hours (30% Lecture / 70% Hands-On)",
    objective: "Master full device lifecycle (Zero-Touch Provisioning ZTP, LwM2M bootstrap), Prometheus/OpenTelemetry edge observability, K3s/Docker Swarm container orchestration, GitOps, and Trivy CVE scanning.",
    badge: "DevSecOps & SRE",
    intuition: {
      tension: "Managing 10 servers in a climate-controlled data center is easy: you have IPMI remote console, high-speed fiber, and instant SSH access. Managing 50,000 edge gateways deployed on remote wind turbines, offshore buoys, and utility poles is an operational nightmare. You have zero physical access, high packet latency, and technicians who cost $800 per truck roll.",
      mentalModel: "The Factory Assembly Line & The Canary in the Coal Mine: Zero-Touch Provisioning (ZTP) is like giving a newborn baby a DNA passport at birth. When it powers on, it phones home to a global bootstrap server, proves its DNA, and receives its assigned operational parents (LwM2M platform credentials). A Canary Deployment is like sending one miner into the cave with a canary: you upgrade 2% of gateways first. If the canary stops singing (error rate spikes), you abort before suffocating the whole mine.",
      scaffolding: [
        { step: "Step 1: Zero-Touch Provisioning (ZTP) & LwM2M Bootstrap", text: "Follow the OMA LwM2M 1.2 lifecycle: Factory Flashing -> Factory Bootstrap Server handshake (CoAP/DTLS) -> Tenant LwM2M Server redirection -> Security credential injection -> Registration -> Active Telemetry." },
        { step: "Step 2: Distributed Observability (Prometheus & OpenTelemetry)", text: "Deploy Prometheus node exporters and OpenTelemetry tracing to track carrier RSRP signal quality, SIM packet loss, gateway RAM/CPU metrics, and trace spans from edge to Kafka." },
        { step: "Step 3: Edge Container Orchestration & GitOps", text: "Utilize K3s / Docker Swarm on edge nodes; enforce GitOps pipelines with Trivy container vulnerability scanning and automated phased canary rollouts." }
      ],
      standards: [
        { name: "OMA LwM2M v1.2", role: "Lightweight M2M standard for device management, bootstrap, firmware updates, and object model resource definitions over CoAP/UDP." },
        { name: "OpenTelemetry (CNCF)", role: "Vendor-neutral telemetry collection for distributed tracing, metrics, and logs across edge-to-cloud microservices." },
        { name: "CNCF K3s", role: "Certified lightweight Kubernetes distribution packaged as a single <100MB binary optimized for edge architectures." }
      ]
    },
    stageScript: {
      hook: "\\"Imagine you are the Lead SRE for 25,000 connected EV charging stations. At 17:00 on Friday, an automated CI/CD pipeline pushes a new container version to all 25,000 chargers simultaneously. At 17:05, all 25,000 chargers disconnect and never reconnect. How much does sending technicians to 25,000 chargers cost? At $300 a visit, that's a $7.5 million mistake. Today, we build automated Canary Safety Nets.\\"",
      analogy: "The 'Phased Canary Wave': You never flip a switch on 100% of devices. Wave 1: 1% Canary fleet (internal lab & non-critical sites). Observe for 4 hours. Wave 2: 10% fleet. Observe for 12 hours. Wave 3: 100% general rollout. If Prometheus detects an alert rate increase > 0.5% at any wave, GitOps initiates an immediate, automatic, hands-free rollback.",
      trap: "The 'SSH into Edge Devices' Anti-Pattern: Trainees often rely on exposing SSH port 22 with dynamic DNS to debug field devices. In production, carrier CGNAT firewalls block incoming connections, and opening SSH ports creates a gigantic remote brute-force attack surface. All management MUST be Edge-Initiated Outbound via persistent TLS or LwM2M reverse sessions.",
      predictQuestions: [
        {
          q: "Predict: In LwM2M architecture, why does a factory-fresh device first connect to a 'Bootstrap Server' instead of directly to the production 'LwM2M Management Server'?",
          answer: "Separation of manufacturing from customer tenancy. The factory flashes one universal Bootstrap URL into all devices. When a customer purchases 5,000 devices, the vendor updates the Bootstrap Server to redirect those specific device serial numbers to that customer's dedicated private cloud instance without touching physical hardware."
        },
        {
          q: "Predict: Why is Prometheus pull-based scraping difficult across a cellular IoT fleet, and what is the architectural solution?",
          answer: "Devices are behind carrier NAT with private non-routable IP addresses and frequently sleep in PSM/eDRX. Solution: Deploy a Prometheus Pushgateway or an OpenTelemetry Collector where edge nodes push metric batches over outbound TLS."
        }
      ]
    },
    simComponent: "simModule7",
    caseStudy: {
      title: "Nationwide Smart Electric Vehicle Charging Network (18,000 Stalls)",
      context: "A nationwide CPO (Charge Point Operator) managing 18,000 high-power DC fast-charging stalls connected via 4G/5G edge gateways running OCPP 2.0.1.",
      architecture: "ABB/Tritium Chargers -> Onboard Linux Gateway -> K3s Edge Agent -> WireGuard VPN -> GitOps ArgoCD Controller -> Prometheus/Grafana SRE Stack.",
      failureMode: "An untested edge daemon update caused a memory leak that triggered systemd watchdog reboot loops whenever an RFID card was tapped. 4,200 chargers rebooted mid-session during a holiday weekend, stranding EV drivers on interstate corridors.",
      mitigation: "Engineered a strict 3-phase canary rollout pipeline (0.5% -> 5% -> 100%) governed by an automated GitOps canary controller that evaluates Prometheus transaction success rates over a 6-hour burn-in period before advancing waves."
    },
    lab: {
      title: "Lab 7: Edge Fleet Observability & Automated Canary Rollout",
      virtualSummary: "Simulate a 25-node edge gateway fleet in our interactive dashboard. Trigger a phased canary rollout (10% -> 25% -> 100%), inject a synthetic kernel crash, and watch Prometheus health metrics abort the rollout and trigger an automated zero-downtime rollback.",
      physicalSummary: "Set up Prometheus node_exporter on a Raspberry Pi or virtual Linux edge VM. Configure Grafana to alert on CPU temperature > 75°C or memory consumption > 85%.",
      commands: "docker-compose -f labs/docker-compose.yml up -d nodered",
      codeSnippet: `# Prometheus AlertRule for Edge Fleet Anomaly (PromQL)
# alert_rules.yml
groups:
  - name: edge_gateway_alerts
    rules:
      - alert: EdgeGatewayCrashLoop
        expr: rate(edge_gateway_restarts_total[5m]) > 0.2
        for: 2m
        labels:
          severity: critical
        annotations:
          summary: "Gateway {{ $labels.instance }} in crash loop! Aborting Canary rollout."`
    }
  },
  {
    id: 8,
    title: "Enterprise, Telecom & Edge Integration",
    duration: "6 Hours (35% Lecture / 65% Hands-On)",
    objective: "Master advanced integration: Federated Learning (FedAvg) on distributed edge nodes, Digital Twins Definition Language (DTDL v2/v3) bi-directional synchronization, and 5G Core integration (SBA, Network Slicing, eSIM/eUICC management).",
    badge: "Advanced & 5G Edge",
    intuition: {
      tension: "Five competing semiconductor manufacturing plants want to train a collaborative AI model to detect robotic wafer polishing defects. But none of them will ever share their raw sensor data or proprietary process parameters due to intellectual property laws and industrial espionage risks. How do you train a unified AI model across all 5 plants without a single byte of raw data ever leaving their edge servers?",
      mentalModel: "The Chef's Secret Recipe Book vs The Flavor Feedback: In centralized AI, everyone ships their raw ingredients to one central kitchen. In Federated Learning (FedAvg), each plant keeps its secret ingredients inside its own kitchen, trains a local sous-chef, and only sends the mathematical adjustments (gradient weights) to the Master Chef. The Master Chef averages the feedback, updates the universal recipe, and distributes it back. Zero private ingredients leave the building.",
      scaffolding: [
        { step: "Step 1: Federated Learning Mechanics (FedAvg)", text: "Deep dive into McMahan et al. FedAvg algorithm: Local training on non-IID edge datasets -> parameter weight vector extraction -> secure weight aggregation -> global model broadcast." },
        { step: "Step 2: Digital Twin Synchronization (DTDL)", text: "Model physical entities in Digital Twins Definition Language (DTDL v2/v3): Telemetry (unidirectional sensor streams), Properties (desired vs reported state reconciliation), and Commands (RPC execution)." },
        { step: "Step 3: 5G Core Network Slicing & eSIM Architecture", text: "Explore 5G Service-Based Architecture (SBA), Network Slicing (URLLC slice for microsecond robotic safety vs mMTC slice for facility meters), and eUICC Remote SIM Provisioning (SM-DP+ and SM-SR architectures)." }
      ],
      standards: [
        { name: "W3C Web of Things / Azure DTDL", role: "Digital Twins Definition Language based on JSON-LD specifying device interfaces, telemetry, properties, and relationships." },
        { name: "3GPP TS 23.501 (5G System Architecture)", role: "Specifies 5G Network Slicing, Service-Based Architecture (SBA), UPF (User Plane Function), and PCF QoS enforcement." },
        { name: "GSMA SGP.02 / SGP.22", role: "Remote SIM Provisioning (RSP) specifications for M2M and consumer eUICC (eSIM) over-the-air profile switching." }
      ]
    },
    stageScript: {
      hook: "\\"Look at this modern 5G campus factory. We have 40 autonomous automated guided vehicles (AGVs) carrying 2-ton car bodies across the factory floor, and 5,000 environmental sensors. Why can they NOT share the same Wi-Fi or public 4G network?\\"",
      analogy: "The 'VIP Highway Lane': On a public highway, an ambulance (emergency collision avoidance command) is stuck behind a school bus (someone streaming a 4K video). In 5G Network Slicing, the telecom core allocates a mathematically isolated 'URLLC Slice' with guaranteed sub-5 millisecond latency and 99.999% reliability that cannot be starved by massive sensor traffic or employee smartphones.",
      trap: "The 'Desired vs Reported Twin State Desync': Trainees often write code that assumes when a user clicks 'Turn Valve OFF' in a cloud dashboard, the valve is instantly OFF. In reality, the physical valve takes 8 seconds to rotate, or might be stuck. A robust Digital Twin architecture must maintain separate `desired_state` and `reported_state` variables with version tracking and timeout reconciliation.",
      predictQuestions: [
        {
          q: "Predict: In Federated Learning (FedAvg), if Plant A has 20,000 training samples and Plant B has only 2,000 samples, how does the central aggregator compute the new global weight?",
          answer: "Weighted averaging proportional to sample count! Plant A's weight update is given 10x the weight of Plant B's update: $W_{global} = \\\\frac{\\\\sum n_k W_k}{\\\\sum n_k}$. Simple unweighted averaging would let tiny, noisy datasets corrupt the global model."
        },
        {
          q: "Predict: What is the purpose of eUICC (eSIM) in a multinational industrial fleet compared to standard plastic SIM cards?",
          answer: "Eliminates physical SIM swaps across borders and avoids permanent roaming bans. When an excavator manufactured in Germany is shipped to Brazil, an eUICC OTA profile download dynamically downloads a Brazilian local carrier profile via SM-DP+, converting roaming to domestic pricing."
        }
      ]
    },
    simComponent: "simModule8",
    caseStudy: {
      title: "Global Semiconductor Cleanroom Wafer Polishing (5 Global Fabs)",
      context: "Five semiconductor manufacturing cleanrooms located in Munich, Austin, Hsinchu, Singapore, and Dresden running Chemical Mechanical Planarization (CMP) tools.",
      architecture: "CMP Tool Sensors (Motor Current, Slurry Flow, Acoustic Emission) -> Edge Industrial IPC -> Local PyTorch Anomaly Model -> Private gRPC TLS -> Central Cloud FedAvg Aggregator -> Global Anomaly Detector.",
      failureMode: "Attempting to train an anomaly model centrally was blocked by strict trade secret regulations and export controls (ITAR/EAR). Each fab had too few rare failure samples (pad glazing events) to train an accurate local deep learning model independently, resulting in high false alarm rates (>18%).",
      mitigation: "Deployed an edge-orchestrated Federated Learning pipeline running FedAvg rounds every 24 hours. The collaborative global model achieved 96.4% defect detection accuracy while mathematical differential privacy guarantees proved zero raw operational data left each sovereign plant."
    },
    lab: {
      title: "Lab 8: Federated Edge Anomaly Detection & DTDL Twin Sync",
      virtualSummary: "Execute `labs/federated_learning_sim.py`. Simulate 5 distributed semiconductor plants training an operational wear model. Inspect the mathematical convergence curves over 5 federated rounds without sharing raw sensor data.",
      physicalSummary: "Set up a DTDL JSON-LD model representing an industrial motor. Connect an ESP32 or simulated client and synchronize desired vs reported state over MQTT topic `$shadow/update`.",
      commands: "python3 labs/federated_learning_sim.py",
      codeSnippet: `// DTDL v2 Interface Example (VibrationMotor.json)
{
  "@context": "dtmi:dtdl:context;2",
  "@id": "dtmi:industrial:iot:VibrationMotor;1",
  "@type": "Interface",
  "displayName": "Industrial Vibration Motor",
  "contents": [
    {
      "@type": "Telemetry",
      "name": "vibration_rms",
      "schema": "float"
    },
    {
      "@type": "Property",
      "name": "target_rpm",
      "schema": "integer",
      "writable": true
    }
  ]
}`
    }
  },
  {
    id: 9,
    title: "Governance, Strategy & Capstone Project",
    duration: "7 Hours (20% Lecture / 80% Capstone Build)",
    objective: "Incorporate Green IoT principles (duty cycling, solar/thermal harvesting), Post-Quantum Cryptography (PQC), 6G visions, and orchestrate the full open-source Capstone Architecture (EMQX + Kafka + ThingsBoard + InfluxDB + Grafana).",
    badge: "Strategy & Capstone",
    intuition: {
      tension: "You have designed a technically flawless, highly secure IoT architecture. But if your 100,000 devices require battery replacements every 18 months, your company must hire 50 technicians full-time just to drive around changing batteries, creating e-waste and financial ruin. Furthermore, the cryptographic keys protecting your devices today must remain unbreakable against quantum computers 15 years from now.",
      mentalModel: "The Energy Neutral Water Mill: An energy-harvesting IoT device is a water wheel powered by a trickling creek. The creek is ambient energy (indoor lighting, machine thermal vibrations). The water bucket is a supercapacitor. The device sleeps in ultra-low-power mode consuming nanoamperes until the bucket fills up, fires off a microsecond burst transmission, and immediately falls asleep again. Net battery drain: zero.",
      scaffolding: [
        { step: "Step 1: Green IoT & Micro-Power Energy Harvesting", text: "Calculate micro-watt energy budgets: Photovoltaic indoor solar (10-100 uW/cm2), Thermoelectric Generators TEG (Seebeck effect), Piezoelectric vibration harvesting, and supercapacitor leakage modeling." },
        { step: "Step 2: Post-Quantum Cryptography (PQC) & 6G IoT", text: "Examine NIST PQC standards (ML-KEM / Kyber, ML-DSA / Dilithium), quantum threat timelines against RSA/ECC, and 6G Integrated Sensing and Communication (ISAC)." },
        { step: "Step 3: Capstone Full-Stack Orchestration", text: "Integrate the comprehensive end-to-end open-source stack: Synthetic Edge Devices -> EMQX Broker -> Apache Kafka Streaming -> ThingsBoard Device Management -> InfluxDB Time-Series -> Grafana Operational Dashboards." }
      ],
      standards: [
        { name: "NIST FIPS 203 / 204 (PQC)", role: "Standardized Post-Quantum Cryptographic algorithms: ML-KEM (Module-Lattice Key Encapsulation) and ML-DSA (Digital Signatures)." },
        { name: "ITU-R IMT-2030 (6G)", role: "Framework for 6G technologies: Terahertz communications, Sub-millisecond latency, ISAC (Integrated Sensing and Communication)." },
        { name: "WEEE Directive / RoHS 3", role: "EU environmental directives governing waste electrical and electronic equipment, hazardous substances, and battery circularity." }
      ]
    },
    stageScript: {
      hook: "\\"Engineers, congratulations on reaching the final module. You now possess the architectural foundations across silicon, edge, telecom, streaming, analytics, and security. Today, your 25-trainee cohort will assemble the entire production machine from scratch. No mockups. No toy APIs. A full, production-grade, distributed open-source industrial platform.\\"",
      analogy: "The 'Symphony Orchestra': An individual violin (a sensor) or trumpet (an MQTT broker) is simple. But when 25 musicians play together—sensors sampling, edge deadbands filtering, EMQX clustering, Kafka streaming, InfluxDB indexing, and Grafana visualizing in real time without a single dropped packet—that is engineering art.",
      trap: "The 'Capstone Integration Silo' Failure: Trainees often build each component in isolation (one writes a Python script, one starts a database) without agreeing on strict schema contracts (JSON keys, timestamp formats UTC vs epoch ms, topic naming conventions). When they attempt to integrate on the final day, nothing connects. Enforce schema-first contracts on Day 1!",
      predictQuestions: [
        {
          q: "Predict: A sensor consumes 20 uA in deep sleep and 80 mA during a 100 ms LoRaWAN transmission. If it transmits once per hour, what is its average current consumption?",
          answer: "Average current = $20 \\\\mu A + (80 mA * \\\\frac{0.1s}{3600s}) = 20 \\\\mu A + 2.22 \\\\mu A = 22.22 \\\\mu A$. On a standard 2400 mAh LiSOCl2 battery, this device will run for over 12 years without maintenance!"
        },
        {
          q: "Predict: Why does Post-Quantum Cryptography (PQC) pose an acute challenge for constrained 8-bit or 32-bit IoT microcontrollers?",
          answer: "Key and signature sizes! Classical ECC P-256 signatures are only 64 bytes. Dilithium (ML-DSA) signatures are over 2,400 bytes, and public keys are 1,300+ bytes! Transmitting and verifying these massive payloads strains constrained radio packets (LoRaWAN max payload is 242 bytes) and consumes significant RAM."
        }
      ]
    },
    simComponent: "simModule9",
    caseStudy: {
      title: "Self-Powered Forestry Wildfire Early Warning Mesh (10-Year Lifespan)",
      context: "A national forestry department deploying 10,000 environmental fire detection nodes in deep remote wilderness with zero cellular coverage and inaccessible terrain.",
      architecture: "BME688 Gas/Volatile Organic Compound (VOC) Sensors -> Solar Harvesting + Supercapacitor -> LoRaWAN Class A Mesh -> Satellite NTN Gateway -> EMQX / Kafka Ingestion -> Disaster Response GIS.",
      failureMode: "A competitor deployed battery-only nodes. Within 2 years, battery passivation and sub-zero winter temperatures caused 60% of sensors to die prematurely, resulting in a delayed wildfire detection that burned 4,000 hectares.",
      mitigation: "Engineered an energy-neutral architecture utilizing a 20mW monocrystalline solar cell, a 50F hybrid lithium supercapacitor, and adaptive duty cycling (reporting every 2 hours in damp conditions, ramping up to every 3 minutes when air humidity drops below 20%)."
    },
    lab: {
      title: "Lab 9: Capstone Open-Source Stack Deployment & Demonstration",
      virtualSummary: "Deploy the complete multi-tier enterprise stack using `labs/docker-compose.yml`. Ingest live telemetry from 100 simulated industrial devices through EMQX -> Kafka -> InfluxDB -> Grafana. Demonstrate live anomaly alerting on Grafana dashboards.",
      physicalSummary: "Connect physical ESP32 or Raspberry Pi bench kits to the local Docker Compose EMQX broker. Stream physical accelerometer/temperature readings and display them on the live Grafana board.",
      commands: "docker-compose -f labs/docker-compose.yml up -d",
      codeSnippet: `# Capstone Validation Script (Verify all tiers are healthy)
import urllib.request, socket

services = [
    ("EMQX MQTT", "localhost", 1883),
    ("EMQX Dashboard", "localhost", 18083),
    ("Kafka Broker", "localhost", 9092),
    ("InfluxDB", "localhost", 8086),
    ("Grafana", "localhost", 3000),
]

for name, host, port in services:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(2.0)
    result = sock.connect_ex((host, port))
    status = "ONLINE (PASS)" if result == 0 else "OFFLINE (CHECK DOCKER)"
    print(f"[{status:18s}] Tier: {name:16s} on {host}:{port}")
    sock.close()`
    }
  }
];

// --- APP LIFECYCLE & RENDER ENGINE ---

function initApp() {
  renderSidebar();
  renderModule(currentModuleId);
  updateCohortProgress();
}

function filterModules() {
  const query = document.getElementById('module-search').value.toLowerCase();
  const filtered = MODULES_DATA.filter(m => 
    m.title.toLowerCase().includes(query) || 
    m.badge.toLowerCase().includes(query) ||
    m.objective.toLowerCase().includes(query)
  );
  renderSidebar(filtered);
}

function renderSidebar(modules = MODULES_DATA) {
  const navList = document.getElementById('module-nav-list');
  navList.innerHTML = modules.map(m => {
    const isCompleted = completedModules.has(m.id);
    const isActive = m.id === currentModuleId;
    return `
      <button onclick="renderModule(${m.id})" 
        class="w-full text-left p-2.5 rounded-lg text-xs transition-all flex items-center justify-between group ${
          isActive 
            ? 'bg-zinc-800 text-cyan-400 font-semibold border-l-2 border-cyan-400 pl-2' 
            : 'text-zinc-400 hover:bg-zinc-850 hover:text-zinc-200'
        }">
        <div class="flex items-center space-x-2.5 truncate">
          <span class="w-5 h-5 rounded flex items-center justify-center font-mono text-[10px] ${
            isCompleted 
              ? 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30' 
              : 'bg-zinc-800 text-zinc-500 border border-zinc-700'
          }">
            ${isCompleted ? '✓' : m.id}
          </span>
          <span class="truncate">M${m.id}: ${m.title}</span>
        </div>
        <span class="text-[9px] uppercase tracking-wider px-1.5 py-0.5 rounded bg-zinc-800/80 text-zinc-400 border border-zinc-700/50 group-hover:border-zinc-600">
          ${m.badge.split(' ')[0]}
        </span>
      </button>
    `;
  }).join('');
}

function renderModule(id) {
  currentModuleId = id;
  const m = MODULES_DATA.find(x => x.id === id);
  renderSidebar();

  const container = document.getElementById('module-container');
  const isCompleted = completedModules.has(m.id);

  container.innerHTML = `
    <!-- Module Header -->
    <div class="border-b border-zinc-800/80 pb-5 mb-6">
      <div class="flex flex-wrap items-center justify-between gap-3 mb-2">
        <div class="flex items-center space-x-2">
          <span class="px-2.5 py-1 rounded-md text-xs font-semibold bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">
            Module 0${m.id}
          </span>
          <span class="px-2.5 py-1 rounded-md text-xs font-medium bg-zinc-800 text-zinc-300 border border-zinc-700">
            ⏱ ${m.duration}
          </span>
          <span class="px-2.5 py-1 rounded-md text-xs font-medium bg-indigo-500/10 text-indigo-400 border border-indigo-500/20">
            ${m.badge}
          </span>
        </div>

        <div class="flex items-center space-x-2">
          <button onclick="toggleModuleComplete(${m.id})" 
            class="px-3 py-1.5 rounded-md text-xs font-medium transition-all flex items-center space-x-1.5 ${
              isCompleted 
                ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 hover:bg-emerald-500/30' 
                : 'bg-zinc-800 text-zinc-300 border border-zinc-700 hover:bg-zinc-700'
            }">
            <span>${isCompleted ? '✓ Completed for Cohort' : 'Mark as Completed'}</span>
          </button>
        </div>
      </div>

      <h2 class="text-2xl font-bold tracking-tight text-white mb-2">${m.title}</h2>
      <p class="text-sm text-zinc-400 max-w-4xl leading-relaxed">${m.objective}</p>

      <!-- Sub Tabs Navigation -->
      <div class="flex space-x-2 mt-6 border-b border-zinc-800 text-xs">
        <button onclick="setTab('intuition')" id="tab-btn-intuition" class="px-4 py-2 border-b-2 font-medium transition-all tab-active">
          💡 Intuition & Scaffolding
        </button>
        <button onclick="setTab('sim')" id="tab-btn-sim" class="px-4 py-2 border-b-2 border-transparent font-medium text-zinc-400 hover:text-zinc-200 transition-all flex items-center space-x-1">
          <span>⚡ Interactive Simulator</span>
          <span class="w-2 h-2 rounded-full bg-cyan-400 animate-pulse"></span>
        </button>
        <button onclick="setTab('script')" id="tab-btn-script" class="px-4 py-2 border-b-2 border-transparent font-medium text-zinc-400 hover:text-zinc-200 transition-all">
          🎭 Instructor Stage Script
        </button>
        <button onclick="setTab('case')" id="tab-btn-case" class="px-4 py-2 border-b-2 border-transparent font-medium text-zinc-400 hover:text-zinc-200 transition-all">
          🏭 Enterprise Case Study
        </button>
        <button onclick="setTab('lab')" id="tab-btn-lab" class="px-4 py-2 border-b-2 border-transparent font-medium text-zinc-400 hover:text-zinc-200 transition-all">
          🛠 Hands-On Lab Blueprint
        </button>
      </div>
    </div>

    <!-- Tab Content Panes -->
    <div id="tab-content" class="space-y-6">
      <!-- Dynamic Content loaded here -->
    </div>
  `;

  setTab(currentTab);
}

function setTab(tab) {
  currentTab = tab;
  ['intuition', 'sim', 'script', 'case', 'lab'].forEach(t => {
    const btn = document.getElementById(`tab-btn-${t}`);
    if (btn) {
      if (t === tab) {
        btn.className = "px-4 py-2 border-b-2 font-medium transition-all tab-active";
      } else {
        btn.className = "px-4 py-2 border-b-2 border-transparent font-medium text-zinc-400 hover:text-zinc-200 transition-all";
      }
    }
  });

  const m = MODULES_DATA.find(x => x.id === currentModuleId);
  const content = document.getElementById('tab-content');

  if (tab === 'intuition') {
    content.innerHTML = `
      <!-- First-Principles Intuition Card -->
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-5 space-y-4">
        <div class="flex items-center space-x-2 text-cyan-400">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/>
          </svg>
          <h3 class="text-sm font-semibold tracking-wide uppercase">The Fundamental Tension & Why This Exists</h3>
        </div>
        <p class="text-sm text-zinc-200 leading-relaxed font-normal">${m.intuition.tension}</p>

        <div class="p-3.5 bg-zinc-950/70 border-l-2 border-cyan-400 rounded-r-lg">
          <span class="text-xs font-semibold uppercase text-cyan-400 block mb-1">Tangible Mental Model:</span>
          <p class="text-xs text-zinc-300 leading-relaxed">${m.intuition.mentalModel}</p>
        </div>
      </div>

      <!-- Micro-Paced Scaffolding -->
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-5 space-y-4">
        <h3 class="text-sm font-semibold tracking-wide uppercase text-zinc-300 flex items-center space-x-2">
          <span>Micro-Paced Scaffolding Steps</span>
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
          ${m.intuition.scaffolding.map(s => `
            <div class="bg-zinc-950 border border-zinc-800 rounded-lg p-3.5 space-y-2">
              <span class="text-xs font-bold text-cyan-400">${s.step}</span>
              <p class="text-xs text-zinc-300 leading-relaxed">${s.text}</p>
            </div>
          `).join('')}
        </div>
      </div>

      <!-- Standards & Reference Frameworks Reference Card -->
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-5 space-y-3">
        <h3 class="text-sm font-semibold tracking-wide uppercase text-zinc-300">Industry Standards & Frameworks Alignment</h3>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          ${m.intuition.standards.map(st => `
            <div class="p-3 bg-zinc-950 border border-zinc-800/80 rounded-lg">
              <span class="text-xs font-bold text-indigo-400 block mb-1 font-mono">${st.name}</span>
              <p class="text-[11px] text-zinc-400 leading-normal">${st.role}</p>
            </div>
          `).join('')}
        </div>
      </div>
    `;
  } else if (tab === 'sim') {
    renderSimulationTab(m, content);
  } else if (tab === 'script') {
    content.innerHTML = `
      <!-- Lecture Delivery Hook -->
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-5 space-y-3">
        <span class="text-xs font-semibold uppercase tracking-wider text-amber-400">Word-For-Word Lecture Hook (First 2 Minutes)</span>
        <blockquote class="italic text-sm text-zinc-200 border-l-2 border-amber-400 pl-4 py-1 leading-relaxed">
          ${m.stageScript.hook}
        </blockquote>
      </div>

      <!-- Concrete Physical Analogy -->
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-5 space-y-3">
        <span class="text-xs font-semibold uppercase tracking-wider text-cyan-400">Tangible Classroom Analogy</span>
        <p class="text-sm text-zinc-300 leading-relaxed">${m.stageScript.analogy}</p>
      </div>

      <!-- The Fatal Student Misconception -->
      <div class="bg-rose-950/20 border border-rose-500/30 rounded-xl p-5 space-y-2">
        <div class="flex items-center space-x-2 text-rose-400">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"/>
          </svg>
          <span class="text-xs font-bold uppercase tracking-wider">The Fatal Engineering Trap / Anti-Pattern</span>
        </div>
        <p class="text-sm text-rose-200 leading-relaxed">${m.stageScript.trap}</p>
      </div>

      <!-- Brilliant Predict-Before-Revealing Checks -->
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-5 space-y-4">
        <div class="flex items-center justify-between">
          <span class="text-xs font-bold uppercase tracking-wider text-emerald-400">Classroom Diagnostic Checks: Predict Before Revealing</span>
          <span class="text-[11px] text-zinc-500">Ask the room, pause 60s, then reveal</span>
        </div>

        <div class="space-y-3">
          ${m.stageScript.predictQuestions.map((pq, idx) => `
            <div class="bg-zinc-950 border border-zinc-800 rounded-lg p-4 space-y-3">
              <div class="flex items-start space-x-3">
                <span class="w-5 h-5 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 text-xs flex items-center justify-center font-bold flex-shrink-0">
                  ?
                </span>
                <p class="text-xs font-medium text-zinc-200 leading-relaxed">${pq.q}</p>
              </div>

              <div id="pq-answer-${m.id}-${idx}" class="hidden p-3 bg-zinc-900/90 border border-zinc-700/60 rounded-md text-xs text-emerald-300 leading-relaxed mt-2">
                <strong class="text-emerald-400 block mb-1">Pedagogical Insight:</strong>
                ${pq.answer}
              </div>

              <button onclick="togglePredictReveal('pq-answer-${m.id}-${idx}', this)" 
                class="text-xs text-cyan-400 hover:text-cyan-300 font-medium underline underline-offset-4 focus:outline-none">
                Show Instructor Answer & Rationale ▼
              </button>
            </div>
          `).join('')}
        </div>
      </div>
    `;
  } else if (tab === 'case') {
    content.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-5">
        <div class="flex items-center justify-between border-b border-zinc-800 pb-3">
          <h3 class="text-base font-bold text-white">${m.caseStudy.title}</h3>
          <span class="text-[11px] px-2.5 py-1 rounded bg-purple-500/10 text-purple-400 border border-purple-500/30 font-medium">Production Post-Mortem</span>
        </div>

        <div class="space-y-3">
          <div>
            <span class="text-xs font-semibold uppercase text-zinc-400 block mb-1">Operational Context</span>
            <p class="text-sm text-zinc-300 leading-relaxed">${m.caseStudy.context}</p>
          </div>

          <div>
            <span class="text-xs font-semibold uppercase text-zinc-400 block mb-1">Production Architecture & Topology</span>
            <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg font-mono text-xs text-cyan-300">
              ${m.caseStudy.architecture}
            </div>
          </div>

          <div class="p-4 bg-rose-950/20 border border-rose-500/30 rounded-lg">
            <span class="text-xs font-bold uppercase text-rose-400 block mb-1">The Real-World Catastrophe / Root Cause</span>
            <p class="text-xs text-rose-200 leading-relaxed">${m.caseStudy.failureMode}</p>
          </div>

          <div class="p-4 bg-emerald-950/20 border border-emerald-500/30 rounded-lg">
            <span class="text-xs font-bold uppercase text-emerald-400 block mb-1">Production Engineering Fix & SLA Recovery</span>
            <p class="text-xs text-emerald-200 leading-relaxed">${m.caseStudy.mitigation}</p>
          </div>
        </div>
      </div>
    `;
  } else if (tab === 'lab') {
    content.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div class="flex items-center justify-between border-b border-zinc-800 pb-3">
          <div>
            <h3 class="text-base font-bold text-white">${m.lab.title}</h3>
            <p class="text-xs text-zinc-400 mt-1">25 Trainees divided into bench pairs or container terminals</p>
          </div>
          <span class="text-xs px-2.5 py-1 rounded-md bg-cyan-500/10 text-cyan-400 border border-cyan-500/20 font-mono">
            Mode: ${currentLabMode.toUpperCase()}
          </span>
        </div>

        <!-- Mode Specific Summary -->
        <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <span class="text-xs font-bold text-cyan-400 uppercase block mb-1">
            ${currentLabMode === 'virtual' ? '🐳 Virtualized Docker Topology' : '⚡ Physical Bench Wiring & Pinout'}
          </span>
          <p class="text-xs text-zinc-300 leading-relaxed">
            ${currentLabMode === 'virtual' ? m.lab.virtualSummary : m.lab.physicalSummary}
          </p>
        </div>

        <!-- Terminal Execution Commands -->
        <div class="space-y-2">
          <div class="flex items-center justify-between">
            <span class="text-xs font-semibold uppercase text-zinc-400">Step 1: Terminal Execution Command</span>
            <button onclick="copyToClipboard('${m.lab.commands}')" class="text-[11px] text-cyan-400 hover:text-cyan-300 flex items-center space-x-1">
              <span>Copy Command</span>
            </button>
          </div>
          <pre class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-emerald-400 overflow-x-auto">$ ${m.lab.commands}</pre>
        </div>

        <!-- Runnable Code Snippet -->
        <div class="space-y-2">
          <div class="flex items-center justify-between">
            <span class="text-xs font-semibold uppercase text-zinc-400">Step 2: Runnable Code / Configuration Snippet</span>
            <button onclick="copyToClipboard(document.getElementById('code-block-${m.id}').innerText)" class="text-[11px] text-cyan-400 hover:text-cyan-300 flex items-center space-x-1">
              <span>Copy Code</span>
            </button>
          </div>
          <pre id="code-block-${m.id}" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300 overflow-x-auto leading-relaxed">${m.lab.codeSnippet}</pre>
        </div>
      </div>
    `;
  }
}

// --- INTERACTIVE SIMULATION RENDER ENGINE ---

function renderSimulationTab(m, container) {
  if (m.id === 0) {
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
  } else   if (m.id === 1) {
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Fleet TCO & Cellular Bill Shock Calculator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Brilliant-Style Active Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Adjust fleet size, reporting interval, and payload size. Watch the 5-year CapEx/OpEx breakeven curve between Cellular and Private LoRaWAN.</p>
        </div>

        <!-- Sliders Grid -->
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

        <!-- Live Results Cards -->
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
            <span class="text-[11px] text-zinc-500 uppercase block mb-1">Monthly Fleet Data Volume</span>
            <span id="tco-data-vol" class="text-xl font-bold font-mono text-white">504 GB</span>
            <span class="text-[10px] text-zinc-400 block mt-1">Over public cellular network</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-rose-500/20 rounded-lg">
            <span class="text-[11px] text-rose-400 uppercase block mb-1">5-Yr Cellular OpEx Bill</span>
            <span id="tco-cellular-cost" class="text-xl font-bold font-mono text-rose-400">$2,550,000</span>
            <span class="text-[10px] text-zinc-400 block mt-1">@ $0.85 / SIM / month</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-emerald-500/20 rounded-lg">
            <span class="text-[11px] text-emerald-400 uppercase block mb-1">5-Yr Private LoRaWAN CapEx+OpEx</span>
            <span id="tco-lora-cost" class="text-xl font-bold font-mono text-emerald-400">$61,250</span>
            <span class="text-[10px] text-zinc-400 block mt-1">Includes 25 outdoor base stations</span>
          </div>
        </div>

        <div id="tco-verdict" class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-xs text-zinc-300 font-mono">
          <!-- Dynamic conclusion -->
        </div>
      </div>
    `;
    updateTcoSim();
  } else if (m.id === 2) {
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Edge Deadband Filtering & Store-and-Forward Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Real-time Stream Engine</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Tweak deadband threshold and toggle cellular link status. Observe edge noise suppression and SQLite ring buffer queuing.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Deadband Threshold (&plusmn;&deg;C):</span>
              <span id="deadband-val-thresh" class="text-cyan-400 font-mono font-bold">0.8 &deg;C</span>
            </div>
            <input type="range" id="deadband-thresh" min="0.1" max="3.0" step="0.1" value="0.8" oninput="updateDeadbandSim()" class="w-full sim-slider">
          </div>

          <div class="flex items-center justify-between">
            <span class="text-xs text-zinc-400">Backhaul Cellular Network:</span>
            <button id="deadband-btn-net" onclick="toggleNetwork()" class="px-4 py-2 rounded-lg text-xs font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
              ● Network ONLINE
            </button>
          </div>
        </div>

        <!-- Simulation Counters -->
        <div class="grid grid-cols-2 sm:grid-cols-4 gap-3">
          <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-center">
            <span class="text-[10px] text-zinc-500 uppercase block">Raw Sensor Samples</span>
            <span id="deadband-raw" class="text-lg font-mono font-bold text-white">0</span>
          </div>
          <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-center">
            <span class="text-[10px] text-zinc-500 uppercase block">Filtered at Edge</span>
            <span id="deadband-suppressed" class="text-lg font-mono font-bold text-zinc-400">0</span>
          </div>
          <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-center">
            <span class="text-[10px] text-zinc-500 uppercase block">Buffered in SQLite</span>
            <span id="deadband-queued" class="text-lg font-mono font-bold text-amber-400">0</span>
          </div>
          <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-center">
            <span class="text-[10px] text-zinc-500 uppercase block">Bandwidth Saved</span>
            <span id="deadband-saved" class="text-lg font-mono font-bold text-emerald-400">0%</span>
          </div>
        </div>

        <!-- Live Terminal Stream Feed -->
        <div class="space-y-2">
          <div class="flex justify-between items-center text-xs">
            <span class="text-zinc-400 font-mono">Edge Gateway Terminal Log (/dev/ttyS0):</span>
            <button onclick="startDeadbandStream()" id="btn-stream-toggle" class="text-cyan-400 hover:text-cyan-300 font-mono text-[11px]">
              ▶ Start Live Feed
            </button>
          </div>
          <div id="deadband-log" class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg h-44 overflow-y-auto font-mono text-[11px] text-zinc-300 space-y-1">
            <div class="text-zinc-600">[System] Press 'Start Live Feed' to simulate 10 Hz Modbus sensor stream...</div>
          </div>
        </div>
      </div>
    `;
  } else if (m.id === 3) {
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Protocol Serialization & Wire Overhead Inspector</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Bit-Level Comparator</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Select serialization format and protocol to inspect raw header overhead, payload wire size, and monthly fleet data consumption.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <label class="text-xs text-zinc-400 block mb-1">Serialization Format:</label>
            <select id="proto-format" onchange="updateProtocolSim()" class="w-full bg-zinc-900 border border-zinc-700 rounded p-2 text-xs text-zinc-200">
              <option value="json_pretty">JSON (Standard Indented) - 314 Bytes</option>
              <option value="json_min">JSON (Minified) - 291 Bytes</option>
              <option value="cbor">CBOR (RFC 8949 Binary) - 62 Bytes</option>
              <option value="protobuf" selected>Protocol Buffers (Binary Pack) - 40 Bytes</option>
            </select>
          </div>

          <div>
            <label class="text-xs text-zinc-400 block mb-1">Transport Protocol:</label>
            <select id="proto-transport" onchange="updateProtocolSim()" class="w-full bg-zinc-900 border border-zinc-700 rounded p-2 text-xs text-zinc-200">
              <option value="mqtt3">MQTT v3.1.1 (TCP + 2B Header + Keepalive)</option>
              <option value="mqtt5" selected>MQTT v5.0 (Topic Alias + 2B Header)</option>
              <option value="coap">CoAP (UDP + 4B Compact Header)</option>
              <option value="http">HTTP/1.1 POST (TCP + 250B HTTP Headers)</option>
            </select>
          </div>
        </div>

        <!-- Wire Diagram Visualizer -->
        <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg space-y-3">
          <span class="text-xs font-mono text-zinc-400 uppercase block">Single Packet Wire Composition:</span>
          <div class="flex h-10 w-full rounded overflow-hidden text-xs font-mono font-bold">
            <div id="bar-transport" class="bg-indigo-600 flex items-center justify-center text-white" style="width: 25%">Transport Header</div>
            <div id="bar-tls" class="bg-amber-600 flex items-center justify-center text-white" style="width: 30%">TLS Overhead</div>
            <div id="bar-payload" class="bg-cyan-600 flex items-center justify-center text-white" style="width: 45%">Payload</div>
          </div>
          <div class="flex justify-between text-[11px] font-mono text-zinc-400">
            <span id="proto-breakdown-hdr">Header: 54 B</span>
            <span id="proto-breakdown-payload">Payload: 40 B</span>
            <span id="proto-breakdown-total" class="text-cyan-400 font-bold">Total on Wire: 94 B</span>
          </div>
        </div>

        <!-- Economic Calculation for 50k Devices -->
        <div class="p-4 bg-zinc-950 border border-cyan-500/20 rounded-lg">
          <div class="flex items-center justify-between">
            <span class="text-xs font-semibold text-zinc-300">50,000 Device Fleet Monthly Impact (30s interval):</span>
            <span id="proto-monthly-bill" class="text-base font-mono font-bold text-emerald-400">$6,591 / month</span>
          </div>
        </div>
      </div>
    `;
    updateProtocolSim();
  } else if (m.id === 4) {
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Kafka Partitioning & Consumer Lag Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Distributed Queue Model</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Simulate burst ingestion rates against Kafka partitions and consumer workers. Observe queue depth, rebalancing, and consumer lag.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Ingestion Rate (msg/s):</span>
              <span id="kafka-val-rate" class="text-cyan-400 font-mono font-bold">12,000</span>
            </div>
            <input type="range" id="kafka-rate" min="1000" max="30000" step="1000" value="12000" oninput="updateKafkaSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Kafka Partitions:</span>
              <span id="kafka-val-parts" class="text-cyan-400 font-mono font-bold">8</span>
            </div>
            <input type="range" id="kafka-parts" min="1" max="16" step="1" value="8" oninput="updateKafkaSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Consumer Workers:</span>
              <span id="kafka-val-workers" class="text-cyan-400 font-mono font-bold">6</span>
            </div>
            <input type="range" id="kafka-workers" min="1" max="16" step="1" value="6" oninput="updateKafkaSim()" class="w-full sim-slider">
          </div>
        </div>

        <div id="kafka-partitions-vis" class="grid grid-cols-4 sm:grid-cols-8 gap-2">
          <!-- Partition boxes injected -->
        </div>

        <div id="kafka-status-box" class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300">
          <!-- Dynamic status -->
        </div>
      </div>
    `;
    updateKafkaSim();
  } else if (m.id === 5) {
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Streaming Window Semantics (Tumbling vs Sliding)</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Flink / Kafka Streams Model</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Watch live event streams flow into 10-second Tumbling vs 10-second Sliding (5s slide) windows. Observe trigger emission events.</p>
        </div>

        <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg flex items-center justify-between">
          <div>
            <span class="text-xs text-zinc-400 block">Simulation Clock:</span>
            <span id="stream-clock" class="text-xl font-mono font-bold text-cyan-400">T + 00:00s</span>
          </div>
          <button id="btn-stream-engine" onclick="toggleStreamEngine()" class="px-4 py-2 rounded-lg text-xs font-semibold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
            ▶ Start Stream Ticks
          </button>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg space-y-2">
            <span class="text-xs font-bold text-indigo-400 uppercase">Tumbling Window (10s non-overlapping)</span>
            <div id="tumbling-window-box" class="h-28 bg-zinc-900 rounded p-2 overflow-y-auto font-mono text-[11px] text-zinc-400">
              Awaiting window close at 10s...
            </div>
          </div>

          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg space-y-2">
            <span class="text-xs font-bold text-cyan-400 uppercase">Sliding Window (10s window, 5s slide)</span>
            <div id="sliding-window-box" class="h-28 bg-zinc-900 rounded p-2 overflow-y-auto font-mono text-[11px] text-zinc-400">
              Awaiting moving slide at 5s...
            </div>
          </div>
        </div>
      </div>
    `;
  } else if (m.id === 6) {
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Dual-Bank A/B Flash OTA & Rollback State Machine</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Interactive Bootloader FSM</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Step through cryptographic signature verification, partition swap, and simulate an automatic watchdog rollback under an injected crash.</p>
        </div>

        <!-- Flash Partitions Status -->
        <div class="grid grid-cols-2 gap-4">
          <div id="bank-a-card" class="p-4 bg-zinc-950 border-2 border-emerald-500/60 rounded-xl space-y-2">
            <div class="flex justify-between items-center">
              <span class="text-xs font-bold font-mono text-emerald-400">BANK A (Active Golden)</span>
              <span class="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse"></span>
            </div>
            <div class="text-sm font-mono text-white" id="bank-a-ver">Firmware: v1.2.0</div>
            <div class="text-[11px] text-zinc-400">Status: Verified Bootable</div>
          </div>

          <div id="bank-b-card" class="p-4 bg-zinc-950 border border-zinc-800 rounded-xl space-y-2">
            <div class="flex justify-between items-center">
              <span class="text-xs font-bold font-mono text-zinc-400">BANK B (Inactive / Target)</span>
              <span class="w-2.5 h-2.5 rounded-full bg-zinc-600"></span>
            </div>
            <div class="text-sm font-mono text-zinc-400" id="bank-b-ver">Firmware: EMPTY</div>
            <div class="text-[11px] text-zinc-500">Status: Idle</div>
          </div>
        </div>

        <!-- Interactive FSM Steps -->
        <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg space-y-3">
          <span class="text-xs font-semibold text-zinc-400 block uppercase">Execute OTA Upgrade Sequence:</span>
          <div class="flex flex-wrap gap-2">
            <button onclick="stepOta(1)" id="ota-step-1" class="px-3 py-1.5 rounded bg-zinc-800 hover:bg-zinc-700 text-xs text-zinc-200">
              1. Download & Write to Inactive Bank
            </button>
            <button onclick="stepOta(2)" id="ota-step-2" disabled class="px-3 py-1.5 rounded bg-zinc-850 text-xs text-zinc-500 cursor-not-allowed">
              2. Verify SHA-256 & ECDSA Signature
            </button>
            <button onclick="stepOta(3)" id="ota-step-3" disabled class="px-3 py-1.5 rounded bg-zinc-850 text-xs text-zinc-500 cursor-not-allowed">
              3. Set Boot Flag & Reboot
            </button>
            <button onclick="stepOta(4, false)" id="ota-step-4-pass" disabled class="px-3 py-1.5 rounded bg-zinc-850 text-xs text-zinc-500 cursor-not-allowed">
              4. Watchdog PASS (Commit)
            </button>
            <button onclick="stepOta(4, true)" id="ota-step-4-fail" disabled class="px-3 py-1.5 rounded bg-zinc-850 text-xs text-zinc-500 cursor-not-allowed text-rose-400">
              4. Inject Kernel Crash (Test Rollback!)
            </button>
          </div>
          <div id="ota-console" class="p-3 bg-zinc-900 rounded font-mono text-xs text-cyan-300">
            System ready. Click step 1 to initiate OTA download of v1.3.0.
          </div>
        </div>
      </div>
    `;
  } else if (m.id === 7) {
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Edge Fleet Rolling Canary Rollout Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">GitOps & SRE</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Roll out v2.0 across 25 edge gateways in 3 waves. Inject a synthetic failure to trigger automated Prometheus canary abort.</p>
        </div>

        <div class="flex items-center space-x-3 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <button onclick="startCanaryRollout(false)" class="px-4 py-2 rounded-lg text-xs font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
            ▶ Deploy Healthy Canary (100% Success)
          </button>
          <button onclick="startCanaryRollout(true)" class="px-4 py-2 rounded-lg text-xs font-semibold bg-rose-500/20 text-rose-300 border border-rose-500/30">
            ⚠ Deploy Faulty Canary (Test Auto-Rollback)
          </button>
        </div>

        <div class="space-y-2">
          <div class="flex justify-between text-xs text-zinc-400 font-mono">
            <span>25 Edge Gateways (Industrial Nodes):</span>
            <span id="canary-status-text">Ready to deploy</span>
          </div>
          <div id="canary-grid" class="grid grid-cols-5 sm:grid-cols-10 md:grid-cols-12 gap-2">
            <!-- 25 node boxes -->
          </div>
        </div>
      </div>
    `;
    renderCanaryGrid();
  } else if (m.id === 8) {
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Federated Learning (FedAvg) Edge Anomaly Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Privacy-Preserving Edge AI</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">5 semiconductor plants train local vibration anomaly models on private data. Inspect weight aggregation and model loss convergence.</p>
        </div>

        <div class="flex items-center justify-between p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <span class="text-xs text-zinc-400 block">Current Federated Round:</span>
            <span id="fed-round-text" class="text-xl font-mono font-bold text-cyan-400">Round 0 (Untrained)</span>
          </div>
          <button onclick="stepFedAvgSim()" class="px-4 py-2 rounded-lg text-xs font-semibold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
            ▶ Run Federated Round (FedAvg)
          </button>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-5 gap-3" id="fed-plants-grid">
          <!-- 5 plants injected -->
        </div>

        <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg space-y-2">
          <span class="text-xs font-mono text-zinc-400 uppercase">Global Aggregated Model Loss Curve:</span>
          <div id="fed-loss-log" class="p-3 bg-zinc-900 rounded font-mono text-xs text-emerald-400 h-28 overflow-y-auto">
            Ready to train. Click 'Run Federated Round' to begin local gradient steps.
          </div>
        </div>
      </div>
    `;
    renderFedPlants();
  } else if (m.id === 9) {
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Green IoT Micro-Power Energy Harvesting Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Net-Zero Energy Modeling</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Adjust solar illuminance (Lux), sleep current, and transmission burst duty cycle. Calculate 10-year energy self-sustainability.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Solar Illuminance:</span>
              <span id="green-val-lux" class="text-cyan-400 font-mono font-bold">500 Lux</span>
            </div>
            <input type="range" id="green-lux" min="50" max="2000" step="50" value="500" oninput="updateGreenIotSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Sleep Current (&mu;A):</span>
              <span id="green-val-sleep" class="text-cyan-400 font-mono font-bold">15 &mu;A</span>
            </div>
            <input type="range" id="green-sleep" min="2" max="100" step="1" value="15" oninput="updateGreenIotSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">TX Burst Interval (min):</span>
              <span id="green-val-interval" class="text-cyan-400 font-mono font-bold">15 min</span>
            </div>
            <input type="range" id="green-interval" min="1" max="60" step="1" value="15" oninput="updateGreenIotSim()" class="w-full sim-slider">
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
            <span class="text-[11px] text-zinc-500 uppercase block mb-1">Solar Harvester Inflow</span>
            <span id="green-inflow" class="text-xl font-bold font-mono text-emerald-400">+125 &mu;W</span>
          </div>
          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
            <span class="text-[11px] text-zinc-500 uppercase block mb-1">Average Consumption Outflow</span>
            <span id="green-outflow" class="text-xl font-bold font-mono text-rose-400">-58 &mu;W</span>
          </div>
          <div class="p-4 bg-zinc-950 border border-cyan-500/30 rounded-lg">
            <span class="text-[11px] text-cyan-400 uppercase block mb-1">Energy Balance</span>
            <span id="green-balance" class="text-xl font-bold font-mono text-cyan-300">NET POSITIVE (+67 &mu;W)</span>
          </div>
        </div>

        <!-- Capstone Master Topology Preview -->
        <div class="p-5 bg-zinc-950 border border-zinc-800 rounded-xl space-y-3">
          <span class="text-xs font-bold text-zinc-300 uppercase tracking-wider block">Capstone End-to-End Orchestrated Stack:</span>
          <div class="p-4 bg-zinc-900 rounded-lg font-mono text-xs text-zinc-300 space-y-2">
            <div class="text-cyan-400">Edge Layer: 25 Trainee Simulated Nodes (Modbus/Python)</div>
            <div class="pl-4 text-zinc-400">└─► Ingestion Tier: EMQX v5 Distributed Cluster (Port 1883/8883)</div>
            <div class="pl-8 text-indigo-400">└─► Streaming Pipeline: Apache Kafka (KRaft Mode, 12 Partitions)</div>
            <div class="pl-12 text-purple-400">└─► Device Management: ThingsBoard CE & FIWARE Orion-LD</div>
            <div class="pl-16 text-emerald-400">└─► Time-Series Engine: InfluxDB v2 (TSM, Retention 90d)</div>
            <div class="pl-20 text-amber-400">└─► Executive Dashboard: Grafana 10 (Alerts & Anomaly Panels)</div>
          </div>
        </div>
      </div>
    `;
    updateGreenIotSim();
  }
}

// --- SIMULATION LOGIC FUNCTIONS ---

// Module 1: TCO Calculator
function updateTcoSim() {
  const devices = parseInt(document.getElementById('tco-devices')?.value || 50000);
  const interval = parseInt(document.getElementById('tco-interval')?.value || 60);
  const bytes = parseInt(document.getElementById('tco-bytes')?.value || 250);

  document.getElementById('tco-val-devices').innerText = devices.toLocaleString();
  document.getElementById('tco-val-interval').innerText = interval + 's';
  document.getElementById('tco-val-bytes').innerText = bytes + ' B';

  const dailyMsgs = 86400 / interval;
  const monthlyMb = (devices * dailyMsgs * bytes * 30) / (1024 * 1024);
  const monthlyGb = monthlyMb / 1024;
  
  const cellularCost5Yr = devices * 0.85 * 60;
  const gatewaysNeeded = Math.ceil(devices / 2000);
  const loraCost5Yr = (gatewaysNeeded * 1200) + (gatewaysNeeded * 50 * 5);

  document.getElementById('tco-data-vol').innerText = Math.round(monthlyGb) + ' GB';
  document.getElementById('tco-cellular-cost').innerText = '$' + Math.round(cellularCost5Yr).toLocaleString();
  document.getElementById('tco-lora-cost').innerText = '$' + Math.round(loraCost5Yr).toLocaleString();

  const savings = cellularCost5Yr - loraCost5Yr;
  document.getElementById('tco-verdict').innerHTML = `
    <strong>Instructor Takeaway:</strong> For a fleet of ${devices.toLocaleString()} devices at ${interval}s reporting, 
    deploying a private LoRaWAN network saves <strong>$${Math.round(savings).toLocaleString()}</strong> over 5 years compared to public cellular SIMs.
  `;
}

// Module 2: Deadband
let networkOnline = true;
let deadbandInterval = null;
let deadbandRawCount = 0;
let deadbandSentCount = 0;
let deadbandSuppressedCount = 0;
let deadbandQueuedCount = 0;
let lastTemp = 65.0;

function toggleNetwork() {
  networkOnline = !networkOnline;
  const btn = document.getElementById('deadband-btn-net');
  if (networkOnline) {
    btn.className = "px-4 py-2 rounded-lg text-xs font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30";
    btn.innerText = "● Network ONLINE";
    // Drain queued
    if (deadbandQueuedCount > 0) {
      appendDeadbandLog(`>>> [RECONNECT] Network restored! Flushed ${deadbandQueuedCount} queued readings to MQTT broker!`, 'text-emerald-400');
      deadbandSentCount += deadbandQueuedCount;
      deadbandQueuedCount = 0;
      updateDeadbandStats();
    }
  } else {
    btn.className = "px-4 py-2 rounded-lg text-xs font-semibold bg-rose-500/20 text-rose-300 border border-rose-500/30";
    btn.innerText = "○ Network OFFLINE";
    appendDeadbandLog(`>>> [OUTAGE] Backhaul link down! Diverting traffic to SQLite WAL ring buffer.`, 'text-rose-400');
  }
}

function updateDeadbandSim() {
  const th = parseFloat(document.getElementById('deadband-thresh').value);
  document.getElementById('deadband-val-thresh').innerText = th.toFixed(1) + ' °C';
}

function startDeadbandStream() {
  const btn = document.getElementById('btn-stream-toggle');
  if (deadbandInterval) {
    clearInterval(deadbandInterval);
    deadbandInterval = null;
    btn.innerText = "▶ Resume Feed";
    return;
  }
  btn.innerText = "⏸ Pause Feed";

  deadbandInterval = setInterval(() => {
    deadbandRawCount++;
    const th = parseFloat(document.getElementById('deadband-thresh').value);
    const noise = (Math.random() - 0.5) * 0.4;
    const currentTemp = 65.0 + Math.sin(deadbandRawCount * 0.1) * 2.0 + noise;
    const delta = Math.abs(currentTemp - lastTemp);

    if (delta >= th) {
      lastTemp = currentTemp;
      if (networkOnline) {
        deadbandSentCount++;
        appendDeadbandLog(`[TX Live] T=${currentTemp.toFixed(2)}°C (Δ=${delta.toFixed(2)} ≥ ${th.toFixed(1)}) -> MQTT Published`, 'text-cyan-300');
      } else {
        deadbandQueuedCount++;
        appendDeadbandLog(`[Spool] T=${currentTemp.toFixed(2)}°C (Δ=${delta.toFixed(2)} ≥ ${th.toFixed(1)}) -> Buffered to SQLite (Queue: ${deadbandQueuedCount})`, 'text-amber-300');
      }
    } else {
      deadbandSuppressedCount++;
      appendDeadbandLog(`[Suppressed] T=${currentTemp.toFixed(2)}°C (Δ=${delta.toFixed(2)} < ${th.toFixed(1)}) -> Filtered at Edge`, 'text-zinc-500');
    }
    updateDeadbandStats();
  }, 250);
}

function appendDeadbandLog(msg, colorClass) {
  const log = document.getElementById('deadband-log');
  if (!log) return;
  const div = document.createElement('div');
  div.className = colorClass;
  div.innerText = msg;
  log.appendChild(div);
  log.scrollTop = log.scrollHeight;
  if (log.children.length > 50) log.removeChild(log.children[0]);
}

function updateDeadbandStats() {
  document.getElementById('deadband-raw').innerText = deadbandRawCount;
  document.getElementById('deadband-suppressed').innerText = deadbandSuppressedCount;
  document.getElementById('deadband-queued').innerText = deadbandQueuedCount;
  const pct = deadbandRawCount > 0 ? Math.round((deadbandSuppressedCount / deadbandRawCount) * 100) : 0;
  document.getElementById('deadband-saved').innerText = pct + '%';
}

// Module 3: Protocol & Serialization
function updateProtocolSim() {
  const fmt = document.getElementById('proto-format').value;
  const transport = document.getElementById('proto-transport').value;

  let payloadBytes = 40;
  if (fmt === 'json_pretty') payloadBytes = 314;
  else if (fmt === 'json_min') payloadBytes = 291;
  else if (fmt === 'cbor') payloadBytes = 62;
  else if (fmt === 'protobuf') payloadBytes = 40;

  let hdrBytes = 54;
  let tlsBytes = 40;
  if (transport === 'mqtt3') { hdrBytes = 54; tlsBytes = 40; }
  else if (transport === 'mqtt5') { hdrBytes = 28; tlsBytes = 40; }
  else if (transport === 'coap') { hdrBytes = 12; tlsBytes = 25; }
  else if (transport === 'http') { hdrBytes = 280; tlsBytes = 40; }

  const totalWire = payloadBytes + hdrBytes + tlsBytes;

  const pctPayload = Math.round((payloadBytes / totalWire) * 100);
  const pctHdr = Math.round((hdrBytes / totalWire) * 100);
  const pctTls = 100 - pctPayload - pctHdr;

  document.getElementById('bar-transport').style.width = pctHdr + '%';
  document.getElementById('bar-tls').style.width = pctTls + '%';
  document.getElementById('bar-payload').style.width = pctPayload + '%';

  document.getElementById('proto-breakdown-hdr').innerText = `Headers: ${hdrBytes + tlsBytes} B`;
  document.getElementById('proto-breakdown-payload').innerText = `Payload: ${payloadBytes} B`;
  document.getElementById('proto-breakdown-total').innerText = `Total on Wire: ${totalWire} B`;

  // 50,000 devices, 30s interval, $0.04/MB
  const dailyMB = (50000 * 2880 * totalWire) / (1024 * 1024);
  const monthlyCost = dailyMB * 30 * 0.04;
  document.getElementById('proto-monthly-bill').innerText = `$${Math.round(monthlyCost).toLocaleString()} / month`;
}

// Module 4: Kafka
function updateKafkaSim() {
  const rate = parseInt(document.getElementById('kafka-rate').value);
  const parts = parseInt(document.getElementById('kafka-parts').value);
  const workers = parseInt(document.getElementById('kafka-workers').value);

  document.getElementById('kafka-val-rate').innerText = rate.toLocaleString();
  document.getElementById('kafka-val-parts').innerText = parts;
  document.getElementById('kafka-val-workers').innerText = workers;

  const vis = document.getElementById('kafka-partitions-vis');
  let boxes = '';
  const ratePerPart = Math.round(rate / parts);
  const workerCapacity = 2500;
  const totalCapacity = workers * workerCapacity;
  const isLagging = rate > totalCapacity;

  for (let i = 0; i < parts; i++) {
    const isAssigned = i < workers;
    boxes += `
      <div class="p-2.5 rounded border text-center ${
        isLagging 
          ? 'bg-rose-950/30 border-rose-500/50 text-rose-300' 
          : isAssigned 
            ? 'bg-zinc-950 border-emerald-500/40 text-emerald-400' 
            : 'bg-zinc-950 border-zinc-800 text-zinc-500'
      }">
        <span class="text-[10px] block font-mono">P-${i}</span>
        <span class="text-xs font-bold font-mono">${ratePerPart}/s</span>
        <span class="text-[9px] block text-zinc-400">${isAssigned ? 'Worker ' + (i % workers) : 'UNASSIGNED'}</span>
      </div>
    `;
  }
  vis.innerHTML = boxes;

  const lagText = isLagging 
    ? `<span class="text-rose-400 font-bold">CRITICAL CONSUMER LAG:</span> Ingestion (${rate.toLocaleString()}/s) exceeds worker capacity (${totalCapacity.toLocaleString()}/s). Backpressure accumulating!`
    : `<span class="text-emerald-400 font-bold">HEALTHY STREAM:</span> ${workers} workers comfortably draining ${parts} partitions with zero consumer lag.`;
  document.getElementById('kafka-status-box').innerHTML = lagText;
}

// Module 5: Stream Windows
let streamTicker = null;
let streamTickSeconds = 0;

function toggleStreamEngine() {
  const btn = document.getElementById('btn-stream-engine');
  if (streamTicker) {
    clearInterval(streamTicker);
    streamTicker = null;
    btn.innerText = "▶ Resume Stream Ticks";
    return;
  }
  btn.innerText = "⏸ Pause Stream Ticks";

  streamTicker = setInterval(() => {
    streamTickSeconds++;
    document.getElementById('stream-clock').innerText = `T + 00:${streamTickSeconds < 10 ? '0' : ''}${streamTickSeconds}s`;

    // Tumbling emit every 10s
    if (streamTickSeconds % 10 === 0) {
      const tbox = document.getElementById('tumbling-window-box');
      const avg = (65 + Math.random() * 2).toFixed(2);
      tbox.innerHTML += `<div class="text-cyan-300">[Emit @ ${streamTickSeconds}s] Window [${streamTickSeconds-10}s - ${streamTickSeconds}s]: Avg=${avg}°C (Count=100)</div>`;
      tbox.scrollTop = tbox.scrollHeight;
    }

    // Sliding emit every 5s
    if (streamTickSeconds >= 10 && streamTickSeconds % 5 === 0) {
      const sbox = document.getElementById('sliding-window-box');
      const avg = (65 + Math.random() * 2).toFixed(2);
      sbox.innerHTML += `<div class="text-emerald-300">[Slide @ ${streamTickSeconds}s] Window [${streamTickSeconds-10}s - ${streamTickSeconds}s]: MovAvg=${avg}°C</div>`;
      sbox.scrollTop = sbox.scrollHeight;
    }
  }, 500);
}

// Module 6: OTA FSM
let otaStep = 0;
function stepOta(step, injectCrash = false) {
  const consoleBox = document.getElementById('ota-console');
  if (step === 1) {
    document.getElementById('bank-b-ver').innerText = "Firmware: v1.3.0 (Writing...)";
    consoleBox.innerText = "Step 1 PASS: Written 482,192 bytes to Inactive Bank B. Awaiting cryptographic check.";
    document.getElementById('ota-step-1').disabled = true;
    document.getElementById('ota-step-2').disabled = false;
    document.getElementById('ota-step-2').className = "px-3 py-1.5 rounded bg-cyan-600 hover:bg-cyan-500 text-xs text-white";
  } else if (step === 2) {
    consoleBox.innerText = "Step 2 PASS: SHA-256 digest match (e3b0c442...). ECDSA P-256 Signature verified against Hardware Root of Trust!";
    document.getElementById('ota-step-2').disabled = true;
    document.getElementById('ota-step-3').disabled = false;
    document.getElementById('ota-step-3').className = "px-3 py-1.5 rounded bg-cyan-600 hover:bg-cyan-500 text-xs text-white";
  } else if (step === 3) {
    consoleBox.innerText = "Step 3 PASS: Swapped boot flag in Non-Volatile Storage (NVS). Next boot will target Bank B with 5000ms watchdog timer.";
    document.getElementById('ota-step-3').disabled = true;
    document.getElementById('ota-step-4-pass').disabled = false;
    document.getElementById('ota-step-4-pass').className = "px-3 py-1.5 rounded bg-emerald-600 hover:bg-emerald-500 text-xs text-white";
    document.getElementById('ota-step-4-fail').disabled = false;
    document.getElementById('ota-step-4-fail').className = "px-3 py-1.5 rounded bg-rose-600 hover:bg-rose-500 text-xs text-white";
  } else if (step === 4) {
    if (injectCrash) {
      consoleBox.innerHTML = "<span class='text-rose-400'>CRASH SIMULATED! Watchdog timer expired. Bootloader reverted active flag to Bank A! Device operational on golden v1.2.0. Bricking prevented.</span>";
      document.getElementById('bank-a-card').className = "p-4 bg-zinc-950 border-2 border-emerald-500/60 rounded-xl space-y-2";
      document.getElementById('bank-b-card').className = "p-4 bg-zinc-950 border border-rose-500/50 rounded-xl space-y-2";
    } else {
      consoleBox.innerHTML = "<span class='text-emerald-400'>SUCCESS! Hardware self-tests passed. Bootloader permanently committed Bank B as Active Golden v1.3.0.</span>";
      document.getElementById('bank-b-card').className = "p-4 bg-zinc-950 border-2 border-emerald-500/60 rounded-xl space-y-2";
      document.getElementById('bank-a-card').className = "p-4 bg-zinc-950 border border-zinc-800 rounded-xl space-y-2";
    }
  }
}

// Module 7: Canary
function renderCanaryGrid() {
  const grid = document.getElementById('canary-grid');
  if (!grid) return;
  let html = '';
  for (let i = 1; i <= 25; i++) {
    html += `
      <div id="canary-node-${i}" class="p-2 rounded bg-zinc-950 border border-zinc-800 text-center font-mono text-[10px]">
        <span class="block text-zinc-500">GW-${i < 10 ? '0' : ''}${i}</span>
        <span class="font-bold text-zinc-300">v1.4</span>
      </div>
    `;
  }
  grid.innerHTML = html;
}

function startCanaryRollout(withCrash) {
  const status = document.getElementById('canary-status-text');
  status.innerText = "Deploying Wave 1 (Canary 10% = 3 nodes)...";

  // Wave 1: 3 nodes
  for (let i = 1; i <= 3; i++) {
    const el = document.getElementById(`canary-node-${i}`);
    if (el) {
      el.className = "p-2 rounded bg-cyan-950/40 border border-cyan-500/60 text-center font-mono text-[10px]";
      el.innerHTML = `<span class="block text-cyan-400">GW-${i < 10 ? '0' : ''}${i}</span><span class="font-bold text-cyan-200">v2.0</span>`;
    }
  }

  setTimeout(() => {
    if (withCrash) {
      // Crash node 2
      const el2 = document.getElementById('canary-node-2');
      if (el2) {
        el2.className = "p-2 rounded bg-rose-950/60 border border-rose-500 text-center font-mono text-[10px] animate-pulse";
        el2.innerHTML = `<span class="block text-rose-400">GW-02</span><span class="font-bold text-rose-200">PANIC</span>`;
      }
      status.innerHTML = "<span class='text-rose-400 font-bold'>PROMETHEUS ALERT: Error rate spike >0.5%! Automatic Canary Abort & Instant Rollback triggered.</span>";
      setTimeout(() => renderCanaryGrid(), 2000);
    } else {
      status.innerText = "Wave 1 verified. Advancing to Wave 2 (25% = 6 nodes)...";
      for (let i = 4; i <= 9; i++) {
        const el = document.getElementById(`canary-node-${i}`);
        if (el) {
          el.className = "p-2 rounded bg-cyan-950/40 border border-cyan-500/60 text-center font-mono text-[10px]";
          el.innerHTML = `<span class="block text-cyan-400">GW-${i < 10 ? '0' : ''}${i}</span><span class="font-bold text-cyan-200">v2.0</span>`;
        }
      }
      setTimeout(() => {
        status.innerText = "Wave 2 verified. Advancing to General Rollout (100% = 25 nodes)...";
        for (let i = 1; i <= 25; i++) {
          const el = document.getElementById(`canary-node-${i}`);
          if (el) {
            el.className = "p-2 rounded bg-emerald-950/40 border border-emerald-500/60 text-center font-mono text-[10px]";
            el.innerHTML = `<span class="block text-emerald-400">GW-${i < 10 ? '0' : ''}${i}</span><span class="font-bold text-emerald-200">v2.0</span>`;
          }
        }
        status.innerHTML = "<span class='text-emerald-400 font-bold'>Canary Rollout Completed Successfully across all 25 gateways!</span>";
      }, 1500);
    }
  }, 1200);
}

// Module 8: Federated Learning
let fedRound = 0;
let globalModelWeight = 0.85;

function renderFedPlants() {
  const grid = document.getElementById('fed-plants-grid');
  if (!grid) return;
  const plants = [
    { name: "Munich Fab", samples: "12,000", w: "0.82" },
    { name: "Austin Fab", samples: "8,500", w: "0.88" },
    { name: "Hsinchu Fab", samples: "24,000", w: "0.84" },
    { name: "Singapore", samples: "16,000", w: "0.86" },
    { name: "Dresden Fab", samples: "9,500", w: "0.83" },
  ];
  grid.innerHTML = plants.map((p, idx) => `
    <div id="plant-card-${idx}" class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-center font-mono space-y-1">
      <span class="text-xs font-bold text-indigo-400 block">${p.name}</span>
      <span class="text-[10px] text-zinc-500 block">${p.samples} samples</span>
      <span id="plant-w-${idx}" class="text-xs text-zinc-300 font-bold">W: ${p.w}</span>
    </div>
  `).join('');
}

function stepFedAvgSim() {
  fedRound++;
  document.getElementById('fed-round-text').innerText = `Round ${fedRound} (FedAvg Complete)`;

  const target = 0.55;
  const lr = 0.25;
  globalModelWeight = globalModelWeight - lr * (globalModelWeight - target);
  const loss = Math.abs(globalModelWeight - target);

  for (let i = 0; i < 5; i++) {
    const localW = (globalModelWeight + (Math.random() - 0.5) * 0.04).toFixed(4);
    const el = document.getElementById(`plant-w-${i}`);
    if (el) el.innerText = `W: ${localW}`;
  }

  const log = document.getElementById('fed-loss-log');
  log.innerHTML += `<div>[Round ${fedRound}] Aggregated Weight = ${globalModelWeight.toFixed(4)} | Fleet Anomaly Loss = ${loss.toFixed(4)}</div>`;
  log.scrollTop = log.scrollHeight;
}

// Module 9: Green IoT
function updateGreenIotSim() {
  const lux = parseInt(document.getElementById('green-lux')?.value || 500);
  const sleepUA = parseInt(document.getElementById('green-sleep')?.value || 15);
  const intervalMin = parseInt(document.getElementById('green-interval')?.value || 15);

  document.getElementById('green-val-lux').innerText = lux + ' Lux';
  document.getElementById('green-val-sleep').innerText = sleepUA + ' µA';
  document.getElementById('green-val-interval').innerText = intervalMin + ' min';

  // Solar harvest: ~0.25 uW per Lux on small 10cm2 cell
  const harvestUW = Math.round(lux * 0.25);
  // Sleep power: 3.3V * sleepUA
  const sleepPowerUW = Math.round(3.3 * sleepUA);
  // TX burst: 80mA * 3.3V * 0.1s / (intervalMin * 60)
  const txAvgPowerUW = Math.round((80000 * 3.3 * 0.1) / (intervalMin * 60));
  const totalOutflowUW = sleepPowerUW + txAvgPowerUW;

  document.getElementById('green-inflow').innerText = `+${harvestUW} µW`;
  document.getElementById('green-outflow').innerText = `-${totalOutflowUW} µW`;

  const balance = harvestUW - totalOutflowUW;
  const balEl = document.getElementById('green-balance');
  if (balance >= 0) {
    balEl.className = "text-xl font-bold font-mono text-emerald-400";
    balEl.innerText = `NET POSITIVE (+${balance} µW)`;
  } else {
    balEl.className = "text-xl font-bold font-mono text-rose-400";
    balEl.innerText = `DEFICIT (${balance} µW)`;
  }
}

// --- UTILITIES ---

function togglePredictReveal(elementId, btn) {
  const el = document.getElementById(elementId);
  if (el) {
    if (el.classList.contains('hidden')) {
      el.classList.remove('hidden');
      btn.innerText = "Hide Instructor Answer ▲";
    } else {
      el.classList.add('hidden');
      btn.innerText = "Show Instructor Answer & Rationale ▼";
    }
  }
}

function setLabMode(mode) {
  currentLabMode = mode;
  const btnV = document.getElementById('mode-virtual');
  const btnP = document.getElementById('mode-physical');

  if (mode === 'virtual') {
    btnV.className = "px-2.5 py-1 rounded font-medium transition-all bg-cyan-500/20 text-cyan-300 border border-cyan-500/30";
    btnP.className = "px-2.5 py-1 rounded font-medium transition-all text-zinc-400 hover:text-zinc-200";
  } else {
    btnP.className = "px-2.5 py-1 rounded font-medium transition-all bg-amber-500/20 text-amber-300 border border-amber-500/30";
    btnV.className = "px-2.5 py-1 rounded font-medium transition-all text-zinc-400 hover:text-zinc-200";
  }
  if (currentTab === 'lab') {
    setTab('lab');
  }
}

function toggleModuleComplete(id) {
  if (completedModules.has(id)) {
    completedModules.delete(id);
  } else {
    completedModules.add(id);
  }
  updateCohortProgress();
  renderSidebar();
  renderModule(id);
}

function updateCohortProgress() {
  const count = completedModules.size;
  const total = MODULES_DATA.length;
  const pct = Math.round((count / total) * 100);

  const bar = document.getElementById('cohort-progress-bar');
  const txt = document.getElementById('cohort-progress-text');
  if (bar) bar.style.width = pct + '%';
  if (txt) txt.innerText = `${count}/${total} Completed`;
}

function copyToClipboard(text) {
  navigator.clipboard.writeText(text).then(() => {
    const toast = document.getElementById('toast');
    toast.classList.remove('opacity-0');
    setTimeout(() => toast.classList.add('opacity-0'), 2200);
  });
}

// Initialize on DOM load
window.addEventListener('DOMContentLoaded', initApp);
""")

print("app.js successfully generated.")
