"""
Module 4: Platforms, Data Management, and Integration
Cloud IoT Platforms, Digital Shadows/Twins, EMQX Clustering, Apache Kafka Event Streaming, and Integration APIs.
"""

MODULE_4 = {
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
                "content": """An enterprise cloud IoT platform is not merely a database with a web interface; it is a high-concurrency, asynchronous event-driven system structured into five distinct operational tiers:

1. Ingestion Tier (The Edge Front-Door):
Terminates hundreds of thousands of concurrent TCP/TLS sessions from devices. Must be horizontally scalable, non-blocking, and capable of handling sudden post-outage reconnection storms. Powered by clustered MQTT brokers like EMQX or HiveMQ.

2. Device Twin / Digital Shadow Engine:
Maintains the last-known state, desired configuration, and operational metadata of every physical asset. If a device is asleep in a field, the cloud application updates the 'desired' state in the Digital Shadow. When the device wakes up 12 hours later, it synchronizes state automatically.

3. Rules Engine:
Evaluates incoming telemetry streams in real time using SQL-like expressions (e.g., SELECT payload.temp FROM 'factory/+/telemetry' WHERE payload.temp > 85.0). Routes matching events to downstream microservices, alert notifications, or data pipelines without code compilation.

4. Streaming & Persistence Tier:
Durable append-only commit logs (Apache Kafka) that decouple high-speed ingestion from downstream storage engines (InfluxDB for time-series, PostgreSQL for relational assets, S3 for cold data lakes).

5. Enterprise Integration Tier:
Exposes telemetry and command interfaces to third-party ERP, MES, and analytics systems via REST APIs, WebSockets, and GraphQL.""",
                "formula": "Cloud Ingestion Throughput (MB/s) = (N_devices × Message_Rate_Hz × Payload_Bytes) / (1024 × 1024)"
            },
            {
                "heading": "2. High-Throughput MQTT Ingestion: EMQX Clustering Mechanics",
                "content": """Traditional web application servers (like Node.js or Django) cannot handle 500,000 persistent idle TCP connections because each thread consumes significant kernel memory and context-switching overhead.

EMQX is built on Erlang/OTP, utilizing the BEAM virtual machine and lightweight actor-based processes:
• Lightweight Processes: Each MQTT client connection is managed by an independent Erlang process requiring only ~2.5 KB of memory. A single modern server can host over 2,000,000 concurrent MQTT connections!
• Mria Distributed Database: Manages routing tables and client session states across cluster nodes using an optimized gossip/Raft consensus protocol.
• Shared Subscriptions: Feature ($share/group_name/topic) where incoming messages are load-balanced in round-robin fashion across multiple subscriber worker nodes, preventing single-consumer bottlenecks.""",
                "code": """# EMQX Rule Engine SQL Definition
# Real-time anomaly detection and routing directly at the broker layer
SELECT
    clientid as device_id,
    payload.temperature_c as temp,
    payload.vibration_rms as vib,
    timestamp as event_time
FROM
    "factory/+/telemetry"
WHERE
    payload.temperature_c > 80.0 OR payload.vibration_rms > 0.8
ACTIONS
    republish("alerts/critical/overheat", "${payload}"),
    kafka_publish("telemetry-anomalies", "${payload}")"""
            },
            {
                "heading": "3. The Architectural Division: Why MQTT Brokers Do Not Replace Apache Kafka",
                "content": """A frequent mistake made by enterprise software architects is attempting to use an MQTT broker as a permanent data store, or conversely, attempting to connect 100,000 edge sensors directly to Apache Kafka.

MQTT Brokers vs. Apache Kafka:

1. MQTT Broker (Transient Message Router):
• Purpose: Optimized for massive edge client fan-in over lossy, low-bandwidth wireless networks.
• Connection Model: Hundreds of thousands of persistent client connections, lightweight keep-alives, QoS handshakes, and individual client topic filtering.
• Storage: Transient! Once a message is delivered to active subscribers, it is discarded from broker RAM. If a consumer crashes and restarts 3 hours later, it has lost all intervening messages (unless retained QoS 1 with persistent sessions is enabled, which degrades broker performance).

2. Apache Kafka (Distributed Append-Only Commit Log):
• Purpose: Optimized for massive sequential read/write throughput and durable long-term event retention.
• Connection Model: Designed for internal backend microservices (tens to hundreds of high-speed TCP connections); cannot manage 100,000 edge devices directly.
• Storage: Persistent and immutable! Messages are appended to sequential disk log segments and retained for days, weeks, or months. Consumers manage their own read position (Offset), allowing them to replay historical data or pause during processing spikes without dropping records.""",
                "formula": "System Topology: [ 100,000 Edge Devices ] -> (MQTT/mTLS) -> [ EMQX Broker ] -> (Kafka Bridge) -> [ Apache Kafka ] -> [ Consumers ]"
            },
            {
                "heading": "4. Apache Kafka Core Architecture: Topics, Partitions, and Consumer Groups",
                "content": """Kafka achieves horizontal scalability through Partitioning:

• Topics and Partitions:
A Kafka Topic is divided into multiple Partitions. Each partition is an ordered, immutable sequence of records stored on disk. Writes to a single partition are strictly ordered.
• Partition Key Hashing:
When an IoT gateway publishes a message with a Key (e.g., Device ID 'motor_berlin_01'), Kafka hashes the key: Partition = MurmurHash2(Key) % Total_Partitions. This guarantees that all telemetry from a specific physical device always lands in the exact same partition, preserving chronological ordering!
• Consumer Groups & Horizontal Scaling:
Downstream analytics services join a Consumer Group. Kafka assigns each partition to exactly one consumer within that group.
- If you have 10 partitions and 5 consumer worker pods, each worker processes 2 partitions.
- If you have 10 partitions and 10 workers, each processes 1 partition (maximum parallel efficiency).
- If you have 10 partitions and 15 workers, 5 workers sit completely idle! (A partition cannot be split across multiple consumers in the same group).
• Consumer Lag:
The difference between the latest offset written to the partition log and the current offset processed by the consumer: Lag = Log_End_Offset - Current_Consumer_Offset. Rising consumer lag is the primary operational metric indicating downstream system overload!""",
                "code": """# Python Kafka High-Throughput Consumer with Manual Commit
from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'iot-telemetry-partitioned',
    group_id='influxdb-writer-group',
    bootstrap_servers=['localhost:9092'],
    enable_auto_commit=False, # Manual offset commit for At-Least-Once reliability
    auto_offset_reset='latest',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

for message in consumer:
    record = message.value
    # Process record and write to database...
    write_to_influxdb(record)
    consumer.commit() # Commit offset only after successful write!"""
            },
            {
                "heading": "5. Integration Interfaces: REST vs. WebSockets vs. GraphQL",
                "content": """Enterprise systems require different API styles depending on operational latency and query complexity:

1. RESTful Management APIs (HTTP/1.1 or HTTP/2):
• Best for: Administrative CRUD operations (provisioning new devices, querying device metadata, triggering firmware updates, modifying alert thresholds).
• Limitation: High overhead and polling latency; terrible for real-time live charting.

2. WebSockets (Full-Duplex Streaming):
• Best for: Real-time operational dashboards (e.g., streaming live vibration metrics at 20 Hz to a technician's browser interface).
• Mechanism: Single HTTP handshake upgraded to a persistent, bidirectional binary/text TCP socket. The server pushes updates to the UI with sub-millisecond latency.

3. GraphQL (Query Federation):
• Best for: Complex enterprise applications that need to join data across multiple backend sources (e.g., fetching a device's current GPS location from InfluxDB, its serial number from PostgreSQL, and its maintenance history from SAP in a single client query).
• Advantage: Eliminates over-fetching and under-fetching; clients request only the specific fields required.""",
                "code": """# GraphQL Query Example for Unified IoT Asset Dashboard
query GetMotorDiagnostics($deviceId: ID!) {
  device(id: $deviceId) {
    serialNumber
    installationDate
    currentStatus # From Relational DB
    liveTelemetry { # From InfluxDB Time-Series
      temperatureCelsius
      vibrationRms
      timestamp
    }
    maintenanceWorkOrders(status: "OPEN") { # From Enterprise SAP ERP
      orderId
      scheduledDate
      technicianName
    }
  }
}"""
            }
        ],
        "caseStudy": {
            "title": "National Smart Grid Power Substation Ingestion (100,000 Smart Meters)",
            "scenario": "A national electrical transmission operator modernized its grid by installing smart meters across 100,000 high-voltage transformers and commercial substations. The system required ingesting 3-phase voltage, current, power factor, and harmonic distortion telemetry every 10 seconds (10,000 incoming telemetry frames per second) with zero data loss.",
            "problem": "The original system routed all MQTT traffic directly into an enterprise relational database (PostgreSQL) using an ORM. Under peak industrial load, database connection pools exhausted, disk I/O saturated at 100%, and incoming messages were dropped by the thousands.",
            "architecture": """1. Edge Tier: 100,000 meters publishing Protobuf payloads over TLS to an EMQX 3-node cluster.
2. Broker Decoupling: EMQX Rule Engine streaming directly into an Apache Kafka topic configured with 32 partitions.
3. Stream Ingestion: A dedicated Consumer Group (16 worker pods running in Kubernetes) pulling from Kafka in batches of 500 records.
4. Storage: High-write throughput Time-Series Engine (InfluxDB v2) using Line Protocol batches.
5. Operational Dashboard: Grafana 10 displaying substation health with alerting rules routed to PagerDuty.""",
            "outcome": "Ingestion throughput stabilized at 10,000 msgs/second with average end-to-end latency under 120 milliseconds. The Kafka buffer absorbed a 4-hour scheduled database maintenance window without dropping a single meter telemetry packet."
        },
        "workedExample": {
            "title": "Kafka Partition Sizing and Consumer Lag Mitigation Calculation",
            "problem": "An IoT fleet generates an aggregate ingestion rate of 60,000 telemetry messages per second. A single consumer worker thread can process, transform, and commit 2,500 messages per second. (a) Calculate the minimum number of Kafka partitions required to handle the steady-state load with 30% headroom. (b) If downstream database maintenance slows worker processing to 1,500 msgs/sec for 20 minutes, calculate the accumulated Consumer Lag. (c) How many temporary worker pods must be added to drain the lag back to zero within 10 minutes?",
            "stepByStepSolution": """Step 1: Calculate Minimum Partitions with Headroom
• Target Throughput with 30% Headroom = 60,000 × 1.30 = 78,000 msgs/second.
• Worker Capacity = 2,500 msgs/second.
• Partitions Required = 78,000 / 2,500 = 31.2 partitions.
• Round up to next power of 2: Target = 32 Partitions.
(Since a Kafka partition can only be consumed by at most one worker in a consumer group, 32 partitions allows scaling up to 32 parallel workers).

Step 2: Calculate Accumulated Consumer Lag During Database Slowdown
• Ingestion Rate = 60,000 msgs/second.
• Degraded Worker Processing Rate = 32 workers × 1,500 msgs/sec = 48,000 msgs/second.
• Lag Accumulation Rate = 60,000 - 48,000 = 12,000 msgs/second deficit.
• Outage Duration = 20 minutes = 1,200 seconds.
• Total Accumulated Consumer Lag = 12,000 msgs/sec × 1,200 sec = 14,400,000 messages!

Step 3: Calculate Recovery Sizing to Drain Lag in 10 Minutes
• Recovery Time Available = 10 minutes = 600 seconds.
• Incoming messages during recovery = 600 sec × 60,000 msgs/sec = 36,000,000 messages.
• Total messages to process in 10 minutes = 14,400,000 (backlog) + 36,000,000 (new) = 50,400,000 messages.
• Required Aggregate Processing Rate = 50,400,000 / 600 sec = 84,000 msgs/second.
• Once the database recovers, workers process at normal 2,500 msgs/second.
• Total Workers Needed = 84,000 / 2,500 = 33.6 workers.
• However, since we only have 32 partitions, 32 workers is the absolute maximum!
• Max 32 workers throughput = 32 × 2,500 = 80,000 msgs/second.
• Drain Rate = 80,000 - 60,000 = 20,000 msgs/second net recovery.
• Actual Drain Time = 14,400,000 / 20,000 = 720 seconds (12.0 minutes).""",
            "conclusion": "With 32 partitions and 32 parallel consumer workers, the entire 14.4-million-message lag backlog is fully drained within 12 minutes of database recovery."
        }
    },
    "teacherNotes": {
        "eli5": "Think of an MQTT broker like the central post office: mail carriers (sensors) drop off letters, and postal workers instantly hand them out to waiting recipients. If a recipient isn't home, the letter is lost. Apache Kafka is like a giant library of locked filing cabinets: every single letter that arrives is permanently date-stamped and filed in order in a specific drawer (partition). Workers can read from the drawers as fast or as slow as they want; even if all workers take a lunch break, the filing cabinets hold the letters safely without losing a single page.",
        "icebreaker": "Ask the trainees: 'If your smart meter fleet sends 100,000 readings per second, why can't we just write an API that inserts each reading directly into PostgreSQL using Python SQLAlchemy?' Let them realize that relational database row locks, index re-balancing, and connection pool exhaustion will crash the database in seconds.",
        "liveDemo": "Open the EMQX web dashboard live on port 18083 (admin / public). Show the trainees the active clients, incoming message rate gauges, and topic metrics. Then run the Capstone verification script to show 3 MQTT packets arriving in EMQX, bridging into InfluxDB, and rendering in Grafana within 50 milliseconds.",
        "whiteboard": """DRAW THE ENTERPRISE CLOUD INGESTION PIPELINE:

[ 100,000 Edge Nodes ] (Sensors / Gateways)
          |
     (MQTT / TLS Port 8883)
          v
+---------------------------------------+
| EMQX CLUSTER (3 Erlang Nodes)         |
|  - 100k Concurrent TLS Connections   |
|  - Rule Engine (SQL Filtering)        |
+---------------------------------------+
          |
     (Kafka Producer Sink)
          v
+---------------------------------------+
| APACHE KAFKA (Topic: iot-telemetry)   |
|  [Part 0] [Part 1] [Part 2] ... [P31] | -> Immutable Append-Only Log
+---------------------------------------+
          |
    (Consumer Group: 32 Worker Pods)
          v
+-------------------+   +--------------------+   +-------------------+
| InfluxDB Time-Ser |   | Anomaly Detection  |   | S3 Cold Data Lake |
| (Operational UI)  |   | (Real-time ML)     |   | (Long-term Arch.) |
+-------------------+   +--------------------+   +-------------------+""",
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
            "codeOrDiagram": "API Matrix:\n• REST:      GET /api/v1/devices/motor01/config (CRUD / Config)\n• WebSocket: ws://api/v1/telemetry/live (60 Hz Real-Time Dashboard)\n• GraphQL:   query { device { metadata, liveTelemetry, workOrders } }",
            "speakerNotes": "Conclude Module 4. Show how different enterprise personas consume IoT data: field technicians need real-time WebSockets; executive dashboards need aggregated GraphQL; ERP systems need REST."
        }
    ],
    "lab": {
        "title": "EMQX Ingestion & Kafka Event Streaming Pipeline",
        "overview": "Trainees verify the multi-tier Capstone pipeline: ingesting live telemetry frames into EMQX, monitoring broker connection metrics, and tracing message flow into time-series storage.",
        "topology": """[ Python Publisher ] ---> [ EMQX MQTT Broker (1883) ]\n                                  ├── Web Dashboard (18083)\n                                  └── Bridge Pipeline\n                                          v\n                                  [ InfluxDB (8086) ] ---> [ Grafana 10 (3000) ]""",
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
}
