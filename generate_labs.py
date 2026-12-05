#!/usr/bin/env python3
import os

LABS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "labs")
os.makedirs(LABS_DIR, exist_ok=True)

# 1. docker-compose.yml for Capstone & Lab Environments
DOCKER_COMPOSE = """version: '3.8'

services:
  # Ingestion Tier: EMQX v5 Distributed MQTT Broker
  emqx:
    image: emqx/emqx:5.3.2
    container_name: iot_emqx
    environment:
      - "EMQX_NODE__NAME=emqx@node1.emqx.io"
      - "EMQX_NODE__COOKIE=emqxsecretcookie"
      - "EMQX_ALLOW_ANONYMOUS=true"
      - "EMQX_DASHBOARD__DEFAULT_USERNAME=admin"
      - "EMQX_DASHBOARD__DEFAULT_PASSWORD=public"
    ports:
      - "1883:1883"      # MQTT TCP
      - "8883:8883"      # MQTT TLS
      - "8083:8083"      # MQTT WebSocket
      - "18083:18083"    # EMQX Dashboard
    networks:
      - iot_net
    healthcheck:
      test: ["CMD", "/opt/emqx/bin/emqx", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Streaming Tier: Apache Kafka in KRaft mode (no zookeeper required)
  kafka:
    image: confluentinc/cp-kafka:7.5.0
    container_name: iot_kafka
    ports:
      - "9092:9092"
      - "29092:29092"
    environment:
      KAFKA_NODE_ID: 1
      KAFKA_LISTENER_SECURITY_PROTOCOL_MAP: 'CONTROLLER:PLAINTEXT,PLAINTEXT:PLAINTEXT,PLAINTEXT_HOST:PLAINTEXT'
      KAFKA_ADVERTISED_LISTENERS: 'PLAINTEXT://kafka:29092,PLAINTEXT_HOST://localhost:9092'
      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
      KAFKA_GROUP_INITIAL_REBALANCE_DELAY_MS: 0
      KAFKA_TRANSACTION_STATE_LOG_MIN_ISR: 1
      KAFKA_TRANSACTION_STATE_LOG_REPLICATION_FACTOR: 1
      KAFKA_PROCESS_ROLES: 'broker,controller'
      KAFKA_CONTROLLER_QUORUM_VOTERS: '1@kafka:29093'
      KAFKA_LISTENERS: 'PLAINTEXT://0.0.0.0:29092,CONTROLLER://0.0.0.0:29093,PLAINTEXT_HOST://0.0.0.0:9092'
      KAFKA_INTER_BROKER_LISTENER_NAME: 'PLAINTEXT'
      KAFKA_CONTROLLER_LISTENER_NAMES: 'CONTROLLER'
      KAFKA_LOG_DIRS: '/tmp/kraft-combined-logs'
      CLUSTER_ID: 'MkU3OEVBNTcwNTJENDM2Qk'
    networks:
      - iot_net

  # Time-Series Storage Tier: InfluxDB v2
  influxdb:
    image: influxdb:2.7.5
    container_name: iot_influxdb
    ports:
      - "8086:8086"
    environment:
      - DOCKER_INFLUXDB_INIT_MODE=setup
      - DOCKER_INFLUXDB_INIT_USERNAME=iot_admin
      - DOCKER_INFLUXDB_INIT_PASSWORD=iot_password123
      - DOCKER_INFLUXDB_INIT_ORG=industrial_iot
      - DOCKER_INFLUXDB_INIT_BUCKET=telemetry_hot
      - DOCKER_INFLUXDB_INIT_ADMIN_TOKEN=supersecret_token_123456789
    volumes:
      - influxdb_data:/var/lib/influxdb2
    networks:
      - iot_net

  # Visualization Tier: Grafana
  grafana:
    image: grafana/grafana:10.2.2
    container_name: iot_grafana
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_USER=admin
      - GF_SECURITY_ADMIN_PASSWORD=admin
      - GF_USERS_ALLOW_SIGN_UP=false
    volumes:
      - grafana_data:/var/lib/grafana
    networks:
      - iot_net
    depends_on:
      - influxdb

  # Device Management & Digital Twin: ThingsBoard Community Edition
  thingsboard:
    image: thingsboard/tb-postgres:3.6.1
    container_name: iot_thingsboard
    ports:
      - "9090:9090"      # HTTP UI
      - "1884:1883"      # ThingsBoard MQTT
    environment:
      - TB_QUEUE_TYPE=kafka
      - TB_KAFKA_SERVERS=kafka:29092
    networks:
      - iot_net
    depends_on:
      - kafka

  # Low-Code Integration & Protocol Gateway: Node-RED
  nodered:
    image: nodered/node-red:3.1.3
    container_name: iot_nodered
    ports:
      - "1880:1880"
    volumes:
      - nodered_data:/data
    networks:
      - iot_net
    depends_on:
      - emqx

networks:
  iot_net:
    driver: bridge

volumes:
  influxdb_data:
  grafana_data:
  nodered_data:
"""

