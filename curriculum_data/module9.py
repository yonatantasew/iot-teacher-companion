"""
Module 9: Governance, Strategy, and Capstone Project
Green IoT & Energy Harvesting, Post-Quantum Cryptography (PQC), Spectrum Regulations (ETSI/FCC), and End-to-End Capstone Production.
"""

MODULE_9 = {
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
                "content": """The global deployment of billions of battery-powered IoT devices presents a catastrophic environmental hazard if millions of toxic batteries must be replaced and landfilled every year. Green IoT engineering optimizes physical power consumption to achieve decade-long lifespans or battery-free perpetual operation.

The Power Duty-Cycle Principle:
Sensors do not need to be awake continuously. An environmental sensor waking up for 50 milliseconds once every 10 minutes operates at a Duty Cycle (D) of only 0.0083%:
D = T_active / (T_active + T_sleep)

Average Current Consumption:
I_avg = (I_active × D) + (I_sleep × (1 - D))

Peukert's Law and Battery Chemistry:
A common rookie mistake is assuming that a 3,000 mAh battery will deliver 300 mA for 10 hours. 
Peukert's Law dictates that the actual usable capacity of a battery decreases non-linearly as discharge current increases:
C_p = I^k × t   (where k is the Peukert constant, typically 1.1 to 1.3 for lithium chemistries).
High current pulses (e.g., a 250 mA cellular transmission spike) cause severe internal battery resistance voltage drops, triggering the microcontroller's brownout reset circuit even when significant chemical capacity remains! Solutions: Placing large low-ESR Supercapacitors in parallel with the battery to buffer high-current radio pulses.""",
                "formula": "Battery Life (Years) = Capacity (mAh) / [ I_{avg} (mA) × 8,760 hours/year ]   |   Peukert's Law: C_p = I^k · t"
            },
            {
                "heading": "2. Energy Harvesting: Perpetual Battery-Free IoT Nodes",
                "content": """Energy harvesting captures ambient energy from the physical environment to power microcontrollers and radios indefinitely:

1. Photovoltaic (Indoor & Outdoor Solar):
• Outdoor Sunlight: Produces 10 to 100 milliwatts per cm² (mW/cm²).
• Indoor Office Light (200 lux): Produces only 10 to 50 microwatts per cm² (µW/cm²). Requires specialized amorphous silicon solar cells optimized for fluorescent and LED spectrums.

2. Thermoelectric Generators (TEG / Seebeck Effect):
• Converts temperature differences (ΔT) between an industrial heat source (e.g., a 90°C steam pipe) and ambient air (25°C) into electrical voltage using thermocouple arrays. A ΔT of 30°C can generate 1 to 5 mW of continuous electrical power.

3. Piezoelectric Vibration Harvesting:
• Converts mechanical vibration from rotating motors or railway bridges into electrical charge using piezoelectric crystals (PZT). Optimized at the resonant mechanical frequency of the machine.

Power Management ICs (PMICs):
Ambient energy trickles in intermittently. Ultra-low power PMICs (e.g., Texas Instruments BQ25570) feature Maximum Power Point Tracking (MPPT) and cold-start circuitry that harvests energy down to 100 millivolts, storing energy in solid-state thin-film capacitors to power intermittent transmission bursts.""",
                "code": """// Embedded C: Ultra-Low Power Deep Sleep with External Interrupt Wake
#include "esp_sleep.h"

void enter_deep_sleep_until_event(uint64_t sleep_duration_us) {
    // 1. Isolate all GPIO pins to prevent current leakage
    esp_sleep_isolate_gpio_pins();
    
    // 2. Configure timer wake-up source
    esp_sleep_enable_timer_wakeup(sleep_duration_us);
    
    // 3. Configure external pulse wake-up (e.g. rain gauge reed switch)
    esp_sleep_enable_ext0_wakeup(GPIO_NUM_33, 1 /* High level */);
    
    // 4. Enter Deep Sleep (Current drops to 10 microamperes!)
    esp_deep_sleep_start();
}"""
            },
            {
                "heading": "3. Post-Quantum Cryptography (PQC): The Horizon of Quantum Threats",
                "content": """All modern IoT security (mTLS, RSA, and ECDSA) rests on the mathematical difficulty of factoring large prime numbers (RSA) or computing discrete logarithms on elliptic curves (ECDSA). 

Shor's Algorithm and the 'Harvest Now, Decrypt Later' Threat:
When a sufficiently large Cryptographically Relevant Quantum Computer (CRQC) is built, Peter Shor's quantum algorithm will solve discrete logarithms in polynomial time, instantly shattering RSA and ECC! State-sponsored adversaries are actively intercepting and storing encrypted IoT traffic today, planning to decrypt it a decade from now.

NIST Post-Quantum Cryptography (PQC) Standards (August 2024):
NIST finalized standardized quantum-resistant algorithms based on structured lattice mathematics:
• FIPS 203: ML-KEM (Module-Lattice Key Encapsulation Mechanism, based on Kyber) for public-key encryption and key exchange.
• FIPS 204: ML-DSA (Module-Lattice Digital Signature Algorithm, based on Dilithium) for cryptographic digital signatures.

The Constrained Silicon Impact:
PQC introduces massive memory challenges on 32-bit microcontrollers:
• ECDSA (Classical): Public Key = 64 bytes | Signature = 64 bytes.
• ML-DSA-44 (Post-Quantum): Public Key = 1,312 bytes | Signature = 2,420 bytes!
Transmitting a 2.4 KB signature over a low-bandwidth LoRaWAN radio requires dozens of fragmented packets, dramatically draining battery life. IoT architects must implement Hybrid Schemes: using classical ECDSA for day-to-day operations while planning silicon upgrades for lattice-accelerated hardware.""",
                "formula": "Signature Size Ratio: Size_{ML-DSA} (2420 Bytes) / Size_{ECDSA} (64 Bytes) ≈ 37.8x Bandwidth Increase!"
            },
            {
                "heading": "4. Spectrum Regulations and Radio Governance: ISM Bands, FCC, and ETSI",
                "content": """Wireless radio spectrum is a finite sovereign resource strictly regulated by international treaty and national governmental bodies:

1. Industrial, Scientific, and Medical (ISM) Unlicensed Bands:
• 868 MHz (Europe / ETSI): Sub-GHz propagation.
• 915 MHz (Americas / FCC): Sub-GHz propagation.
• 2.4 GHz (Global): Worldwide unlicensed band (Wi-Fi, Bluetooth, Zigbee). Suffers from extreme crowded interference and high water absorption.

2. European ETSI Duty Cycle Limits (EN 300 220):
In the European 868 MHz ISM band, transmission time is legally restricted to prevent spectrum congestion:
• Sub-band g1 (868.0 to 868.6 MHz): Maximum 1.0% Duty Cycle.
• That allows a maximum of 36 seconds of radio transmission per hour!
A device that transmits an overly long packet using Spreading Factor 12 (Time-on-Air: 1.5 seconds) can legally transmit only 24 times per hour. Violating ETSI duty cycle limits is a criminal regulatory violation resulting in product bans and heavy corporate fines.

3. US FCC Part 15 Regulations:
The US FCC does not mandate a 1% duty cycle. Instead, it mandates Frequency Hopping Spread Spectrum (FHSS): devices must hop pseudorandomly across at least 50 distinct radio channels (in the 902-928 MHz band) with a maximum dwell time of 400 milliseconds per channel.""",
                "formula": "ETSI Duty Cycle Limit: DutyCycle = \\sum ToA_{transmissions} / 3600 \\le 0.010 (1.0\\% = 36 seconds/hour)"
            },
            {
                "heading": "5. Capstone Architecture Orchestration: The Full Production Stack",
                "content": """The Capstone Project synthesizes all nine modules into a unified, enterprise-grade multi-tier IoT deployment:

Tier 1: Physical Perception & Edge Gateway:
• Industrial vibration and temperature sensors polled over RS-485 Modbus RTU at 10 Hz.
• Edge gateway running deadband compression (88% reduction) and SQLite WAL store-and-forward spooling.

Tier 2: Ingestion & Messaging Backbone:
• Clustered EMQX MQTT broker (port 1883) terminating TLS encrypted telemetry streams.
• EMQX Rule Engine filtering anomalous readings (>80°C or >0.8 G) and bridging into Apache Kafka topics.

Tier 3: Time-Series Storage & Analytics:
• InfluxDB v2 (port 8086) storing telemetry using high-performance Line Protocol with 30-day retention policies.
• Real-time Stream Analytics executing sliding-window averages and Remaining Useful Life (RUL) projections.

Tier 4: Enterprise Observability & Alerts:
• Grafana 10 (port 3000) rendering multi-panel operational SCADA dashboards with threshold alerting.
• Automated Webhook triggers routing critical alerts to maintenance engineer mobile devices.""",
                "code": """# Full Multi-Tier Capstone Integration Verification Script
# Validates Sockets, MQTT Pub/Sub, InfluxDB Line Protocol, and Grafana API
# Run: python3 labs/verify_capstone_pipeline.py
# Expected: 100% PASS across all 4 operational tiers!"""
            }
        ],
        "caseStudy": {
            "title": "Smart Agricultural Autonomous Vineyard with Energy Harvesting",
            "scenario": "A 500-hectare premier vineyard in Bordeaux, France deployed 400 soil moisture and micro-climate sensor nodes across terraced hillsides. The objective: optimize drip irrigation to maximize grape sugar content while operating for 10+ years without replacing batteries.",
            "problem": "Early sensor nodes used consumer lithium-ion batteries that died during the cold French winter (-8°C). Battery replacement labor across 500 hectares of muddy, steep terrain cost $45,000 annually. Furthermore, early firmware violated the European ETSI 1% radio duty cycle limit on 868 MHz, receiving an official cease-and-desist warning from the French telecommunications regulator (ARCEP).",
            "architecture": """1. Energy Harvesting: Replaced chemical batteries with an ultra-efficient 50 cm² monocrystalline solar panel paired with a 50 Farad Lithium-Ion Hybrid Supercapacitor (rated for -40°C to +85°C and 500,000 charge cycles).
2. Duty-Cycling: Sensor sleeps in 2.2 µA state for 29 minutes and 55 seconds; wakes up for 5 seconds to sample FDR soil moisture probes.
3. Spectrum Compliance: Switched to LoRaWAN Class A on SF7 (Time-on-Air = 46 milliseconds). Total hourly transmission airtime = 2 × 0.046s = 0.092 seconds/hour (Duty cycle = 0.0025%, well below the legal 1.0% ETSI limit).
4. Capstone Cloud Backend: Multi-tier EMQX + InfluxDB + Grafana pipeline driving automated drip-irrigation solenoid valves.""",
            "outcome": "Water consumption fell by 34% while grape sugar brix levels improved by 12%. The sensor nodes operate perpetually on solar harvesting with zero battery replacements required over a projected 15-year lifespan."
        },
        "workedExample": {
            "title": "Battery Lifespan and Energy Harvesting Autonomy Calculation",
            "problem": "An autonomous sensor node is powered by a 3.6V 2,400 mAh Lithium-Thionyl Chloride (Li-SOCl2) battery. The operational profile is: (1) Deep Sleep Mode: draws 5 microamperes (0.005 mA) for 590 seconds. (2) Active Transmission Mode: draws 80 milliamperes (80.0 mA) for 10 seconds. (a) Calculate the Duty Cycle (D). (b) Calculate the Average Current Consumption (I_avg). (c) Calculate the theoretical operational lifespan of the battery in years, assuming a 15% chemical self-discharge derating factor.",
            "stepByStepSolution": """Step 1: Calculate Duty Cycle (D)
• Active Time (T_active) = 10 seconds.
• Sleep Time (T_sleep) = 590 seconds.
• Total Cycle Period (T_total) = 10 + 590 = 600 seconds (10 minutes).
• Duty Cycle D = T_active / T_total = 10 / 600 = 0.016667 (1.67%).

Step 2: Calculate Average Current Consumption (I_avg)
Formula: I_avg = (I_active × D) + (I_sleep × (1 - D))
• Active Contribution = 80.0 mA × 0.016667 = 1.3333 mA.
• Sleep Contribution = 0.005 mA × (1.0 - 0.016667) = 0.005 × 0.98333 = 0.0049 mA.
• Total Average Current I_avg = 1.3333 mA + 0.0049 mA = 1.3382 mA.

Step 3: Calculate Battery Lifespan with Derating Factor
• Nominal Battery Capacity = 2,400 mAh.
• Derating Factor (Self-discharge + temperature degradation) = 15% (0.85 usable capacity).
• Usable Battery Capacity = 2,400 mAh × 0.85 = 2,040 mAh.
• Total Operating Hours = Usable Capacity / I_avg = 2,040 mAh / 1.3382 mA ≈ 1,524.4 hours.
• Lifespan in Days = 1,524.4 hours / 24 hours/day ≈ 63.5 days.
• Lifespan in Years = 63.5 / 365 = 0.174 years (~2 months!).

Step 4: Pedagogical Optimization Insight
Notice that the 10-second active duration is disastrous for battery life (consuming 99.6% of the energy)!
If we optimize firmware to transmit in 100 milliseconds (0.1 seconds) instead of 10 seconds:
• New D = 0.1 / 600 = 0.0001667.
• New Active Contribution = 80.0 mA × 0.0001667 = 0.0133 mA.
• New I_avg = 0.0133 mA + 0.0049 mA = 0.0182 mA.
• New Operating Hours = 2,040 mAh / 0.0182 mA ≈ 112,087 hours.
• New Lifespan in Years = 112,087 / 8,760 hours/year = 12.8 Years!""",
            "conclusion": "Optimizing active transmission airtime from 10 seconds to 100 milliseconds increases field battery life from 2 months to over 12 years!"
        }
    },
    "teacherNotes": {
        "eli5": "Energy harvesting is like putting a small water wheel in a garden stream: the stream flows day and night, turning the wheel to pump water into a storage tank. Even if the stream is tiny, the tank fills up slowly, giving you enough water pressure to water your plants once every hour without needing an electric pump. ETSI duty cycle rules are like having a rule at a busy dinner table: nobody is allowed to speak for more than 36 seconds per hour, so everyone gets a chance to talk without shouting.",
        "icebreaker": "Hold up a standard AAA alkaline battery and ask: 'If I bury this battery in the dirt inside a sensor, how long before someone has to dig it up? What does it cost to dig up 50,000 batteries?' Guide them to explore Peukert's law, supercapacitors, and solar energy harvesting.",
        "liveDemo": "Execute the Capstone verification script live: python3 labs/verify_capstone_pipeline.py. Walk through all four verification steps in real time: Step 1 socket checks, Step 2 MQTT publish/subscribe loop, Step 3 InfluxDB Line Protocol HTTP 204 write, Step 4 Grafana API health check. Show the green PASS indicators on screen.",
        "whiteboard": """DRAW THE COMPLETE END-TO-END CAPSTONE TOPOLOGY:

[ PHYSICAL SENSOR BENCH ]
Transducer -> [ ADC ] -> [ FreeRTOS MCU ] -> [ RS-485 Modbus RTU ]
                                                   |
                                                   v
+-------------------------------------------------------------------+
| EDGE GATEWAY TIER (Industrial PC / K3s)                           |
|  - Modbus Master Polling (10 Hz)                                  |
|  - Deadband Filter (88% reduction)                                |
|  - SQLite WAL Store-and-Forward Cache                             |
|  - mTLS X.509 Client Publisher (Port 8883)                        |
+-------------------------------------------------------------------+
                               |
                        (Public WAN / 5G)
                               v
+-------------------------------------------------------------------+
| CLOUD PLATFORM TIER (Docker Multi-Tier Stack)                     |
|  ├── EMQX MQTT Cluster (Port 1883 / Dashboard 18083)              |
|  │     └── Rule Engine SQL -> Kafka Bridge Sink                   |
|  ├── Apache Kafka (Topic: iot-telemetry, 32 Partitions)           |
|  │     └── Consumer Group Workers                                 |
|  ├── InfluxDB v2 (Port 8086) -> TSM Storage Engine                |
|  └── Grafana 10 (Port 3000)  -> Live Operational Dashboards       |
+-------------------------------------------------------------------+""",
        "traps": [
            "The ETSI Duty Cycle Violation Trap: Transmitting LoRaWAN packets every 10 seconds on SF12 in Europe. The device transmits 15 seconds of RF per minute (25% duty cycle), violating the 1% legal limit by 25x and risking regulatory confiscation.",
            "The Supercapacitor Leakage Trap: Selecting a cheap electrolytic supercapacitor with high internal equivalent series resistance (ESR) and high leakage current (>20 µA). The capacitor leaks energy faster than the solar harvester can collect it.",
            "The Quantum Complacency Trap: Assuming Post-Quantum Cryptography is a problem for the year 2040. Adversaries are actively capturing and archiving encrypted enterprise telemetry today; assets deployed with a 15-year lifespan must be architected for crypto-agility.",
            "The Missing Deadband on High-Speed Pumps: Connecting a 100 Hz vibration sensor directly to InfluxDB without edge deadband compression. InfluxDB disk usage balloons by 50 GB per day, causing database storage exhaustion."
        ],
        "faqs": [
            {
                "q": "What is Peukert's Law and why does it cause premature battery failure in IoT devices?",
                "a": "Peukert's Law expresses the non-linear relationship between battery discharge rate and usable capacity (Cp = I^k × t). When a radio transmitter wakes up and draws a high current pulse (e.g. 200 mA), the effective battery capacity drops significantly due to internal chemical resistance. In cold weather, this internal voltage drop causes a brownout reset even if the battery has 50% chemical charge remaining."
            },
            {
                "q": "What is the European ETSI 1% Duty Cycle regulation?",
                "a": "In the European 868 MHz unlicensed ISM band, ETSI regulations limit any single device to transmitting for at most 1.0% of the time (36 seconds per hour) within a sub-band. This legally mandated rule prevents a single chatty device from monopolizing the radio spectrum and blocking other devices."
            },
            {
                "q": "Why does Post-Quantum Cryptography (PQC) pose a severe challenge for constrained microcontrollers?",
                "a": "Lattice-based PQC algorithms (like ML-DSA / Dilithium) require significantly larger keys and signatures than classical elliptic curves. While an ECDSA signature is only 64 bytes, an ML-DSA-44 signature is 2,420 bytes—an increase of nearly 38x. Transmitting 2.4 KB signatures over low-bandwidth LPWAN radios drains battery life and exceeds packet payload limits."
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
                "Photovoltaic: Capturing outdoor solar (10-100 mW/cm²) and indoor LED light (20-50 µW/cm²).",
                "Thermoelectric (Seebeck Effect): Generating continuous power from hot industrial pipes (ΔT > 20°C).",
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
        "topology": """[ Python Capstone Harness ]\n       ├── Step 1: Network Socket Audits (Ports 1883, 18083, 8086, 3000)\n       ├── Step 2: EMQX End-to-End MQTT Pub/Sub Verification\n       ├── Step 3: InfluxDB v2 Time-Series Line Protocol Ingestion (HTTP 204)\n       └── Step 4: Grafana 10 Operational API Health Audit""",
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
            "explanation": "Batteries have internal resistance. When an IoT device suddenly draws a heavy current pulse to transmit over cellular or radio, V_terminal = V_open - (I × R_internal). The resulting voltage dip triggers the MCU's brownout detector, crashing the chip unless buffered by a supercapacitor."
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
            "explanation": "ML-DSA-44 signatures are 2,420 bytes—almost 38 times larger than ECDSA (64 bytes). Transmitting 2.4 KB over LoRaWAN or NB-IoT drains significant battery and exceeds maximum single-packet payload constraints."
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
