"""
Module 7: Operations, Lifecycle Management, and DevSecOps
Zero-Touch Provisioning (LwM2M), Edge Observability (Prometheus/OpenTelemetry), K3s Container Orchestration, and GitOps Canary Rollouts.
"""

MODULE_7 = {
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
                "content": """Managing an enterprise IoT fleet of 100,000 devices requires formalizing every stage of the hardware lifecycle:

1. Factory Secret Injection (Birth):
During manufacturing, an automated test fixture injects a factory bootstrap key or unique device certificate into the secure element. JTAG debug ports are permanently disabled by blowing silicon eFuses.

2. Warehouse & Staging (Dormancy):
Devices sit in inventory boxes for up to 12 months. Battery-powered devices must remain in Ultra-Deep Sleep (quiescent current <1 µA) or use magnetic reed switches to prevent battery depletion before installation.

3. Field Commissioning (Onboarding):
An installation technician scans a QR code containing the device MAC address using a mobile app. The device powers on, registers with the cellular network, and executes Zero-Touch Provisioning (ZTP).

4. Operational In-Life Management:
Continuous monitoring of health metrics (battery voltage, radio RSSI/SNR, memory headroom, error counters), periodic TLS certificate renewals, and progressive firmware upgrades.

5. Decommissioning & Cryptographic Zeroization (Retirement):
When an asset is decommissioned, sold, or recycled, a cryptographically signed retirement command triggers 'Cryptographic Zeroization': all cryptographic keys, certificates, and cached flash memory are overwritten with zeros, preventing data recovery.""",
                "formula": "Fleet Availability = MTBF / (MTBF + MTTR)   (Mean Time Between Failures vs Mean Time To Recover)"
            },
            {
                "heading": "2. Zero-Touch Provisioning: The OMA LwM2M Bootstrap Architecture",
                "content": """Manual configuration (typing IP addresses or passwords on a laptop for each sensor) is impossible across thousands of devices. The Open Mobile Alliance (OMA) Lightweight M2M (LwM2M) standard formalizes automated Zero-Touch Provisioning (ZTP) over CoAP/DTLS:

The 4-Step LwM2M Bootstrap Sequence:
1. Factory State: The sensor ships containing only the URI and credentials of a secure LwM2M Bootstrap Server. It has zero knowledge of the enterprise production servers.
2. Bootstrap Request: Upon initial power-on, the device sends a CoAP POST 'Bootstrap Request' to the Bootstrap Server.
3. Credential Provisioning: The Bootstrap Server authenticates the device (via factory certificate), writes the production LwM2M Server URI, provisions new operational X.509 certificates, and configures Access Control Objects directly into the device's internal resource tree.
4. Operational Registration: The device closes the bootstrap session, connects to the production LwM2M Management Server, and enters normal operational service.

LwM2M Standardized Object Model:
Resources are organized into standard numerical object IDs:
• Object 0: LwM2M Security
• Object 1: LwM2M Server
• Object 2: Access Control
• Object 3: Device Information (Manufacturer, Serial Number, Battery Level, Reboot Command)
• Object 4: Connectivity Monitoring (Radio RSSI, Cell ID, Link Quality)
• Object 5: Firmware Update (Package URI, State, Update Command, Result Code)""",
                "code": """# OMA LwM2M Object Model Structure
/3/0/0  -> String: "Manufacturer Name"
/3/0/1  -> String: "Model Number"
/3/0/2  -> String: "Serial Number"
/3/0/4  -> Executable: Reboot Command (POST triggers MCU reset)
/3/0/9  -> Integer: Battery Level (e.g., 85%)

# Trigger Firmware Update via LwM2M Object 5:
# Write Update URI:
COAP PUT /5/0/1 "https://updates.enterprise-iot.com/v2.1.0_signed.bin"
# Execute Update:
COAP POST /5/0/2 (Trigger Update Execution)"""
            },
            {
                "heading": "3. Edge Observability: The Three Pillars (Metrics, Traces, and Logs)",
                "content": """Troubleshooting a distributed fleet scattered across thousands of remote locations requires comprehensive observability without saturating bandwidth:

1. Metrics (Prometheus Pull & Pushgateway):
Rather than streaming continuous logs, devices track numerical counters, gauges, and histograms locally:
• system_uptime_seconds (Counter)
• battery_voltage_volts (Gauge)
• radio_signal_snr_db (Gauge)
• transmission_errors_total (Counter)
Gateways expose an HTTP /metrics endpoint scraped periodically by a central Prometheus server.

2. Distributed Tracing (OpenTelemetry):
When a sensor reading travels from physical RS-485 -> Edge Gateway -> EMQX -> Kafka -> InfluxDB -> Grafana, how do you locate where latency occurred?
OpenTelemetry injects a standardized W3C Trace Context header (traceparent) into every message:
traceparent: 00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01
Each microservice records a Span linked to this Trace ID, allowing distributed tracing tools (Jaeger / Tempo) to visualize the exact millisecond breakdown across every hop.

3. Centralized Structured Logging (Fluentbit & Loki):
Raw text print statements are banned. Gateways format logs as structured JSON containing timestamp, severity level, component, and device ID, forwarded efficiently via Fluentbit to Grafana Loki.""",
                "formula": "Trace Context: traceparent = version (2h) - trace_id (32h) - parent_span_id (16h) - trace_flags (2h)"
            },
            {
                "heading": "4. Edge Container Orchestration: Lightweight Kubernetes (K3s)",
                "content": """Running complex analytics, protocol adapters, and computer vision models on edge gateways (Industrial PCs, Raspberry Pi CM4) requires container orchestration. Standard Kubernetes (k8s) consumes 2 GB+ of RAM just to run the control plane—unacceptable on resource-constrained edge hardware.

K3s (Lightweight Kubernetes by Rancher/SUSE):
• Memory Footprint: Complete control plane packaged into a single binary requiring less than 512 MB of RAM.
• Stripped Bloat: Removed legacy in-tree cloud providers and storage drivers; replaced heavy etcd with an embedded SQLite engine for single-node edge gateways.
• Production Capabilities: Full CNCF-certified Kubernetes supporting standard YAML manifests, Helm charts, Ingress, and Secrets.

Edge Node Constraints & Cgroups:
On edge gateways, an errant machine learning container must never starve the mission-critical Modbus safety poller of CPU or RAM. K3s enforces Linux Control Groups (cgroups):
• CPU Limits: cpu: '500m' (caps container to 0.5 CPU core).
• Memory Limits: memory: '256Mi' (if the container exceeds 256 MB, the Linux kernel terminates that specific container while leaving the rest of the gateway operational).""",
                "code": """# Kubernetes K3s Edge Gateway Pod Spec with Strict Resource Limits
apiVersion: apps/v1
kind: Deployment
metadata:
  name: edge-protocol-gateway
spec:
  replicas: 1
  template:
    spec:
      containers:
      - name: modbus-mqtt-bridge
        image: enterprise/edge-bridge:v2.1.0
        resources:
          limits:
            memory: "128Mi" # Hard ceiling: Kills container if leaked
            cpu: "250m"     # Max 25% of 1 CPU core
          requests:
            memory: "64Mi"
            cpu: "100m"
        securityContext:
          readOnlyRootFilesystem: true
          runAsNonRoot: true"""
            },
            {
                "heading": "5. DevSecOps: GitOps CI/CD Pipelines and Progressive Canary Rollouts",
                "content": """Pushing a firmware or container update simultaneously to 100,000 devices is catastrophic: a single undiscovered edge-case bug will brick the entire fleet simultaneously, causing massive enterprise downtime.

The GitOps Delivery Model:
Infrastructure and configuration are stored declaratively in a Git repository (e.g., GitHub / GitLab). Automated operators (ArgoCD or Fleet) reconcile the live edge cluster state with the Git repository.

Progressive Canary Rollout Waves:
Updates are deployed in sequential, controlled cohorts:
• Wave 1 (Internal Lab Canaries): 50 internal test devices (0.05% of fleet). Monitored for 24 hours.
• Wave 2 (Pioneer Cohort): 1,000 field devices (1% of fleet) across diverse geographic environments. Monitored for 48 hours.
• Wave 3 (Main Rollout Wave): 25,000 devices (25% of fleet).
• Wave 4 (General Availability): Remaining 75% of fleet.

Automated Circuit Breakers:
The CI/CD deployment orchestrator monitors Prometheus health metrics in real time during each wave. If the Error Rate breaches 0.5% or Device Reboots spike, the Circuit Breaker trips immediately:
1. Halts all further rollout waves.
2. Triggers an automated rollback to the previous Git commit.
3. Sends high-priority PagerDuty alerts to the DevSecOps team.""",
                "formula": "Canary Health Check: Error_Rate = Errors_{HTTP+MQTT} / Total_Transactions < Threshold_{Max} (0.5%)"
            }
        ],
        "caseStudy": {
            "title": "National Smart EV Charging Network (50,000 Roadside Chargers)",
            "scenario": "A national electric utility operated 50,000 public EV charging stations along highways and municipal curbsides. Each charger contained an embedded Linux edge computer running OCPP (Open Charge Point Protocol), payment processing, and grid balancing logic.",
            "problem": "An engineer pushed an untested firmware container update on a Friday evening to all 50,000 chargers simultaneously. The update contained an unhandled null pointer exception triggered whenever a customer tapped an RFID payment card. Within 2 hours, 48,000 chargers crashed and entered a bootloop, stranding thousands of electric vehicle drivers nationwide and inflicting $4.5M in brand damage and SLA penalties.",
            "architecture": """1. Edge Orchestration: Deployed lightweight K3s on all charging station edge computers.
2. GitOps with ArgoCD: Shifted configuration to a Git repository requiring pull-request peer reviews and automated Trivy CVE container vulnerability scans.
3. Canary Deployment Policy: Enforced a 4-wave rollout policy: Wave 1 = 100 internal chargers; Wave 2 = 1,000 chargers; Wave 3 = 10,000 chargers; Wave 4 = 38,900 chargers.
4. Automated Circuit Breakers: Prometheus monitored 'ocpp_transaction_error_rate'. If the error rate exceeded 0.2% on any wave, ArgoCD automatically aborted the deployment and restored the previous container version in under 45 seconds.""",
            "outcome": "Three months later, a flawed billing module bug was caught during Wave 1 (100 chargers). The automated circuit breaker tripped in 90 seconds, saving 49,900 chargers from disruption and achieving 99.98% operational uptime."
        },
        "workedExample": {
            "title": "Canary Rollout Schedule, Risk Exposure, and MTTR Calculation",
            "problem": "An enterprise IoT fleet consists of 100,000 connected smart electricity meters. A critical security firmware patch must be rolled out. The deployment strategy uses 4 canary waves: Wave 1 (1%), Wave 2 (5%), Wave 3 (25%), and Wave 4 (69%). Each wave requires a 24-hour bake time. (a) Calculate the exact number of devices upgraded in each wave. (b) If a hidden bug causes a crash in 10% of upgraded devices, calculate the number of failed devices under the Canary strategy vs an immediate 100% 'Big Bang' rollout. (c) If restoring a failed device via over-the-air rollback takes 8 minutes, calculate the Mean Time To Recover (MTTR) under both scenarios.",
            "stepByStepSolution": """Step 1: Calculate Wave Device Distribution
• Total Fleet Size = 100,000 devices.
• Wave 1 (1%):   100,000 × 0.01 = 1,000 devices (Bake time: 24h).
• Wave 2 (5%):   100,000 × 0.05 = 5,000 devices (Bake time: 24h).
• Wave 3 (25%):  100,000 × 0.25 = 25,000 devices (Bake time: 24h).
• Wave 4 (69%):  100,000 × 0.69 = 69,000 devices (Final wave).
• Total Rollout Duration = 3 waves × 24 hours = 72 hours (3 days) to 100% completion.

Step 2: Compare Blast Radius (Failed Devices) on Hidden Bug
Suppose a hidden memory leak causes 10% of upgraded devices to crash:
• Scenario A: Immediate 100% Big Bang Rollout
  Failed Devices = 100,000 × 0.10 = 10,000 failed electricity meters!
  Consequence: Catastrophic utility outage, major regulatory fines, and grid instability.

• Scenario B: Progressive Canary Rollout (Caught in Wave 1)
  During Wave 1, only 1,000 devices are running the new firmware.
  Failed Devices = 1,000 × 0.10 = 100 devices.
  The automated Prometheus circuit breaker detects the 10% crash rate within 15 minutes of Wave 1 launch.
  The deployment is instantly halted. Waves 2, 3, and 4 are NEVER deployed!
  Net Devices Saved = 10,000 - 100 = 9,900 devices protected from failure (99% reduction in blast radius!).

Step 3: Calculate Recovery Time and Operational Impact
• Rollback execution per device = 8 minutes.
• Under Big Bang: 10,000 crashed devices requiring technician truck rolls or saturated cellular rollback bandwidth -> Network saturated, recovery takes days.
• Under Canary: 100 devices rolled back over cellular in under 10 minutes (MTTR = 10 minutes).""",
            "conclusion": "Progressive canary rollouts reduce deployment blast radius by 99%, transforming what would have been a catastrophic enterprise disaster into a minor, contained operational incident."
        }
    },
    "teacherNotes": {
        "eli5": "A canary rollout is named after coal miners who carried a canary into the coal mine: if dangerous carbon monoxide gas was leaking, the canary got sick first, warning the miners to exit before anyone was hurt. In IoT, we deploy new code to 1% of our devices first (our digital canaries). If they crash, our automated circuit breakers immediately stop the rollout and save the other 99% of our fleet from danger.",
        "icebreaker": "Ask the room: 'Who here has ever pushed a code update on a Friday afternoon that crashed production?' Let them laugh, and then ask: 'Now imagine that code update went to 100,000 sensors on utility poles across 5 countries with no physical keyboards or screens. How do you fix it?' This introduces DevSecOps and automated canary rollouts.",
        "liveDemo": "Open the terminal and run a Docker container simulation showing cgroup limits: run a Python script with an intentional memory leak inside a container capped at 64MB of RAM. Show the trainees the kernel dmesg log where the Linux OOM killer terminates only that single container, while the rest of the system continues running unaffected.",
        "whiteboard": """DRAW THE GITOPS CANARY PIPELINE ON THE CHALKBOARD:

[ Git Repository ] (github.com/enterprise/iot-firmware)
        |
   (git push commit: v2.1.0)
        v
[ CI/CD Pipeline ] -> [ Trivy CVE Security Scan ] -> [ ECDSA Signer ]
        |
        v
[ ArgoCD / Fleet Orchestrator ]
        |
        +-----> WAVE 1: [ 1% Canaries ] (1,000 Devices)
        |            |
        |       (Prometheus Monitoring: Error Rate < 0.5%?)
        |            ├── [ BREACH! ] -> TRIPPED CIRCUIT BREAKER (AUTO-ROLLBACK)
        |            └── [ HEALTHY ]
        v                  |
   WAVE 2: [ 5% Cohort ]   | (After 24h Bake Time)
        v                  |
   WAVE 3: [ 25% Fleet ] <-+
        v
   WAVE 4: [ 100% General Availability ]""",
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
                "Dormancy: Ultra-deep sleep warehouse staging (<1 µA battery preservation).",
                "Onboarding: Automated Zero-Touch Provisioning (ZTP) via LwM2M Bootstrap.",
                "Retirement: Cryptographic Zeroization erasing all private keys and certificates."
            ],
            "codeOrDiagram": "Device Lifecycle Stages:\n[ Silicon Factory ] -> [ Warehouse ] -> [ Field Installation ] -> [ In-Life Operation ] -> [ Decommission ]\n  Inject Root Keys       Dormant <1µA      ZTP / LwM2M Join         Canary Updates           Zeroize Keys",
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
        "topology": """[ GitOps Repository ] ---> [ ArgoCD Orchestrator ] ---> [ Fleet Rollout Engine ]\n                                                                ├── Wave 1: 1% Canaries\n                                                                └── Circuit Breaker Monitor\n                                                                        ├── Error Spike? -> ROLLBACK\n                                                                        └── Healthy? -> Next Wave""",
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
}