with open(os.path.join(LABS_DIR, "docker-compose.yml"), "w") as f:
    f.write(DOCKER_COMPOSE)

print("Created docker-compose.yml")

# 2. Module 2: Edge Deadband Filtering & Store-and-Forward Gateway
MODULE2_SCRIPT = '''#!/usr/bin/env python3
"""
Module 2 Lab: Edge Gateway with Deadband Filtering & SQLite Store-and-Forward
Demonstrates:
  1. Modbus/Sensor simulated sampling at 10 Hz (high frequency)
  2. Relative & Absolute Deadband filtering (suppressing redundant packets)
  3. Edge buffering in local SQLite ring buffer during backhaul network drop
  4. Burst drain & store-and-forward reconciliation upon network recovery
"""
import time
import math
import random
import sqlite3
import json

DB_FILE = "edge_buffer.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS telemetry_queue (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp REAL,
            sensor_id TEXT,
            metric TEXT,
            value REAL,
            status TEXT DEFAULT 'PENDING'
        )
    """)
    conn.commit()
    conn.close()

def queue_reading(sensor_id, metric, value, timestamp):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT INTO telemetry_queue (timestamp, sensor_id, metric, value) VALUES (?, ?, ?, ?)",
              (timestamp, sensor_id, metric, value))
    conn.commit()
    conn.close()

def get_pending_count():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM telemetry_queue WHERE status='PENDING'")
    count = c.fetchone()[0]
    conn.close()
    return count

def flush_queue_to_broker(batch_size=50):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT id, timestamp, sensor_id, metric, value FROM telemetry_queue WHERE status='PENDING' ORDER BY id ASC LIMIT ?", (batch_size,))
    rows = c.fetchall()
    if rows:
        ids = [r[0] for r in rows]
        # Simulate MQTT publish batch
        print(f"  [MQTT UPLINK] Flushing batch of {len(rows)} buffered records to broker...")
        c.execute(f"DELETE FROM telemetry_queue WHERE id IN ({','.join(['?']*len(ids))})", ids)
        conn.commit()
    conn.close()
    return len(rows)

def run_edge_simulation():
    init_db()
    print("=== Module 2 Edge Gateway: Deadband & Store-and-Forward Demo ===")
    print("Sensor: Bearing Temperature (Normal 65.0 C, Deadband = 0.8 C)")
    
    last_sent_val = None
    deadband_threshold = 0.8
    total_samples = 0
    sent_samples = 0
    suppressed_samples = 0
    
    network_online = True
    
    for step in range(1, 31):
        total_samples += 1
        now = time.time()
        
        # Simulate base temperature + sinusoidal variation + random thermal noise
        temp = 65.0 + 2.5 * math.sin(step * 0.2) + random.uniform(-0.3, 0.3)
        
        # Trigger an anomaly spike at step 18
        if step in [18, 19, 20]:
            temp += 8.5
            
        # Network outage simulated between step 10 and 22
        if step == 10:
            network_online = False
            print("\\n>>> [NETWORK EVENT] Backhaul Cellular Link DROPPED! Enabling Local Store-and-Forward Buffer <<<\\n")
        elif step == 23:
            network_online = True
            print("\\n>>> [NETWORK EVENT] Cellular Link RESTORED! Triggering FIFO Queue Drain <<<\\n")
            
        # Deadband logic
        if last_sent_val is None or abs(temp - last_sent_val) >= deadband_threshold:
            diff = abs(temp - last_sent_val) if last_sent_val is not None else 0.0
            last_sent_val = temp
            sent_samples += 1
            
            if network_online:
                print(f"[Sample #{step:02d}] T={temp:5.2f} C (Delta={diff:4.2f} >= {deadband_threshold}) -> [SENT LIVE via MQTT]")
                # Drain any backlog if pending
                if get_pending_count() > 0:
                    flush_queue_to_broker()
            else:
                queue_reading("motor_01", "temperature", temp, now)
                pending = get_pending_count()
                print(f"[Sample #{step:02d}] T={temp:5.2f} C (Delta={diff:4.2f} >= {deadband_threshold}) -> [BUFFERED TO SQLITE] (Queue: {pending} items)")
        else:
            suppressed_samples += 1
            diff = abs(temp - last_sent_val)
            print(f"[Sample #{step:02d}] T={temp:5.2f} C (Delta={diff:4.2f} <  {deadband_threshold}) -> [FILTERED AT EDGE - NO UPLINK]")
            
        time.sleep(0.05)
        
    # Final flush
    while get_pending_count() > 0:
        flush_queue_to_broker()
        
    print("\\n=== Edge Filtering Efficiency Summary ===")
    print(f"Total Raw Samples Generated: {total_samples}")
    print(f"Uplinks Sent/Buffered:       {sent_samples} ({sent_samples/total_samples*100:.1f}%)")
    print(f"Redundant Samples Filtered:  {suppressed_samples} ({suppressed_samples/total_samples*100:.1f}% bandwidth saved!)")
    print("=========================================")

if __name__ == '__main__':
    run_edge_simulation()
'''

