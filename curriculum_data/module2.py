"""
Module 2: Architecture, Edge Computing, and Frameworks
Perception-to-Cloud architecture, microcontroller firmware, RTOS, edge gateways, protocol translation, and deadband filtering.
"""

MODULE_2 = {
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
                "content": """Every industrial IoT system can be decomposed into three primary operational tiers:

1. Perception Layer (The Senses & Muscles):
Composed of physical transducers (temperature, pressure, vibration, flow, chemical sensors) and actuators (solenoids, relays, Variable Frequency Drives). Operates at the physical electrical interface (analog 4-20mA current loops, 0-10V signals, I2C, SPI, RS-485 Modbus). Firmware at this tier must be hard real-time and deterministic.

2. Network & Edge Gateway Layer (The Nervous System & Local Brain):
Acts as the bridge between constrained field buses and modern IP networks. Typical hardware: Industrial PCs (IPCs), Raspberry Pi CM4, Advantech edge computers running embedded Linux. Responsibilities:
• Physical protocol translation (e.g., Modbus RTU serial packets converted to MQTT JSON/Protobuf).
• Data filtering and edge analytics (deadband compression, anomaly detection).
• Offline persistence: Storing telemetry in local flash during network outages and replaying upon reconnect.

3. Application & Enterprise Layer (The Cloud Cerebrum):
Centralized cloud infrastructure (EMQX, Kafka, InfluxDB, Grafana, ERP/MES platforms). Responsible for cross-fleet machine learning, long-term historical storage, business intelligence, and remote fleet management.""",
                "formula": "Latency_EndToEnd = Latency_Perception + Latency_EdgeCompute + Latency_WAN + Latency_CloudIngress"
            },
            {
                "heading": "2. Microcontroller Firmware Mechanics: Interrupts, Watchdogs, and Volatile Memory",
                "content": """Writing reliable embedded C/C++ firmware requires understanding hardware mechanics that web developers rarely encounter:

1. Interrupt Service Routines (ISRs):
When an external event occurs (e.g., a fluid pulse or a vibration threshold breached), the hardware pin triggers an interrupt. The CPU immediately suspends its current code, pushes registers to the stack, and executes the ISR function.
• Rule 1: ISRs must be blindingly fast (<10 microseconds). Never perform floating-point math, print log messages, or allocate memory inside an ISR.
• Rule 2: Pass data from the ISR to the main loop using ring buffers or RTOS queues.

2. The 'volatile' Keyword:
Compilers aggressively optimize code. If a variable is checked in a while-loop but never modified by that loop, the compiler will cache the variable in a CPU register. However, if that variable is modified by an ISR (or hardware register), the cached value is stale! Declaring the variable as 'volatile' forces the CPU to re-read the variable directly from physical RAM on every single access.

3. Hardware Watchdog Timer (WDT):
Unmanned microcontrollers can lock up due to electrostatic discharge (ESD), cosmic radiation bit-flips, or software deadlocks. A Watchdog Timer is an independent hardware counter. The firmware must regularly 'feed' or 'kick' the watchdog (e.g., every 1,000 ms). If the firmware deadlocks and fails to feed the watchdog, the hardware timer expires and forces an immediate physical hardware reset of the microcontroller.""",
                "code": """// Embedded C: ISR, Volatile Flag, and Hardware Watchdog
volatile bool g_sensor_alert = false; // Must be volatile!

void IRAM_ATTR sensor_isr_handler(void* arg) {
    g_sensor_alert = true; // Fast ISR: Just flip a flag and exit
}

void app_main(void) {
    esp_task_wdt_init(2, true); // Initialize 2-second Watchdog Timer
    esp_task_wdt_add(NULL);     // Subscribe current task to WDT
    
    while(1) {
        if (g_sensor_alert) {
            process_critical_sensor_event();
            g_sensor_alert = false;
        }
        
        esp_task_wdt_reset(); // 'Feed the dog' to prevent hardware reboot
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}"""
            },
            {
                "heading": "3. Operating Systems at the Edge: FreeRTOS vs. Embedded Linux",
                "content": """Choosing the software runtime on edge hardware:

FreeRTOS (Real-Time Operating System):
• Footprint: Requires only ~10 KB of Flash and ~1 KB of RAM.
• Scheduling: Preemptive priority-based scheduler. When a Priority 5 task becomes unblocked, the CPU context-switches within 2 microseconds, guaranteeing deterministic real-time execution.
• Target: Microcontrollers (ESP32, STM32, Nordic nRF52).

Embedded Linux (Yocto, Debian, Ubuntu Core):
• Footprint: Requires at least 256 MB of RAM and 1 GB of storage.
• Scheduling: Completely fair scheduler (CFS) designed for overall throughput, not hard microsecond determinism.
• Capability: Full POSIX networking, multi-threading, containerization (Docker, containerd), Python, Node.js, and complex local database engines.
• Target: Gateways, Industrial PCs, and Edge AI servers.""",
                "formula": "Deterministic Response Time (FreeRTOS) < 5 µs   vs   Non-Deterministic Jitter (Linux) 1 ms - 50 ms"
            },
            {
                "heading": "4. Gateway Mechanics: Industrial Protocol Translation (Modbus to MQTT)",
                "content": """Industrial automation relies on Modbus, a master-slave protocol created by Modicon in 1979. Modbus has zero concept of JSON, strings, topics, or timestamps; it only understands raw 16-bit integer registers:
• Discrete Inputs (Read-only 1-bit coils)
• Coils (Read-write 1-bit relays)
• Input Registers (Read-only 16-bit integers, e.g., analog sensors)
• Holding Registers (Read-write 16-bit integers, e.g., configuration setpoints)

An Edge Gateway executes protocol translation:
1. Master Polling: Polls slave devices over RS-485 serial at 10 Hz using Modbus Function Code 03 (Read Holding Registers).
2. Decoding: Reads two contiguous 16-bit registers (e.g., 0x41C8 and 0x0000), swaps bytes if endianness differs, and unpacks them into an IEEE 754 32-bit floating-point value (e.g., 25.0°C).
3. Payload Formatting: Serializes the measurement into JSON or Protobuf.
4. Transmission: Publishes the formatted message to an MQTT broker under an organized topic hierarchy: 'factory/line1/machine03/temperature'.""",
                "code": """# Python Edge Protocol Translation: Modbus RTU to MQTT
import struct

def modbus_to_temperature(reg_high, reg_low):
    # Pack two 16-bit integers into 4 bytes, then unpack as 32-bit float (Big-Endian)
    raw_bytes = struct.pack('>HH', reg_high, reg_low)
    temperature_celsius = struct.unpack('>f', raw_bytes)[0]
    return round(temperature_celsius, 2)

# Example: Modbus Registers [16840, 0] -> 25.0 °C
temp = modbus_to_temperature(0x41C8, 0x0000)
print(f"Decoded Industrial Sensor: {temp} °C")"""
            },
            {
                "heading": "5. Edge Resilience: Deadband Filtering and Store-and-Forward Spooling",
                "content": """Connecting industrial equipment directly to the cloud without edge data processing creates two fatal failure modes: network saturation and data loss during WAN blackouts.

1. Deadband Filtering:
In industrial monitoring, a motor running smoothly might hover between 65.1°C and 65.2°C for hours. Publishing 10 samples per second sends 36,000 identical readings per hour, wasting bandwidth, storage, and cloud ingress costs.
• Absolute Deadband: A new reading is only published if the change exceeds an absolute threshold: |Current_Val - Last_Published_Val| > ε.
• Percentage Deadband: A new reading is only published if: |Current_Val - Last_Published_Val| / Last_Published_Val > Threshold_Pct.
• Heartbeat: To guarantee the sensor has not died, a forced transmission is made every 15 minutes even if the value has not changed.
Deadband filtering routinely reduces network bandwidth consumption by 85% to 95%!

2. Store-and-Forward Spooling (SQLite WAL Mode):
Industrial cellular links drop regularly due to weather, base station maintenance, or site interference. 
The edge gateway must never drop packets during an outage. Instead, readings are spooled into a local embedded SQLite database operating in Write-Ahead Logging (WAL) mode. WAL mode enables concurrent reading and writing without database locks. When cellular connectivity recovers, an asynchronous worker thread flushes the spooled backlog in chronological order with leaky-bucket rate limiting to prevent overwhelming the cloud broker.""",
                "code": """-- SQLite Write-Ahead Logging (WAL) Setup for Edge Gateway Spooling
PRAGMA journal_mode = WAL;
PRAGMA synchronous = NORMAL;

CREATE TABLE IF NOT EXISTS telemetry_spool (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    topic TEXT NOT NULL,
    payload BLOB NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    delivered INTEGER DEFAULT 0
);

CREATE INDEX IF NOT EXISTS idx_spool_undelivered ON telemetry_spool(delivered, id);"""
            }
        ],
        "caseStudy": {
            "title": "Heavy Machinery Hydraulic Pump Monitoring: The Cold-Weather Failure",
            "scenario": "An open-pit mining corporation deployed IoT gateways on 120 heavy hydraulic excavators in northern Canada to monitor hydraulic fluid pressure and temperature at 20 Hz to detect cavitation and pump blowouts.",
            "problem": "During the first winter, cellular connectivity dropped frequently due to remote geography. The edge gateways buffers ran out of memory, crashing the Linux OS. Worse, when cellular reconnected, all 120 excavators flooded the central MQTT broker with 10 million buffered messages simultaneously, causing a cascading Denial-of-Service crash of the cloud ingestion tier.",
            "architecture": """1. Edge Deadband Filtering: Implemented a 1.5% deadband filter on hydraulic pressure and a 0.5°C deadband on temperature, cutting data volume from 20 Hz to an average of 0.8 Hz.
2. Local Spooling: Replaced in-memory Python queues with an embedded SQLite database using WAL mode on an industrial-grade pSLC microSD card (rated for -40°C to +85°C and 100,000 write cycles).
3. Leaky-Bucket Rate Limiter: When cellular connectivity re-established, the replay queue was capped at 15 messages/second per vehicle with randomized exponential backoff jitter.""",
            "outcome": "Cellular data costs fell by 91%. Zero data points were lost during 72-hour winter cellular blackouts, and the cloud broker handled post-outage reconnection without any CPU spikes."
        },
        "workedExample": {
            "title": "Bandwidth Reduction & Edge Spooling Sizing Calculation",
            "problem": "An industrial pump sensor samples pressure at 10 Hz (10 samples/sec). Each raw JSON payload is 150 bytes. (a) Calculate the daily data volume without filtering. (b) If a deadband filter suppresses 88% of steady-state readings, calculate the new daily data volume. (c) If a WAN outage lasts 48 hours, calculate the required local storage capacity for the spooling buffer.",
            "stepByStepSolution": """Step 1: Calculate Unfiltered Daily Data Volume
• Samples per day = 10 samples/sec × 86,400 sec/day = 864,000 samples/day.
• Unfiltered Data = 864,000 × 150 bytes = 129,600,000 bytes = 129.6 MB per day per pump.
• Over a fleet of 50 pumps: 50 × 129.6 MB = 6.48 GB per day (194.4 GB/month).

Step 2: Calculate Data Volume with 88% Deadband Suppression
• Transmitted Samples = 864,000 × (1.0 - 0.88) = 103,680 samples/day.
• Filtered Data = 103,680 × 150 bytes = 15,552,000 bytes = 15.55 MB per day per pump.
• Daily Bandwidth Reduction = 129.6 MB - 15.55 MB = 114.05 MB saved per pump (88% savings!).

Step 3: Calculate 48-Hour Spooling Buffer Storage Requirement
• Outage Duration = 48 hours = 2 days.
• In SQLite, each record incurs ~40 bytes of index and row overhead: 150 bytes + 40 bytes = 190 bytes/record.
• Spooled records in 48 hours = 2 days × 103,680 records/day = 207,360 records.
• Spool Size = 207,360 records × 190 bytes = 39,398,400 bytes ≈ 39.4 MB.

Step 4: Pedagogical Conclusion
An inexpensive 8 GB industrial SD card or eMMC flash memory provides ample headroom to buffer over 200 days of offline data, completely protecting the enterprise against extended cellular blackouts.""",
            "conclusion": "Deadband filtering slashes monthly cellular data bills by 88% while a compact 40 MB SQLite buffer guarantees zero data loss during multi-day network failures."
        }
    },
    "teacherNotes": {
        "eli5": "Deadband filtering is like having an assistant who only speaks when the numbers actually change. If the temperature is 70.1, 70.1, 70.2, 70.1, the assistant stays quiet. Only when the temperature jumps to 73.0 does the assistant shout: 'Hey, something happened!' Store-and-forward is like having an inbox on your desk: if the mail carrier doesn't show up because of a blizzard, you don't throw your letters in the trash; you stack them neatly in the box, and when the snow melts, you hand over the whole stack.",
        "icebreaker": "Ask the trainees: 'If your home smart thermostat checked the temperature 10 times every second and sent an SMS message to your phone every time it checked, what would happen?' They will laugh and say: 'My phone bill would be $5,000 and my battery would die in an hour.' Point out that this is exactly what bad IoT developers do when they don't implement edge deadband filtering.",
        "liveDemo": "Run the edge deadband script live on the projector: python3 labs/edge_deadband_gateway.py. Show the trainees the terminal output where 100 Modbus readings are generated, but only 12 packets are published because the deadband filter suppressed 88 redundant readings. Disconnect the network to show SQLite spooling the messages to disk.",
        "whiteboard": """DRAW THE EDGE GATEWAY ARCHITECTURE ON THE BOARD:

  [ Industrial Machine ] (480V Motor / Pump)
           |
      RS-485 Modbus RTU (Holding Registers 40001 - 40004)
           v
+-------------------------------------------------------+
| EDGE GATEWAY (Raspberry Pi CM4 / Industrial PC)      |
|                                                       |
|  [ Modbus Master Poller ] (10 Hz Serial Reader)       |
|            |                                          |
|            v                                          |
|  [ Deadband Filter ] --(Is |Delta| < 1.0%?)--> DISCARD|
|            | (Yes, Value Changed!)                    |
|            v                                          |
|  [ Network Monitor ]                                  |
|     ├── Online?  -----> [ MQTT Client ] -> 4G / Cloud |
|     └── Offline? -----> [ SQLite WAL Spool ] (Disk)   |
|                               | (When 4G Reconnects)  |
|                               +-----------------------+
+-------------------------------------------------------+""",
        "traps": [
            "The Busy-Wait Polling Trap: Writing 'while(1) { if(digitalRead(PIN) == HIGH) ... }' without sleep or interrupts. This drives CPU core utilization to 100%, generates massive heat, and burns battery power.",
            "The Corrupted Flash Memory Trap: Writing directly to raw flash sectors on consumer-grade SD cards inside an edge gateway. Frequent small writes wear out the flash blocks within 6 months, bricking the gateway. Always use industrial pSLC cards and SQLite WAL mode with RAM caching.",
            "The Memory Buffer Explosion Trap: Storing offline messages in an unbounded Python in-memory list (messages.append(data)). When the network is down for 3 days, Python consumes all RAM, triggers the Linux Out-Of-Memory (OOM) Killer, and crashes the gateway.",
            "The Big-Endian vs Little-Endian Trap: Modbus transmits 16-bit words. When reading a 32-bit float across two registers, if the manufacturer uses Little-Endian Byte Swap, reading 0x41C8 0x0000 might decode as NaN or 0.000000001 instead of 25.0°C."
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
                "Interrupt Service Routines (ISRs): Ultra-fast hardware event handlers (<10 µs execution limit).",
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
            "codeOrDiagram": "Modbus to MQTT Translation:\nModbus Holding Regs [0x41C8, 0x0000] (Slave 1, Reg 40001)\n                    |\n                    v (Gateway Struct Unpack IEEE 754 Float)\n           Float Value: 25.0 °C\n                    |\n                    v (MQTT Publish JSON Payload)\nTopic: \"factory/line1/pump01/telemetry\"\nPayload: {\"temp_c\": 25.0, \"timestamp\": 1792257000}",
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
            "codeOrDiagram": "Store-and-Forward Mechanics:\n[ Gateway Buffer ]\n  ├── WAN Online  -> Flush queue directly to MQTT broker\n  └── WAN Offline -> Spool to SQLite (PRAGMA journal_mode=WAL)\n\nUpon WAN Reconnect:\nStream buffered records at capped rate (e.g. 50 msgs/sec) with FIFO ordering.",
            "speakerNotes": "Wrap up Module 2. Stress that a production edge gateway must be resilient to power cuts and network drops. The system must never drop a data point."
        }
    ],
    "lab": {
        "title": "Industrial Modbus Translation, Deadband Filtering & SQLite Spooling",
        "overview": "Trainees run an edge gateway pipeline that samples synthetic Modbus RTU holding registers at 10 Hz, applies an edge deadband filter, simulates a WAN network failure, spools packets into an SQLite WAL database, and flushes them upon reconnection.",
        "topology": """[ Synthetic Modbus Machine ] ---> [ 10 Hz Edge Gateway ]\n                                        ├── Deadband Filter (88% drop)\n                                        └── SQLite WAL Spool Buffer\n                                                |\n                                                v (Flush upon reconnect)\n                                        [ EMQX Cloud Broker ]""",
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
}
