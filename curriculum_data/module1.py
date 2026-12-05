"""
Module 1: Reference Architectures, Stakeholder Economics & Monetization Models
From ITU-T Y.2060 and oneM2M standards to CapEx/OpEx fleet TCO economics and uptime SLAs.
"""

MODULE_1 = {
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
                "content": """During the first decade of Machine-to-Machine (M2M) communications (2000–2012), enterprises deployed bespoke, vertical silos. A smart meter solution used proprietary radio protocols connecting to proprietary vendor servers; a streetlighting solution did the same. If the vendor went out of business or discontinued hardware, the entire municipal infrastructure was stranded.

To prevent vendor lock-in and enable cross-industry interoperability, global standards bodies developed formal reference frameworks:
• ITU-T Y.2060: Defines the fundamental 4-layer IoT reference architecture.
• ISO/IEC 30141: Establishes the International Standard for IoT Architecture, emphasizing 'Trustworthiness' (Security, Privacy, Safety, Reliability, and Resilience).
• oneM2M: Standardizes a Common Service Layer (CSE) sitting between application software and underlying network hardware.
• TM Forum Open Digital Architecture (ODA): Defines cloud-native modular components and standardized Open APIs for telecommunications service providers managing massive IoT estates.""",
                "formula": "Interoperability Index = Standardized API Endpoints / Total Proprietary Interfaces"
            },
            {
                "heading": "2. Deconstructing the International Standards: ITU-T Y.2060 and ISO/IEC 30141",
                "content": """The International Telecommunication Union (ITU-T) Recommendation Y.2060 establishes four core architectural planes:

1. Device Layer:
Encompasses physical equipment that senses, actuates, and interacts with the physical world. Includes sensory equipment (transducers, ADCs), actuators (relays, valves), and Gateway Devices that perform protocol translation and local data aggregation.

2. Network Layer:
Provides transport capabilities (routing, switching, cellular 4G/5G, LPWAN, satellite) and networking control capabilities (resource allocation, mobility management, and Quality of Service QoS enforcement).

3. Service Support and Application Support Layer:
The middleware engine. Provides common capabilities required by multiple business verticals: device management, remote firmware updating (FOTA), authentication, session management, and data virtualization.

4. Application Layer:
The enterprise business application consumed by humans or ERP systems (e.g., smart agriculture irrigation consoles, fleet tracking maps, predictive maintenance dashboards).

ISO/IEC 30141 expands on this by formalizing the 'Physical Entity / Virtual Entity' duality (the foundation of Digital Twins) and enforcing the Trustworthiness Framework across all planes.""",
                "code": """# oneM2M Resource Tree Hierarchy (Common Services Entity - CSE)
# Standardized RESTful resource representation
/cseBase
   ├── /AE_SmartLighting_01 (Application Entity)
   │     ├── /cnt_ambientLight (Container)
   │     │     ├── /cin_sample_01 (Content Instance: {"lux": 420})
   │     │     └── /cin_sample_02 (Content Instance: {"lux": 380})
   │     └── /sub_luminanceAlert (Subscription -> Webhook notification)
   └── /AE_PowerMeter_02"""
            },
            {
                "heading": "3. The Multi-Tier Stakeholder Value Chain",
                "content": """An enterprise IoT deployment involves at least five distinct economic entities, each extracting margin across the lifecycle:

1. Silicon & Device OEMs: Design microcontrollers, sensor modules, and certified enclosures. Profit model: High-volume hardware margin ($5 to $50 per unit). Vulnerability: Hardware commoditization and component supply chain shocks.
2. Telecom Network Operators (Telcos): Provide cellular connectivity (NB-IoT, LTE-M, 5G), private APNs, and SIM management platforms (Cisco Jasper, Ericsson DCP). Profit model: Monthly recurring SIM subscription ($0.20 to $2.00/SIM/month).
3. Cloud Hyperscalers (AWS, Azure, Google Cloud): Provide managed IoT Core ingestion, time-series storage, stream compute, and ML inference. Profit model: Metered consumption (billed per million MQTT messages, compute seconds, and gigabytes stored).
4. System Integrators (SIs): Design, architect, install, and commission the end-to-end solution. Profit model: Professional services consulting fees, hardware installation, and annual maintenance contracts (AMCs).
5. Enterprise End-Users: Utilities, manufacturing plants, logistics fleets. Objective: Operational cost reduction, asset uptime guarantees, or new recurring revenue streams.""",
                "formula": "Total Ecosystem Value = Hardware Margin + Telco Connectivity + Cloud Compute + SI Services + Business Value Realized"
            },
            {
                "heading": "4. Total Cost of Ownership (TCO): CapEx vs. OpEx Deep Dive",
                "content": """The single most common cause of commercial IoT failure is the 'Hidden OpEx Iceberg'. Naive business cases focus entirely on Capital Expenditure (CapEx) while ignoring operational costs that compound annually:

Capital Expenditure (CapEx):
• Hardware BOM (Microcontroller, radio modem, sensor array, battery, PCB, IP67 enclosure).
• Tooling & NRE (Injection molding tooling, PCB pick-and-place setup).
• Regulatory Certifications (FCC Part 15, CE RED, PTCRB, cellular carrier lab approvals: $30,000 to $100,000 per SKU).
• Gateway Infrastructure: For private networks (LoRaWAN / Wi-SUN), purchasing and mounting outdoor gateway towers.

Operational Expenditure (OpEx):
• Connectivity SIM Tariffs: Monthly data fees paid to the cellular carrier.
• Cloud Ingestion & Compute: AWS IoT Core charges $1.00 per million messages; Kafka, InfluxDB, and cold storage add up.
• Battery Servicing Labor (Truck Rolls): If a sensor battery depletes prematurely in the field, dispatching a certified technician in a service van costs $100 to $250 per visit—easily dwarfing the initial $30 cost of the device!
• Security Patching & Lifecycle Operations: Managing TLS certificate rotations, vulnerability patching, and device replacements.""",
                "formula": "5-Year TCO = CapEx_Hardware + CapEx_Install + ∑_{y=1}^5 [ OpEx_Connectivity(y) + OpEx_Cloud(y) + OpEx_Maintenance(y) ]"
            },
            {
                "heading": "5. Enterprise Monetization Models: Moving Beyond Hardware Sales",
                "content": """Selling standalone IoT hardware creates a volatile, one-time revenue cycle. Modern IoT solution architects design recurring monetization engines:

1. Hardware + SaaS Telemetry Subscription:
The device is sold at cost or a slight markup ($100), paired with a mandatory software license ($5 to $15/month) providing real-time dashboards, historical exports, and SMS/email alerts.

2. Consumable Replenishment-as-a-Service:
Industrial water filtration units or chemical dispensers monitor their own filter life and fluid levels, automatically dispatching replacement cartridges before the customer runs out.

3. Outcome-Based Servitization (Power-by-the-Hour):
Pioneered by Rolls-Royce with commercial jet engines and now standard in industrial air compressors and HVAC chillers. The customer does not buy the compressor; they pay per cubic meter of compressed air delivered at a specified pressure. The IoT telemetry monitors vibration, temperature, and power factor to prevent downtime, because if the compressor halts, revenue immediately drops to zero.

4. Service Level Agreements (SLAs) & Financial Penalties:
Enterprise contracts enforce strict uptime commitments:
• 99.9% Uptime ('Three Nines'): Maximum allowable downtime = 8.76 hours per year.
• 99.99% Uptime ('Four Nines'): Maximum allowable downtime = 52.6 minutes per year.
Failure to deliver SLA metrics incurs contractual financial clawbacks.""",
                "code": """# SLA Uptime & Availability Calculation
# Total seconds in a standard 365-day operational year: 31,536,000 seconds
def calculate_sla_penalties(downtime_minutes, sla_target_pct, penalty_rate_per_min):
    total_minutes_year = 525600.0
    actual_uptime_pct = ((total_minutes_year - downtime_minutes) / total_minutes_year) * 100.0
    
    allowed_downtime_minutes = total_minutes_year * (1.0 - (sla_target_pct / 100.0))
    excess_downtime = max(0.0, downtime_minutes - allowed_downtime_minutes)
    penalty_due = excess_downtime * penalty_rate_per_min
    
    return actual_uptime_pct, penalty_due"""
            }
        ],
        "caseStudy": {
            "title": "Municipal Smart Streetlighting: 100,000 Luminaire Fleet Deployment",
            "scenario": "A major metropolis launched a smart lighting initiative to replace 100,000 legacy high-pressure sodium streetlights with connected LED luminaires featuring photocells, energy meters, and remote dimming controls.",
            "problem": "Two competing architectural proposals were presented to city council: Proposal A proposed Cellular NB-IoT with individual SIM cards per streetlight ($0.80/month/SIM). Proposal B proposed Private LoRaWAN with city-owned pole-mounted gateways. The city council needed to evaluate 10-year TCO and prevent vendor lock-in.",
            "architecture": """1. Reference Architecture: oneM2M Common Service Layer to allow third-party sensor integration (environmental air quality sensors mounted on light poles).
2. Connectivity Evaluation:
   • Cellular NB-IoT: CapEx = $0 for gateway infrastructure. OpEx = 100,000 SIMs × $0.80/month × 12 months = $960,000/year ($9.6M over 10 years).
   • Private LoRaWAN: CapEx = 80 outdoor carrier-grade LoRaWAN gateways with fiber/cellular backhaul = 80 × $1,500 = $120,000. OpEx = $40/month per gateway backhaul = 80 × $40 × 12 = $38,400/year ($384,000 over 10 years).
3. Software Layer: Open-source ThingsBoard / EMQX enterprise platform integrated with the municipal GIS asset management database.""",
            "outcome": "The city selected Private LoRaWAN with oneM2M standards compliance. 10-year connectivity costs were $504,000 compared to $9,600,000 for cellular SIMs—delivering over $9 million in taxpayer savings while reducing municipal carbon emissions by 42% through automated midnight dimming."
        },
        "workedExample": {
            "title": "5-Year Fleet TCO Comparison: Cellular NB-IoT vs Private LoRaWAN",
            "problem": "An enterprise plans to deploy 50,000 smart parking sensors across a metropolitan area for 5 years. Calculate and compare the 5-Year Total Cost of Ownership (TCO) between: Option 1 (Cellular NB-IoT) and Option 2 (Private LoRaWAN).",
            "stepByStepSolution": """Step 1: Define Technical and Financial Parameters
• Fleet Size: 50,000 devices.
• Lifespan: 5 years (60 months).
• Cellular Module Cost: $9.00 per sensor.
• LoRaWAN Module Cost: $6.00 per sensor.
• Cellular SIM Tariff: $0.75 per device per month.
• LoRaWAN Gateway Coverage: 1 gateway covers 2,000 parking spots in an urban grid.
• LoRaWAN Gateway Hardware & Installation CapEx: $1,200 per gateway.
• Gateway Backhaul Cellular OpEx: $35.00 per gateway per month.

Step 2: Option 1 (Cellular NB-IoT) TCO Calculation
1. Module Hardware CapEx = 50,000 × $9.00 = $450,000.
2. Gateway Infrastructure CapEx = $0 (Leverages existing public telco towers).
3. 5-Year Connectivity OpEx = 50,000 devices × $0.75/month × 60 months = $2,250,000.
4. Total Option 1 5-Year TCO = $450,000 + $2,250,000 = $2,700,000.

Step 3: Option 2 (Private LoRaWAN) TCO Calculation
1. Module Hardware CapEx = 50,000 × $6.00 = $300,000.
2. Gateways Required = 50,000 / 2,000 = 25 gateways.
3. Gateway Infrastructure CapEx = 25 gateways × $1,200 = $30,000.
4. Gateway Backhaul OpEx = 25 gateways × $35/month × 60 months = $52,500.
5. Total Option 2 5-Year TCO = $300,000 + $30,000 + $52,500 = $382,500.

Step 4: Financial Comparison & Net Savings
Net 5-Year Savings with Private LoRaWAN = $2,700,000 - $382,500 = $2,317,500 (85.8% cost reduction!).""",
            "conclusion": "For dense, high-node-count geographic deployments (like smart parking or campuses), private LPWAN delivers massive multi-million-dollar economic advantages over public cellular per-SIM subscription models."
        }
    },
    "teacherNotes": {
        "eli5": "Choosing between Cellular and Private LoRaWAN is like choosing between taking an Uber everywhere versus buying your own fleet of bicycles. If you have 50,000 people traveling across a closed university campus every single day, paying an Uber fee for every single ride will bankrupt you; buying 25 bicycle racks (gateways) has an upfront cost, but daily operations are practically free.",
        "icebreaker": "Show the cohort a $10 IoT sensor. Ask: 'If I give you 50,000 of these sensors for free, could deploying them still bankrupt your company?' Guide them to realize that installation labor, cloud ingress fees, and cellular SIM bills can easily total millions of dollars.",
        "liveDemo": "Open the Fleet TCO Calculator in the Simulator tab. Drag the fleet size slider up to 50,000 devices and change the reporting interval from 60 seconds to 10 seconds. Point out to the students how the 5-year cellular bill rockets from $2.5M to over $6M, while the LoRaWAN curve stays flat.",
        "whiteboard": """DRAW THE ITU-T Y.2060 4-LAYER MODEL VS 5-TIER VALUE CHAIN:

   [ ITU-T Y.2060 Architecture ]            [ Economic Value Chain ]
+------------------------------------+  ================================
| 4. Application Layer               |  -> Enterprise Customer / SaaS ($$$)
|    (Analytics, Dashboards, ERP)    |
+------------------------------------+  ================================
| 3. Service & Application Support   |  -> System Integrators / Hyperscalers
|    (oneM2M, Device Shadow, FOTA)   |     (AWS / Azure / EMQX)
+------------------------------------+  ================================
| 2. Network Layer                   |  -> Telecom Operators (Telcos)
|    (5G, NB-IoT, LoRaWAN, IP Core)  |     (Monthly SIM Tariffs)
+------------------------------------+  ================================
| 1. Device Layer                    |  -> Silicon & Device OEMs
|    (Sensors, Microcontrollers, GW) |     (One-time Hardware Margin)
+------------------------------------+  ===============================""",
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
            "codeOrDiagram": "5-Year TCO Formula:\nTCO = CapEx_Hardware + CapEx_Deployment + ∑ [ OpEx_SIM + OpEx_Cloud + OpEx_TruckRolls ]\n\nRule of Thumb:\nIn a 10-year battery-operated fleet, OpEx represents 70% to 85% of Total Lifecycle Cost!",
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
        "topology": """[ 50,000 Sensor Fleet ]\n       ├── Option A: Public Telco NB-IoT Base Station -> Cloud Ingestion\n       └── Option B: Private LoRaWAN Gateways (25 Units) -> Enterprise Ingestion""",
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
            "explanation": "Cellular SIMs incur a monthly recurring OpEx fee per device (e.g. $0.80/month × 100,000 = $960,000/year). In contrast, private LoRaWAN requires purchasing ~50 gateways once ($60,000 CapEx) with minimal ongoing backhaul costs, saving millions over 5 years."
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
            "explanation": "A standard year has 365 × 24 = 8,760 hours. An availability of 99.9% means allowed downtime is 100% - 99.9% = 0.1%. Permitted downtime = 8,760 hours × 0.001 = 8.76 hours per year (or approximately 525.6 minutes)."
        }
    ]
}
