#!/usr/bin/env python3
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
            print("\n>>> [NETWORK EVENT] Backhaul Cellular Link DROPPED! Enabling Local Store-and-Forward Buffer <<<\n")
        elif step == 23:
            network_online = True
            print("\n>>> [NETWORK EVENT] Cellular Link RESTORED! Triggering FIFO Queue Drain <<<\n")
            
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
        
    print("\n=== Edge Filtering Efficiency Summary ===")
    print(f"Total Raw Samples Generated: {total_samples}")
    print(f"Uplinks Sent/Buffered:       {sent_samples} ({sent_samples/total_samples*100:.1f}%)")
    print(f"Redundant Samples Filtered:  {suppressed_samples} ({suppressed_samples/total_samples*100:.1f}% bandwidth saved!)")
    print("=========================================")

if __name__ == '__main__':
    run_edge_simulation()