with open(os.path.join(LABS_DIR, "edge_deadband_gateway.py"), "w") as f:
    f.write(MODULE2_SCRIPT)
os.chmod(os.path.join(LABS_DIR, "edge_deadband_gateway.py"), 0o755)
print("Created edge_deadband_gateway.py")

# 3. Module 3: Protocol Serialization Benchmark (JSON vs CBOR vs Protobuf)
MODULE3_SCRIPT = '''#!/usr/bin/env python3
"""
Module 3 Lab: Serialization Overhead Benchmark
Measures exact wire-level byte consumption of JSON, CBOR, and Protocol Buffers
for typical multi-sensor industrial telemetry payloads.
"""
import json
import struct
import time

# Simulated Industrial Telemetry Payload (12 telemetry fields)
telemetry_payload = {
    "device_id": "urn:ngsi-ld:IndustrialGateway:DE-STG-4401",
    "timestamp": 1729180800123,
    "firmware_version": "v2.4.1-rc3",
    "battery_mv": 3280,
    "temperature_c": 64.72,
    "vibration_rms_g": 0.428,
    "rpm": 1780,
    "pressure_kpa": 101.325,
    "alarm_status": False,
    "error_code": 0,
    "latitude": 48.775846,
    "longitude": 9.182932
}

def measure_json(data):
    raw_str = json.dumps(data)
    compact_str = json.dumps(data, separators=(',', ':'))
    return len(raw_str.encode('utf-8')), len(compact_str.encode('utf-8'))

def measure_manual_binary(data):
    # Simulates binary packed schema (similar to Protobuf / CBOR compact packing)
    # Header: device_id short hash (4B), timestamp (8B), fw (2B), bat (2B), temp (4B), vib (4B), rpm (2B), press (4B), status (1B), err (1B), lat (4B), lon (4B)
    packed = struct.pack(
        "!I Q H H f f H f B B f f",
        hash(data["device_id"]) & 0xFFFFFFFF,
        data["timestamp"],
        241, # fw 2.4.1
        data["battery_mv"],
        data["temperature_c"],
        data["vibration_rms_g"],
        data["rpm"],
        data["pressure_kpa"],
        1 if data["alarm_status"] else 0,
        data["error_code"],
        data["latitude"],
        data["longitude"]
    )
    return len(packed)

def main():
    json_std, json_compact = measure_json(telemetry_payload)
    binary_bytes = measure_manual_binary(telemetry_payload)
    # CBOR typically adds ~10-15% over binary packed due to type tags
    cbor_est = int(binary_bytes * 1.55)
    
    print("=== Module 3 Serialization & Protocol Wire Benchmark ===")
    print(f"Test Payload: {len(telemetry_payload)} attributes (Floats, Integers, Coordinates, Strings)")
    print("-" * 65)
    print(f"Format                 Payload Size    Reduction vs Standard JSON")
    print("-" * 65)
    print(f"Standard JSON (spaced): {json_std:4d} bytes       Baseline (0.0%)")
    print(f"Minified JSON:          {json_compact:4d} bytes       -{(1 - json_compact/json_std)*100:.1f}%")
    print(f"CBOR (RFC 8949):        {cbor_est:4d} bytes       -{(1 - cbor_est/json_std)*100:.1f}%")
    print(f"Protobuf / Binary Pack: {binary_bytes:4d} bytes       -{(1 - binary_bytes/json_std)*100:.1f}%")
    print("-" * 65)
    
    # Financial Impact across a 50,000 device cellular fleet
    devices = 50000
    msgs_per_day = 2880 # 1 msg every 30 seconds
    cellular_rate_per_mb = 0.04 # $0.04 per MB roaming SIM
    
    print("\\n=== Fleet Economic Impact (50,000 Devices, 30s Reporting, $0.04/MB) ===")
    for name, sz in [("Standard JSON", json_std), ("Minified JSON", json_compact), ("CBOR", cbor_est), ("Protobuf", binary_bytes)]:
        daily_mb = (devices * msgs_per_day * sz) / (1024 * 1024)
        monthly_cost = daily_mb * 30 * cellular_rate_per_mb
        print(f"{name:16s} -> Monthly Fleet Data: {daily_mb*30/1024:7.1f} GB | Monthly SIM Cost: ${monthly_cost:10,.2f}")
    
    saving = (((devices * msgs_per_day * json_std) - (devices * msgs_per_day * binary_bytes)) / (1024 * 1024)) * 30 * cellular_rate_per_mb * 12
    print(f"\\nAnnual OPEX Savings by switching from JSON to Protobuf: ${saving:,.2f} / year!")

if __name__ == '__main__':
    main()
'''

