# IoT Solutions Teacher Qualification & Mastery Academy

An interactive learning portal, service orchestration control center, and containerized hands-on lab suite covering end-to-end **Industrial & Enterprise IoT Systems** — from physical-layer telemetry and edge deadband filtering to MQTT/Kafka streaming, security/OTA signing, K3s/DevSecOps, and digital twins.

## Repository Layout

- **`frontend/`** — React 19 + TypeScript + Vite + Tailwind CSS v4 interactive learning academy UI (`curriculum.ts` across Modules 0–9, interactive calculators, quizzes, and service status views).
- **`labs/`** — Runnable Docker Compose infrastructure and Python simulation scripts:
  - `docker-compose.yml` — EMQX v5 MQTT broker (`1883`/`18083`), Apache Kafka KRaft (`9092`), InfluxDB v2 (`8086`), Grafana (`3000`), ThingsBoard (`9090`), and Node-RED (`1880`).
  - `module0_signal_to_cloud.py`, `edge_deadband_gateway.py`, `serialization_benchmark.py`, `secure_ota_signer.py`, `federated_learning_sim.py`, `emergency_troubleshooter.py`, `verify_capstone_pipeline.py`.
- **`service_manager.py`** (`iot-ctl`, `iot-ui`, `service-hub`) — Multi-tier Python CLI and self-contained control dashboard for starting, stopping, inspecting, and testing the Docker lab stack and frontend.
- **`curriculum_data/` & `curriculum/`** — Python source definitions (`module0.py` – `module9.py`) and [master_teacher_exam_book.md](curriculum/master_teacher_exam_book.md).
- **`index.html` & `app.js`** — Standalone vanilla HTML/Tailwind/JS portal variant alongside the `frontend/` React app.

## Curriculum Modules

0. **Foundational Recap & Conceptual Ramp-Up** — Signal path, ADC quantization, serial buses (UART/I2C/SPI), RS-485, HTTP vs. MQTT
1. **Reference Architectures, Stakeholder Economics & Monetization Models** — Fleet TCO, cellular NB-IoT vs. private LoRaWAN, SLAs
2. **Architecture, Edge Computing, and Frameworks** — Deterministic firmware, Modbus-to-MQTT translation, deadband filtering, SQLite store-and-forward
3. **Connectivity, Networking, and Protocols** — Wireless LPWAN fundamentals, LoRaWAN Time-on-Air, binary serialization
4. **Platforms, Data Management, and Integration** — EMQX clustering, Apache Kafka event streaming, digital shadows/twins
5. **Analytics, Intelligence, and Visualization** — Time-series storage engines, stream windowing, TinyML INT8 quantization, predictive maintenance
6. **Security, Privacy, and Trust Management** — STRIDE threat modeling, hardware root of trust (ATECC608/TPM), ECDSA firmware signing, dual-bank A/B secure OTA
7. **Operations, Lifecycle Management, and DevSecOps** — LwM2M zero-touch provisioning, Prometheus/OpenTelemetry, K3s, GitOps canary rollouts
8. **Enterprise, Telecom, and Edge Integration** — Federated learning (FedAvg), DTDL v2 digital twins, 5G core slicing, eUICC eSIM
9. **Governance, Strategy, and Capstone Project** — Green IoT, post-quantum cryptography (PQC), spectrum regulations, end-to-end capstone verification

## Quick Start

### 1. Run the Frontend Academy UI
```bash
cd frontend
npm install
npm run dev
```

### 2. Launch the Lab Infrastructure & Service Manager
Requires Docker / Docker Compose and Python 3.10+:
```bash
# Start the local service-manager dashboard (default port 5174)
python3 service_manager.py ui

# Or manage lab services directly from the CLI
python3 service_manager.py status
python3 service_manager.py start all
python3 service_manager.py test
```

> **Note on Lab Credentials:** The credentials in `labs/docker-compose.yml` and lab scripts (e.g., EMQX, InfluxDB, Grafana local defaults, and `secure_ota_signer.py` demo key) are strictly for local educational lab containers—do not reuse them in production environments.

## License

[MIT](LICENSE)
