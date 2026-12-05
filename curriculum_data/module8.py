"""
Module 8: Enterprise, Telecom, and Edge Integration (Advanced/Expert)
Federated Learning (FedAvg), Digital Twins (DTDL v2), 5G Core Network Slicing (URLLC/mMTC), and eUICC eSIM Management.
"""

MODULE_8 = {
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
                "content": """Traditional machine learning assumes that all training data can be centralized into a single cloud data lake. In large-scale industrial IoT, this architecture fails for three fundamental reasons:

1. The Bandwidth Bottleneck:
A fleet of 5,000 industrial Computer Vision inspection cameras sampling 1080p video generates over 25 Terabytes of raw video per hour. Streaming this data continuously to AWS or Azure would saturate enterprise internet uplinks and cost millions of dollars in bandwidth.

2. Data Privacy & Sovereign Regulation (GDPR / HIPAA / Industrial Secrets):
Hospitals cannot transmit patient medical telemetry to foreign cloud servers. Semiconductor fabrication plants treat wafer defect images as classified corporate secrets and legally prohibit them from leaving the on-premise network.

3. The Solution: Federated Learning (FL):
Instead of bringing the data to the model, Federated Learning brings the model to the data!
• Raw training data remains strictly local on the edge gateway or device.
• Local nodes train models locally on their private data.
• Nodes transmit only mathematical model parameters (weight updates and gradients) to a central Aggregation Server.
• The central server aggregates updates using the Federated Averaging (FedAvg) algorithm and broadcasts the improved global model back to all nodes.""",
                "formula": "Federated Averaging Algorithm: \\theta_{t+1} = \\sum_{k=1}^K \\frac{n_k}{n} \\theta_k^{t+1}   (Weighted Average of Local Weights)"
            },
            {
                "heading": "2. Federated Averaging (FedAvg) Mechanics & Non-IID Data Challenges",
                "content": """The Federated Averaging (FedAvg) cycle executes in five sequential steps:

1. Global Model Broadcast:
The central parameter server initializes a global model with weights θ_t and broadcasts it to participating edge nodes.

2. Local On-Device Training:
Each edge node k receives θ_t, loads its private local dataset D_k (containing n_k samples), and trains locally for E epochs using Stochastic Gradient Descent (SGD):
θ_k^{t+1} = θ_t - η ∇L(θ_t; D_k).

3. Weight Delta Upload:
Each edge node sends its updated weights θ_k^{t+1} (or weight deltas Δθ_k) back to the central server. Raw training samples never leave the node!

4. Server Aggregation:
The central server computes a weighted average of all received parameters, proportional to the number of training samples n_k each node contributed:
θ_{t+1} = ∑_{k=1}^K (n_k / n) θ_k^{t+1}   (where n = ∑ n_k).

5. Convergence & Non-IID Data Skew:
In real industrial plants, local data is Non-IID (Not Independent and Identically Distributed): Plant A in Germany stamps steel automotive parts; Plant B in Texas stamps aluminum aircraft panels. Their data distributions differ widely. If aggregation is unweighted or local epochs E are too large, local models diverge. Advanced FL uses FedProx (adding a proximal regularization term) to prevent divergence under non-IID conditions.""",
                "code": """# Python Federated Averaging (FedAvg) Server Aggregation Engine
import numpy as np

def federated_averaging(local_model_weights, sample_counts):
    \"\"\"
    Aggregates local model weights weighted by sample counts:
    local_model_weights: List of numpy arrays [weights_node1, weights_node2, ...]
    sample_counts: List of integers [n1, n2, ...]
    \"\"\"
    total_samples = sum(sample_counts)
    global_weights = np.zeros_like(local_model_weights[0])
    
    for weights, count in zip(local_model_weights, sample_counts):
        weight_factor = count / total_samples
        global_weights += weights * weight_factor
        
    return global_weights"""
            },
            {
                "heading": "3. Enterprise Digital Twins: Digital Twins Definition Language (DTDL v2)",
                "content": """A Digital Twin is a comprehensive digital representation of an individual physical asset, component, or system that models its real-time telemetry, physical properties, relational topology, and operational behavior.

The Open W3C / Azure Digital Twins Definition Language (DTDL v2):
DTDL models assets as semantic JSON-LD graphs consisting of four fundamental primitives:
1. Telemetry: Observable, transient time-series data emitted by the physical asset (e.g., current temperature, vibration RMS, motor speed).
2. Properties: State values representing configuration or asset condition (e.g., firmwareVersion, maxPressureRating). Supports read-only properties (reported by device) and read-write properties (desired by cloud).
3. Commands: Executable methods that can be invoked on the physical asset (e.g., emergencyShutdown, recalibratePressureSensor).
4. Relationships: Graph connections linking assets together (e.g., Motor 'isInstalledIn' PumpStation; PumpStation 'feedsInto' Pipeline).

Bi-Directional State Synchronization:
The twin maintains two states: Reported State (what the device physically is) and Desired State (what enterprise business logic wants it to be). When an ERP system modifies Desired State, the twin engine calculates the JSON delta, routes the change down to the device over MQTT, and updates Reported State only when the physical actuator confirms execution.""",
                "code": """// Digital Twins Definition Language (DTDL v2) Schema
{
  "@context": "dtmi:dtdl:context;2",
  "@id": "dtmi:enterprise:industrial:CentrifugalPump;1",
  "@type": "Interface",
  "displayName": "Industrial Centrifugal Pump",
  "contents": [
    {
      "@type": "Telemetry",
      "name": "hydraulicPressure",
      "schema": "double",
      "unit": "bar"
    },
    {
      "@type": "Property",
      "name": "targetRpm",
      "schema": "integer",
      "writable": true
    },
    {
      "@type": "Command",
      "name": "emergencyBrake",
      "request": { "name": "reason", "schema": "string" },
      "response": { "name": "success", "schema": "boolean" }
    },
    {
      "@type": "Relationship",
      "name": "poweredBy",
      "target": "dtmi:enterprise:industrial:ElectricMotor;1"
    }
  ]
}"""
            },
            {
                "heading": "4. 5G Standalone (SA) Core Architecture: Service-Based Architecture (SBA)",
                "content": """5G is not merely 'faster 4G'; 5G Standalone (5G SA) replaces legacy telecommunications hardware with a cloud-native, microservices-based architecture known as the Service-Based Architecture (SBA):

Core 5G Network Functions (NFs):
• AMF (Access and Mobility Management Function): Handles device connection, authentication, and mobility management.
• SMF (Session Management Function): Allocates IP addresses and manages data sessions.
• UPF (User Plane Function): The high-speed data routing engine that forwards user traffic between the 5G radio network (gNodeB) and external data networks.
• NEF (Network Exposure Function): Standardized REST API gateway allowing enterprise cloud platforms to interact directly with the 5G core (e.g., querying device location, provisioning QoS flows, managing network slices).

Local Breakout via Edge UPF:
In 4G, all device traffic traveled back to the telecom operator's centralized national core network (hundreds of miles away), introducing 30 to 80 milliseconds of round-trip latency.
In private 5G, the User Plane Function (UPF) is deployed directly on-premise inside the factory. Sensor traffic breaks out locally into the factory LAN with under 5 milliseconds of latency, never traversing public internet cables!""",
                "formula": "Private 5G Edge Latency: T_{radio} (<1ms) + T_{UPF\\_local} (<1ms) + T_{EdgeCompute} (<3ms) = T_{Total} < 5ms"
            },
            {
                "heading": "5. 5G Network Slicing & Remote SIM Management (eSIM / eUICC)",
                "content": """Network Slicing allows a single physical 5G radio network to be sliced into multiple independent virtual end-to-end networks, each customized with strict Quality of Service (QoS) guarantees:

Standardized Slice Types (Slice/Service Type - SST):
• SST 1: Enhanced Mobile Broadband (eMBB) - High throughput for 4K video surveillance and AR maintenance headsets (gigabits/sec).
• SST 2: Ultra-Reliable Low-Latency Communications (URLLC) - Sub-millisecond latency (<1 ms) with 99.999% packet delivery reliability for automated guided vehicles (AGVs) and industrial robotic safety interlocks.
• SST 3: Massive Machine Type Communications (mMTC) - High connection density (up to 1,000,000 devices per km²) with low power consumption for utility smart metering.

eSIM and Remote SIM Provisioning (GSMA SGP.32):
Traditional plastic SIM cards are physically soldered into thousands of field assets. If an enterprise changes telecom carriers, physically replacing 50,000 SIM cards would cost millions of dollars.
eUICC (Embedded Universal Integrated Circuit Card):
• A secure hardware chip permanently soldered onto the PCB.
• Remote SIM Provisioning (RSP): Allows the enterprise to download and switch mobile network operator (MNO) carrier profiles over-the-air (OTA) via an SM-DP+ (Subscription Manager Data Preparation) server, eliminating truck rolls forever.""",
                "code": """# 5G Network Slicing Configuration Parameter (S-NSSAI)
# S-NSSAI = Slice / Service Type (SST, 8 bits) + Slice Differentiator (SD, 24 bits)
# SST 1 = eMBB | SST 2 = URLLC | SST 3 = mMTC

network_slice_profile = {
    "sst": 2, # URLLC: Ultra-Reliable Low-Latency
    "sd": "0xA1B2C3", # Factory Enterprise Slice Identifier
    "qos_flow": {
        "5qi": 82, # 5G QoS Identifier: Delay-critical GBR (Latency < 10ms, Packet Loss < 10^-5)
        "max_latency_ms": 5.0,
        "guaranteed_bit_rate_mbps": 100.0
    }
}"""
            }
        ],
        "caseStudy": {
            "title": "Smart Manufacturing Semiconductor Cleanroom: Autonomous Guided Vehicles (AGVs)",
            "scenario": "A state-of-the-art semiconductor fabrication plant deployed 150 Autonomous Guided Vehicles (AGVs) to transport silicon wafer pods (valued at $500,000 per pod) between photolithography machines across a 50,000 m² cleanroom.",
            "problem": "The original AGVs operated over industrial 5 GHz Wi-Fi. Wi-Fi access point handovers caused transient latency spikes of 250 milliseconds. When an emergency stop command dropped during handover, an AGV collided with a cleanroom pillar, damaging $2M in silicon wafers and halting factory production for 14 hours.",
            "architecture": """1. Private 5G Standalone (SA) Network: Deployed 28 indoor 5G gNodeB small-cell radios operating on dedicated CBRS / 3.7 GHz enterprise spectrum.
2. 5G Network Slicing (URLLC): Dedicated SST 2 slice with 5QI priority 82, guaranteeing sub-5ms round-trip latency and 99.999% packet delivery.
3. On-Premise Local Breakout (Edge UPF): UPF container deployed directly in the cleanroom server room; AGV telemetry breaks out directly to the real-time ROS (Robot Operating System) fleet controller with zero public internet routing.
4. Federated Fleet Navigation: AGVs run local obstacle avoidance models, sharing obstacle point clouds via decentralized Federated Learning to update a shared 3D factory map.""",
            "outcome": "Handovers occurred seamlessly with zero dropped packets (sub-2ms latency). Over 18 months of operation, AGV collisions fell to zero, protecting tens of millions of dollars in silicon yields."
        },
        "workedExample": {
            "title": "Federated Averaging (FedAvg) Mathematical Aggregation Calculation",
            "problem": "Three manufacturing plants (Plant 1 in Munich, Plant 2 in Austin, and Plant 3 in Tokyo) train a shared 3-weight predictive maintenance neural network layer using Federated Learning. The local model weights and the number of training samples recorded at each plant during the current training round are: Plant 1: n1 = 5,000 samples, weights θ1 = [0.450, -0.120, 0.880]; Plant 2: n2 = 12,000 samples, weights θ2 = [0.520, -0.090, 0.790]; Plant 3: n3 = 3,000 samples, weights θ3 = [0.380, -0.150, 0.910]. Calculate the updated Global Model Weights (θ_{t+1}) using the FedAvg algorithm.",
            "stepByStepSolution": """Step 1: Calculate Total Fleet Training Samples
n = n1 + n2 + n3 = 5,000 + 12,000 + 3,000 = 20,000 total samples.

Step 2: Calculate Proportional Weighting Factor for Each Plant
• Weight Factor Plant 1 (w1) = 5,000 / 20,000 = 0.25 (25.0%).
• Weight Factor Plant 2 (w2) = 12,000 / 20,000 = 0.60 (60.0%).
• Weight Factor Plant 3 (w3) = 3,000 / 20,000 = 0.15 (15.0%).
Verification: 0.25 + 0.60 + 0.15 = 1.00 (100%).

Step 3: Calculate Weighted Average for Each Individual Model Parameter
Formula: θ_global[i] = (w1 × θ1[i]) + (w2 × θ2[i]) + (w3 × θ3[i])

• Parameter 1:
  θ_global[0] = (0.25 × 0.450) + (0.60 × 0.520) + (0.15 × 0.380)
  θ_global[0] = 0.1125 + 0.3120 + 0.0570 = 0.4815.

• Parameter 2:
  θ_global[1] = (0.25 × -0.120) + (0.60 × -0.090) + (0.15 × -0.150)
  θ_global[1] = -0.0300 - 0.0540 - 0.0225 = -0.1065.

• Parameter 3:
  θ_global[2] = (0.25 × 0.880) + (0.60 × 0.790) + (0.15 × 0.910)
  θ_global[2] = 0.2200 + 0.4740 + 0.1365 = 0.8305.

Step 4: Pedagogical Conclusion
The updated Global Model Weights are: θ_{t+1} = [0.4815, -0.1065, 0.8305].
Notice how Plant 2 (Austin) exerted the strongest influence on the resulting global parameters because it contributed 60% of the training data.""",
            "conclusion": "The FedAvg weighted average produces a global model that reflects the collective intelligence of all three plants while zero raw telemetry ever left the factory gates."
        }
    },
    "teacherNotes": {
        "eli5": "Federated Learning is like a team of master chefs in three different restaurants who want to invent the world's best soup recipe. Instead of shipping thousands of heavy barrels of broth and vegetables across the ocean, each chef cooks locally in their own kitchen, tastes their soup, writes down adjustments to the salt and spice measurements on a small postcard, and mails only the recipe numbers to head office. Head office averages the recipe adjustments and mails the new master recipe back to everyone.",
        "icebreaker": "Ask the trainees: 'If you are the CTO of a hospital network with 20 MRI machines, why can't you upload all the brain scans into AWS to train an AI tumor detection model?' Lead them to explore patient privacy laws (HIPAA/GDPR), massive raw file sizes, and hospital liability—introducing Federated Learning.",
        "liveDemo": "Run the federated learning simulation script live: python3 labs/federated_learning_sim.py. Show the terminal output where 5 factory edge nodes train locally on simulated bearing data, upload their model weights, and the server executes FedAvg aggregation. Show the trainees the loss convergence curve decreasing over 10 rounds.",
        "whiteboard": """DRAW THE FEDERATED LEARNING & 5G SLICING ARCHITECTURE:

[ FEDERATED LEARNING CYCLE ]
               +-----------------------------+
               | CENTRAL PARAMETER SERVER    |
               | (Aggregates: FedAvg Engine) |
               +-----------------------------+
                   |                     ^
    Broadcasts     |                     | Uploads Only
    Global Weights |                     | Weight Deltas (Δθ)
                   v                     |
          +-----------------+   +-----------------+
          | EDGE NODE 1     |   | EDGE NODE 2     |
          | (Plant Berlin)  |   | (Plant Tokyo)   |
          | [Private Data]  |   | [Private Data]  |
          | Trains Locally  |   | Trains Locally  |
          +-----------------+   +-----------------+

[ 5G STANDALONE NETWORK SLICING ]
  Physical 5G Radio -> gNodeB Small-Cell Radio Tower
         |
         +--- Slice 1: eMBB  -> 4K Inspection Video (High Bandwidth)
         +--- Slice 2: URLLC -> Robot Safety Interlock (<1ms Latency!)
         +--- Slice 3: mMTC  -> 100k Environmental Sensors (Low Power)""",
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
            "codeOrDiagram": "Federated Learning Loop:\n[ Global Model θ_t ]\n       |\n       +---> [ Edge Node 1 ] -> Trains on private data -> Returns θ1\n       +---> [ Edge Node 2 ] -> Trains on private data -> Returns θ2\n       |\n       v\n[ FedAvg Aggregation ]: θ_{t+1} = (n1/n)*θ1 + (n2/n)*θ2",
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
            "codeOrDiagram": "Digital Twin Graph Topology:\n[ High-Voltage Transformer ]\n       ├── Telemetry: Oil_Temperature (82.5 °C)\n       ├── Property:  Max_MVA_Rating (50 MVA)\n       ├── Command:   Trigger_Circuit_Breaker()\n       └── Relationship: 'feedsSubstation' -> [ Substation Alpha ]",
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
                "SST 3 (mMTC): 1,000,000 devices/km² connection density for low-power smart metering."
            ],
            "codeOrDiagram": "Network Slicing Allocation:\nPhysical Spectrum (3.7 GHz)\n├── [ SLICE 1: eMBB ]  -> 500 Mbps Bandwidth (High Throughput)\n├── [ SLICE 2: URLLC ] -> 1 ms Latency / 99.999% Reliability (Robotics)\n└── [ SLICE 3: mMTC ]  -> 100k Devices / Low Duty-Cycle (Sensors)",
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
        "topology": """[ 5 Industrial Plant Nodes ] (Decentralized Local Training)\n       ├── Node 1: Berlin Plant (5,000 samples)\n       ├── Node 2: Austin Plant (12,000 samples)\n       ├── Node 3: Tokyo Plant (3,000 samples)\n       ├── Node 4: Munich Plant (8,000 samples)\n       └── Node 5: London Plant (4,000 samples)\n                     |\n                     v (Upload Weight Deltas Only)\n       [ Central Parameter Server: FedAvg Aggregation ]""",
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
}