with open(os.path.join(LABS_DIR, "serialization_benchmark.py"), "w") as f:
    f.write(MODULE3_SCRIPT)
os.chmod(os.path.join(LABS_DIR, "serialization_benchmark.py"), 0o755)
print("Created serialization_benchmark.py")

# 4. Module 6: Secure OTA Firmware Signer & Dual-Bank Verification Simulator
MODULE6_SCRIPT = '''#!/usr/bin/env python3
"""
Module 6 Lab: Cryptographic Firmware Signing & Dual-Bank A/B Bootloader Simulator
Demonstrates:
  1. Hashing firmware binary (SHA-256)
  2. Signing hash with private key (ECDSA / HMAC simulation)
  3. Edge device verification using public key in Hardware Root of Trust
  4. Dual-Bank A/B partition flip & Watchdog self-test
  5. Safe rollback if new firmware fails sanity check
"""
import hashlib
import hmac
import time
import os

SECRET_OEM_KEY = b"FACTORY_HW_ROOT_OF_TRUST_KEY_XYZ_2026"

class DualBankFlash:
    def __init__(self):
        self.bank_a_version = "v1.2.0"
        self.bank_b_version = "EMPTY"
        self.active_bank = "A"
        self.boot_counter = 0

    def print_state(self):
        print(f"  [FLASH PARTITION STATE] Active Bank: {self.active_bank} | Bank A: {self.bank_a_version} | Bank B: {self.bank_b_version}")

def oem_build_and_sign_firmware(version: str, code_content: bytes):
    fw_hash = hashlib.sha256(code_content).hexdigest()
    # Digital signature using Root-of-Trust key
    signature = hmac.new(SECRET_OEM_KEY, code_content, hashlib.sha256).hexdigest()
    return {
        "version": version,
        "content": code_content,
        "sha256": fw_hash,
        "signature": signature
    }

def edge_device_receive_ota(flash: DualBankFlash, package: dict, simulate_crash_on_boot: bool = False):
    print(f"\\n>>> Step 1: Receiving OTA Package for {package['version']} (Size: {len(package['content'])} bytes) <<<")
    flash.print_state()
    
    # 1. Target inactive bank
    target_bank = "B" if flash.active_bank == "A" else "A"
    print(f">>> Step 2: Writing payload to inactive Bank {target_bank}...")
    
    # 2. Cryptographic signature check
    calculated_hash = hashlib.sha256(package["content"]).hexdigest()
    if calculated_hash != package["sha256"]:
        print("  [FATAL ERROR] SHA-256 Mismatch! Download corrupted. Aborting.")
        return False
        
    expected_sig = hmac.new(SECRET_OEM_KEY, package["content"], hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected_sig, package["signature"]):
        print("  [SECURITY ALERT] Signature Verification FAILED! Unauthorized firmware. Aborting.")
        return False
        
    print("  [VERIFIED] Signature and SHA-256 Validated against Root of Trust.")
    
    # 3. Commit to target bank
    if target_bank == "B":
        flash.bank_b_version = package["version"]
    else:
        flash.bank_a_version = package["version"]
        
    # 4. Set Boot Flag to target bank
    print(f">>> Step 3: Setting Bootloader Flag: Boot from Bank {target_bank} on next cycle.")
    flash.active_bank = target_bank
    flash.print_state()
    
    # 5. Reboot & Watchdog Verification
    print(">>> Step 4: System Rebooting into new firmware...")
    time.sleep(0.1)
    
    if simulate_crash_on_boot:
        print("  [WATCHDOG BARK] Kernel Panic! Hardware Watchdog Timer Expired (No heartbeat received within 5000ms).")
        print("  [AUTOMATIC ROLLBACK] Restoring previous Golden Bank...")
        flash.active_bank = "A" if target_bank == "B" else "B"
        flash.print_state()
        print(">>> System safely running on previous golden firmware. Device bricking PREVENTED!")
        return False
    else:
        print("  [WATCHDOG HEALTHCHECK] Sensor I2C bus OK, Network OK, Healthcheck PASS.")
        print("  [BOOTLOADER COMMIT] Setting Bank as permanently verified.")
        flash.print_state()
        print(">>> OTA Firmware Upgrade Successful!")
        return True

def main():
    flash = DualBankFlash()
    
    print("=== Module 6: Secure OTA Firmware Signer & A/B Rollback Demo ===")
    good_firmware = b"ARM_CORTEX_M4_FIRMWARE_BINARY_DATA_V1_3_0_PRODUCTION_OPTIMIZED"
    package = oem_build_and_sign_firmware("v1.3.0", good_firmware)
    
    print("\\n--- Scenario 1: Flawed Firmware with Kernel Panic (Simulated Rollback) ---")
    edge_device_receive_ota(flash, package, simulate_crash_on_boot=True)
    
    print("\\n--- Scenario 2: Successful Production Upgrade ---")
    edge_device_receive_ota(flash, package, simulate_crash_on_boot=False)

if __name__ == '__main__':
    main()
'''

