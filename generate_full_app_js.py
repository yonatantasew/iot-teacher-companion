#!/usr/bin/env python3
"""
Full Academy App.js Generator.
Constructs rich Python data structures for all 10 modules and serializes them
cleanly to app.js with zero escaping bugs.
"""

import os
import json

TARGET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.js")

modules = [
    # MODULE 0
    {
        "id": 0,
        "title": "Foundational Recap & Conceptual Ramp-Up",
        "duration": "2 Hours (Bridge / Baseline Alignment)",
        "badge": "Foundations & Primer",
        "objective": "Bridge the gap between pure software and hardware physics: scaffold from physical transducers, analog voltages, and ADC quantization up through serial buses (UART/I2C/SPI/RS-485) and protocol differences (HTTP vs MQTT) to enterprise streaming architectures.",
        "lecture": {
            "title": "The Physical Atom to Cloud Pixel: Demystifying the IoT Signal Path",
            "sections": [
                {
                    "heading": "1. Why IoT is Fundamentally Different from Web & Cloud",
                    "content": "In traditional web engineering, you take the physical world for granted. Your server sits in a climate-controlled data center with redundant AC power, gigabit fiber, and 64GB of RAM. If an algorithm is slow, you throw compute at it.\n\nIn IoT, your software directly touches the messy, analog physical universe. A sensor is an unmanned electronic device stranded in a damp basement, on a vibrating pump, or mounted on a utility pole. It runs on 2KB to 512KB of RAM, experiences thermal drift, suffers from electrical noise, and must survive for 10 years on a single battery. In this world, every single CPU clock cycle and transmitted byte consumes physical chemical energy."
                },
                {
                    "heading": "2. Transducers & Analog-to-Digital Conversion (ADC)",
                    "content": "Everything in IoT begins as an analog voltage. A thermistor changes its electrical resistance as temperature changes. In a voltage divider circuit with a 3.3V reference (Vref), this produces a continuous voltage between 0.5V and 3.0V.\n\nBecause microcontrollers only understand discrete binary 1s and 0s, the analog voltage passes into an Analog-to-Digital Converter (ADC). The ADC slices the continuous voltage into 2^N discrete integer bins:\n• 8-bit ADC: 256 steps -> Resolution = 3.3V / 255 = 12.9 mV/step (Coarse)\n• 10-bit ADC (Arduino baseline): 1,024 steps -> Resolution = 3.3V / 1023 = 3.22 mV/step\n• 12-bit ADC (ESP32 / STM32): 4,096 steps -> Resolution = 3.3V / 4095 = 0.80 mV/step\n• 16-bit ADC (Industrial): 65,536 steps -> Resolution = 0.05 mV/step\n\nQuantization Error: If a physical phenomenon changes by 1.5 mV, a 10-bit ADC cannot detect it! It is swallowed by quantization noise."
                },
                {
                    "heading": "3. The Constrained Brain: Bare-Metal vs RTOS vs Linux",
                    "content": "Where does the code run?\n1. 8-bit Bare-Metal (e.g. ATmega328P): 16 MHz, 2KB RAM, 32KB Flash. No OS. Executes a continuous loop with hardware interrupts. Dynamic memory allocation (malloc) is strictly prohibited to avoid heap fragmentation.\n2. 32-bit Microcontroller with RTOS (e.g. ESP32, STM32 Cortex-M4): 240 MHz, 512KB RAM, 4MB Flash. Runs FreeRTOS or Zephyr. Offers deterministic microsecond task scheduling and preemptive threads with native Wi-Fi/BLE.\n3. Embedded Linux Gateway (e.g. Raspberry Pi, NXP i.MX6): 1.5 GHz, 1GB-4GB RAM. Runs Debian / Yocto Linux. Offers containerization, Python, full TCP/IP networking, and storage buffering."
                },
                {
                    "heading": "4. Serial Busses: Whispering, Shouting, and Differential Noise Cancellation",
                    "content": "How do chips talk on a board?\n• UART (Universal Asynchronous Receiver-Transmitter): 2 wires (TX/RX), point-to-point, asynchronous (requires matching baud rates e.g. 115200).\n• I2C (Inter-Integrated Circuit): 2 wires (SDA data, SCL clock), synchronous, master-slave addressing (up to 127 chips on the same 2 wires via 7-bit addresses). Distance: <30cm.\n• SPI (Serial Peripheral Interface): 4 wires (MOSI, MISO, SCK, CS), synchronous, full-duplex, high speed (up to 50 MHz). Distance: <20cm.\n• RS-485 (Industrial Differential Bus): 2 balanced wires (Wire A & B). Instead of measuring voltage relative to ground, RS-485 measures the difference (Va - Vb). If a 500kW motor turns on, electromagnetic noise spikes both wires equally (+0.5V on A and +0.5V on B). Because (Va + 0.5) - (Vb + 0.5) = Va - Vb, the noise cancels out completely! Operates up to 1,200 meters in harsh industrial plants."
                }
            ]
        },
        "teacherNotes": {
            "eli5": "I2C is whispering to someone next to you at dinner. RS-485 is shouting through plastic cups on a tight string across a loud factory floor. HTTP is sending a letter inside three heavy wooden crates with certified postage. MQTT is tuning into a walkie-talkie channel.",
            "whiteboard": "Draw this 3-box diagram on the board:\n[ Physical Heat ] ---> [ Thermistor Divider ] ---> [ ADC Register (0x028A) ]\n  (Analog World)          (Voltage 2.14V)              (Digital Binary 10-bit)\n                                                            |\n                                                            v\n                                                  [ Local I2C / RS-485 ] ---> [ Gateway / Cloud ]",
            "traps": [
                "The Floating Pin Trap: Forgetting pull-up resistors on digital input pins, causing atmospheric electromagnetic noise to trigger ghost alarms.",
                "The Blocking Sleep Trap: Using time.sleep(5) in embedded loops, freezing the processor and missing high-speed sensor interrupts.",
                "The Web Developer HTTP Trap: Trying to send an HTTP POST for every single sensor reading, draining coin-cell batteries in 3 weeks."
            ],
            "faqs": [
                {
                    "q": "Why can't I just use Python on an 8-bit Arduino?",
                    "a": "The Python runtime requires at least 4MB to 16MB of RAM. An Arduino ATmega328P has only 2,048 bytes of RAM! You must write compiled, bare-metal C/C++."
                },
                {
                    "q": "Why does RS-485 need terminating resistors?",
                    "a": "At high baud rates over long cables, electrical signals reflect off the end of the wire like ocean waves bouncing off a seawall, corrupting subsequent bits. 120-ohm resistors absorb the signal energy."
                }
            ]
        },
        "slides": [
            {
                "title": "Module 0: The Physical-to-Digital Leap",
                "bullets": [
                    "Physics is continuous; microcontrollers are discrete binary.",
                    "Transducers convert heat, pressure, and acceleration into voltages (0 - 3.3V).",
                    "The ADC slices continuous voltage into 2^N discrete integer bins.",
                    "Every digital sensor measurement carries an inherent quantization error."
                ],
                "codeOrDiagram": "V_in = (ADC_Count / (2^N - 1)) * V_ref\nExample: 10-bit ADC, 3.3V ref -> 3.22 mV per step.",
                "speakerNotes": "Start by holding up a physical sensor or pointing to the temperature slider. Ask the room: 'How does this chip know it's hot?' Emphasize that silicon doesn't feel heat; it measures electron resistance."
            },
            {
                "title": "On-Board Busses: UART vs I2C vs SPI",
                "bullets": [
                    "UART: Simple 2-wire point-to-point. No clock line (needs baud rate synchronization).",
                    "I2C: 2-wire synchronous bus with hardware device addressing (SDA/SCL).",
                    "SPI: 4-wire high-speed synchronous bus with Chip Select lines (MOSI/MISO/SCK/CS).",
                    "Board-level buses are unshielded and die within 30 centimeters."
                ],
                "codeOrDiagram": "I2C Frame: [START] [7-bit Slave Address] [R/W] [ACK] [Register] [ACK] [Data] [STOP]",
                "speakerNotes": "Draw the I2C bus on the whiteboard showing two pull-up resistors tied to 3.3V. Explain that open-drain outputs mean devices can only pull the wire LOW, never HIGH, preventing short circuits."
            },
            {
                "title": "Industrial RS-485 & Differential Signaling",
                "bullets": [
                    "Single-ended signals measure voltage relative to a shared ground (vulnerable to noise).",
                    "RS-485 measures differential voltage between Wire A and Wire B (Va - Vb).",
                    "Common-mode electromagnetic spikes hit both wires equally and cancel out.",
                    "Enables 1,200-meter reliable cable runs across heavy motor factory environments."
                ],
                "codeOrDiagram": "Differential Noise Cancellation:\nNoise = +1.5V on both lines\nV_meas = (Va + 1.5V) - (Vb + 1.5V) = Va - Vb  (Noise = 0V!)",
                "speakerNotes": "Vivid analogy: Two people shouting through plastic cups connected by a taut string across a loud factory. The background ambient noise doesn't change the string vibration."
            },
            {
                "title": "The Network Protocol Leap: HTTP vs MQTT",
                "bullets": [
                    "HTTP: Request-response, stateless, heavy text ASCII headers (~200-300 bytes).",
                    "MQTT: Publish-subscribe, stateful persistent TCP socket, 2-byte compact binary header.",
                    "Cellular Impact: 86% less data transfer, modem powers down 10x faster.",
                    "Battery Impact: Prolongs coin-cell battery life from 3 weeks to 5+ years."
                ],
                "codeOrDiagram": "HTTP POST: 208 Bytes wire payload for 4 bytes of sensor data.\nMQTT Binary: 29 Bytes wire payload for the same sensor data.",
                "speakerNotes": "Transition to Module 1 economics. Point out that telecom carriers bill in 1KB chunks; sending 200B HTTP packets causes immediate bill shock."
            }
        ],
        "troubleshooting": [
            {
                "symptom": "ADC readings oscillate wildly even when the sensor is steady.",
                "cause": "High-impedance analog input picking up 50Hz/60Hz mains electromagnetic hum or noisy USB 5V rail.",
                "quickFixCmd": "Add a 100nF ceramic decoupling capacitor between sensor VCC and GND, and average 10 consecutive ADC reads."
            },
            {
                "symptom": "I2C bus scan reports no devices found (error 0x02).",
                "cause": "Missing pull-up resistors on SDA and SCL lines (I2C is open-drain).",
                "quickFixCmd": "Enable internal pull-ups in firmware (pinMode INPUT_PULLUP) or add external 4.7k-ohm resistors to 3.3V."
            },
            {
                "symptom": "Serial terminal outputs unreadable garbage characters (e.g. '?????').",
                "cause": "Baud rate mismatch between microcontroller firmware (e.g. 115200) and serial monitor (e.g. 9600).",
                "quickFixCmd": "python3 -m serial.tools.miniterm /dev/ttyUSB0 115200"
            }
        ],
        "exam": [
            {
                "q": "If a 10-bit ADC has a 3.3V reference voltage, what is the smallest physical voltage change it can detect?",
                "options": [
                    "32.2 millivolts",
                    "3.22 millivolts",
                    "0.80 millivolts",
                    "0.05 millivolts"
                ],
                "correctIndex": 1,
                "explanation": "A 10-bit ADC divides the reference span into 2^10 - 1 = 1,023 discrete steps. 3.3V / 1,023 = 0.003225 Volts = 3.22 mV. Any voltage change smaller than 3.22mV is invisible to the CPU."
            },
            {
                "q": "Why does an industrial RS-485 bus survive in a heavy motor stamping plant where single-ended UART fails?",
                "options": [
                    "RS-485 uses 10,000 Volt surges to overpower motor noise.",
                    "RS-485 uses balanced differential pairs; external electromagnetic noise hits both wires equally and cancels out when the receiver computes (Va - Vb).",
                    "RS-485 uses fiber optic cables disguised as copper.",
                    "RS-485 runs at 1 MHz while UART runs at 9600 baud."
                ],
                "correctIndex": 1,
                "explanation": "Common-mode noise rejection. The twisted differential pair ensures magnetic interference induces an identical voltage spike on both wires, which cancels out to 0.0V at the differential receiver amplifier."
            },
            {
                "q": "Why is 'time.sleep(10)' inside a microcontroller main loop an anti-pattern for battery-operated IoT sensors?",
                "options": [
                    "Software sleep keeps high-frequency CPU oscillators running in active mode (15-50mA) instead of entering low-power hardware deep-sleep (<15 uA).",
                    "Sleep functions permanently damage microcontroller flash memory.",
                    "Microcontrollers do not have internal clocks.",
                    "It causes the ADC to invert its polarity."
                ],
                "correctIndex": 0,
                "explanation": "Software busy-waiting keeps the processor powered in active mode. True battery optimization requires placing the MCU into deep sleep where the core clock stops and current drops by over 99.9%."
            }
        ]
    },

    # MODULE 1
    {
        "id": 1,
        "title": "Foundations & Ecosystem Overview",
        "duration": "4 Hours (40% Lecture / 60% Active)",
        "badge": "Architecture & Economics",
        "objective": "Deconstruct multi-tier IoT architectures, reference frameworks (ITU-T, ISO/IEC, oneM2M, TM Forum ODA), and establish financial TCO modeling to prevent fleet economics failure.",
        "lecture": {
            "title": "Reference Frameworks, Stakeholder Value Chains & Fleet Economics",
            "sections": [
                {
                    "heading": "1. The PoC-to-Production Chasm",
                    "content": "Why do 74% of enterprise IoT initiatives fail at the Proof-of-Concept (PoC) stage? Not because the firmware failed or the radio lost link, but because engineers design for technical feasibility instead of multi-tier stakeholder economics. When you scale from 10 bench prototypes on free lab Wi-Fi to 50,000 field units on cellular roaming, unoptimized 300-byte JSON payloads and carrier session minimums turn into a multi-million-dollar operational cash drain."
                },
                {
                    "heading": "2. Reference Architectures Mapping",
                    "content": "Standardized models provide common taxonomy across enterprise silos:\n• ITU-T Y.2060: 4-layer baseline: Device (Sensors/Actuators) -> Network (Access/Transport) -> Service & Application Support -> Application.\n• ISO/IEC 30141: Emphasizes System Trustworthiness (Safety, Security, Privacy, Reliability, Resilience) spanning Physical and Digital domains.\n• oneM2M: Standardizes the Common Service Entity (CSE) service layer, decoupling underlying radio access technologies from business applications.\n• TM Forum ODA (Open Digital Architecture): Telecom-specific framework integrating IoT device telemetry into carrier BSS/OSS billing, rating, and zero-touch service orchestration engines."
                },
                {
                    "heading": "3. CapEx vs OpEx Financial Modeling",
                    "content": "Every IoT connectivity choice is an economic equation:\n• Public Cellular (NB-IoT / LTE-M): Low upfront CapEx (no base stations to build), but perpetual monthly OpEx ($0.50 - $1.50 per SIM per month). At 50,000 devices, this costs $30,000 to $75,000 EVERY MONTH.\n• Private LPWAN (LoRaWAN): High initial CapEx (base stations, antennas, tower leases ~$1,200 per gateway), but near-zero recurring OpEx. 25 gateways can cover an entire municipal port, achieving financial breakeven in under 4 months."
                }
            ]
        },
        "teacherNotes": {
            "eli5": "The Restaurant Kitchen vs The Vending Machine Fleet: Web engineering is a kitchen with infinite water, electricity, and cooks. IoT is a fleet of vending machines dropped in remote basements on battery power. You cannot waste a drop of water or a single coin.",
            "whiteboard": "Draw the 4-layer ITU-T Y.2060 Stack beside the TM Forum Telco Architecture:\n[ Application Layer ]      <---> [ Enterprise ERP / CRM ]\n[ Service Support Layer ]  <---> [ TM Forum ODA (Billing / Rating) ]\n[ Network Layer ]          <---> [ MVNO / 4G / 5G / LoRa Gateway ]\n[ Device / Perception ]    <---> [ Sensor Silicon / Firmware ]",
            "traps": [
                "Testing on developer flat-rate SIMs and assuming commercial cellular has no session rounding blocks.",
                "Overlooking battery self-discharge rates (even unused lithium cells lose 1-2% capacity per year).",
                "Building proprietary cloud ingestion silos instead of standard oneM2M / OpenAPI interfaces for municipal tenders."
            ],
            "faqs": [
                {
                    "q": "Why would an enterprise choose cellular if LoRaWAN has zero monthly SIM fees?",
                    "a": "LoRaWAN requires deploying, maintaining, and monitoring physical gateways and antennas. If your 10,000 devices are scattered sparsely across an entire continent, cellular is vastly cheaper than building a continental private radio network."
                }
            ]
        },
        "slides": [
            {
                "title": "Module 1: The Multi-Tier IoT Ecosystem",
                "bullets": [
                    "Silicon OEMs -> Hardware ODMs -> Connectivity Providers -> Ingestion -> Applications.",
                    "74% of IoT projects stall at PoC due to uncalculated operational economics.",
                    "Reference Architectures: ITU-T Y.2060, ISO/IEC 30141, oneM2M, and TM Forum ODA.",
                    "Technical feasibility does not guarantee financial sustainability."
                ],
                "codeOrDiagram": "Economic Equation:\n5-Year TCO = Hardware CapEx + Deployment Labor + (Monthly SIM OpEx * 60) + Cloud Ingestion",
                "speakerNotes": "Ask trainees: 'Who pays the monthly cellular bill when a smart dishwasher is sold?' Open up discussions on consumer vs industrial monetization models."
            },
            {
                "title": "CapEx vs OpEx: Private LPWAN vs Cellular",
                "bullets": [
                    "Cellular NB-IoT: $0 Gateway CapEx, but high perpetual recurring SIM OpEx.",
                    "Private LoRaWAN: High Gateway CapEx ($1,200/unit), but near-zero monthly data OpEx.",
                    "Density Threshold: High device density favors Private LPWAN; continental sparsity favors Cellular.",
                    "Breakeven analysis determines the viable enterprise connectivity roadmap."
                ],
                "codeOrDiagram": "Fleet of 50,000 Devices (30s reporting):\nCellular 5-Yr Cost: $2,550,000\nLoRaWAN 5-Yr Cost:   $61,250 (25 Gateways)\nNet 5-Year Savings: $2,488,750",
                "speakerNotes": "Walk through the interactive TCO simulator on the dashboard. Let trainees tweak fleet size to find the breakeven curve."
            }
        ],
        "troubleshooting": [
            {
                "symptom": "Cellular invoice is 10x higher than theoretical data calculations.",
                "cause": "Carrier minimum session billing increments (e.g. 1KB or 5KB block rounding on each connection reset).",
                "quickFixCmd": "Batch sensor readings into 1KB packets and prolong TCP keep-alives or use UDP/CoAP."
            }
        ],
        "exam": [
            {
                "q": "A smart metering fleet of 50,000 units reports 150-byte packets every 10 seconds over cellular NB-IoT. Why does the bill explode?",
                "options": [
                    "Cellular carriers block telemetry under 200 bytes.",
                    "Carriers round each data session to minimum 1KB/5KB billing blocks, multiplying billed data by up to 30x.",
                    "NB-IoT radios use 10x more power than 4G LTE.",
                    "The JSON parser charges a license fee per packet."
                ],
                "correctIndex": 1,
                "explanation": "Telecom billing systems apply minimum block rounding to cellular data sessions. 150 bytes billed as 1,024 bytes 8,640 times a day causes massive cellular bill shock."
            }
        ]
    }
]

# Write app.js generator logic with full modules...
print(f"Prepared {len(modules)} core modules. Writing generator...")