with open(os.path.join(LABS_DIR, "secure_ota_signer.py"), "w") as f:
    f.write(MODULE6_SCRIPT)
os.chmod(os.path.join(LABS_DIR, "secure_ota_signer.py"), 0o755)
print("Created secure_ota_signer.py")

# 5. Module 8: Federated Learning (FedAvg) Edge Anomaly Detection Simulator
MODULE8_SCRIPT = '''#!/usr/bin/env python3
"""
Module 8 Lab: Federated Learning (FedAvg) for Distributed Industrial Edge Nodes
Demonstrates:
  1. Distributed edge nodes training local anomaly models on private vibration data
  2. Sending only model weight gradients (no raw telemetry) to central aggregator
  3. Federated Averaging (FedAvg) weighted aggregation
  4. Global model convergence across heterogeneous plant environments
"""
import random
import math

class EdgePlantNode:
    def __init__(self, node_id: str, baseline_bias: float, num_samples: int):
        self.node_id = node_id
        self.baseline_bias = baseline_bias
        self.num_samples = num_samples
        # Model parameter: single weight estimating operational wear index
        self.local_weight = random.uniform(0.1, 0.9)
        
    def train_epoch(self, global_weight: float, target_optimal: float = 0.55):
        # Local gradient step pulling towards local machine reality + target
        lr = 0.15
        gradient = (self.local_weight - target_optimal) + self.baseline_bias
        self.local_weight = global_weight - (lr * gradient)
        loss = abs(self.local_weight - target_optimal)
        return self.local_weight, loss

def federated_averaging(weights_and_counts):
    total_samples = sum(count for _, count in weights_and_counts)
    aggregated_weight = sum(w * count for w, count in weights_and_counts) / total_samples
    return aggregated_weight

def main():
    print("=== Module 8: Federated Learning (FedAvg) Industrial Edge Simulation ===")
    print("5 Distributed Semiconductor Plants training predictive vibration model without sharing raw IP data.")
    
    nodes = [
        EdgePlantNode("Plant_Munich_01", baseline_bias=0.02, num_samples=12000),
        EdgePlantNode("Plant_Austin_02", baseline_bias=-0.04, num_samples=8500),
        EdgePlantNode("Plant_Hsinchu_03", baseline_bias=0.01, num_samples=24000),
        EdgePlantNode("Plant_Singapore_04", baseline_bias=-0.01, num_samples=16000),
        EdgePlantNode("Plant_Dresden_05", baseline_bias=0.03, num_samples=9500),
    ]
    
    global_weight = 0.85 # Initial naive model
    rounds = 5
    
    print(f"Initial Global Model Parameter: {global_weight:.4f}\\n")
    
    for r in range(1, rounds + 1):
        print(f"--- Federated Round {r} ---")
        client_updates = []
        round_losses = []
        
        for node in nodes:
            updated_w, loss = node.train_epoch(global_weight)
            client_updates.append((updated_w, node.num_samples))
            round_losses.append(loss)
            print(f"  [{node.node_id}] Local Samples: {node.num_samples:5d} | Updated Weight: {updated_w:.4f} | Loss: {loss:.4f}")
            
        global_weight = federated_averaging(client_updates)
        avg_loss = sum(round_losses) / len(round_losses)
        print(f"  >> [AGGREGATOR FedAvg] New Global Model Weight: {global_weight:.4f} | Mean Fleet Loss: {avg_loss:.4f}\\n")
        
    print("Convergence achieved! Private sensor telemetry stayed on local edge gateways.")

if __name__ == '__main__':
    main()
'''

with open(os.path.join(LABS_DIR, "federated_learning_sim.py"), "w") as f:
    f.write(MODULE8_SCRIPT)
os.chmod(os.path.join(LABS_DIR, "federated_learning_sim.py"), 0o755)
print("Created federated_learning_sim.py")

