#!/usr/bin/env python3
"""
Module 0 Lab: The Signal-to-Cloud Physical Bit Journey
Demonstrates the fundamental transition from physical physics to cloud telemetry:
  1. Physical phenomenon (Temperature in Celsius)
  2. Transducer analog voltage generation (Thermistor / 0-3.3V)
  3. ADC Sampling & Quantization Error (8-bit vs 10-bit vs 12-bit)
  4. Serial Bus Framing (I2C vs Modbus RTU vs SPI)
  5. Network Payload Transformation (HTTP JSON vs MQTT Protobuf)
"""

import math
import struct
import json
import time

def simulate_adc(voltage, v_ref=3.3, bits=10):
    """Simulate Analog-to-Digital Converter quantization."""
    max_count = (1 << bits) - 1
    # Clamp voltage between 0 and v_ref
    clamped_v = max(0.0, min(v_ref, voltage))
    raw_count = int(round((clamped_v / v_ref) * max_count))
    measured_v = (raw_count / max_count) * v_ref
    quantization_error_v = abs(voltage - measured_v)
    return raw_count, measured_v, quantization_error_v

def temp_to_voltage(temp_c, temp_min=0.0, temp_max=100.0, v_ref=3.3):
    """Linearized transducer response: 0°C -> 0.5V, 100°C -> 3.0V."""
    fraction = (temp_c - temp_min) / (temp_max - temp_min)
    return 0.5 + fraction * (3.0 - 0.5)

def voltage_to_temp(voltage):
    """Inverse conversion: Voltage back to physical Celsius."""
    fraction = (voltage - 0.5) / (3.0 - 0.5)
    return fraction * 100.0

def main():
    print("==================================================================")
    print("   MODULE 0 RECAP: THE PHYSICAL-TO-DIGITAL SIGNAL CONVERTER LAB   ")
    print("==================================================================\\n")

    test_temperatures = [22.45, 65.18, 98.72]

    for temp in test_temperatures:
        ideal_v = temp_to_voltage(temp)
        print(f"--- Physical Scenario: Bearing Surface Heat = {temp:.2f} °C ---")
        print(f"  1. Transducer Analog Output: {ideal_v:.4f} Volts (Continuous Physics)")
        
        print("  2. ADC Quantization Resolution Comparison:")
        for bits in [8, 10, 12, 16]:
            count, meas_v, err_v = simulate_adc(ideal_v, v_ref=3.3, bits=bits)
            reconstructed_temp = voltage_to_temp(meas_v)
            temp_err = abs(temp - reconstructed_temp)
            print(f"     • {bits:2d}-bit ADC (0-{((1<<bits)-1):5d}): Raw=0x{count:04X} | Meas={meas_v:.4f}V | Temp={reconstructed_temp:6.2f}°C (Error: ±{temp_err:.3f}°C)")
        
        # 3. Payload Comparison for this single sample
        print("  3. Network Payload Overhead Comparison (Single Reading):")
        # HTTP JSON Payload
        http_body = json.dumps({"sensor": "motor_01", "temp": round(temp, 2), "ts": int(time.time())})
        http_headers = (
            "POST /api/v1/telemetry HTTP/1.1\\r\\n"
            "Host: api.enterprise-iot.com\\r\\n"
            "Content-Type: application/json\\r\\n"
            f"Content-Length: {len(http_body)}\\r\\n"
            "Connection: keep-alive\\r\\n\\r\\n"
        )
        http_total = len(http_headers.encode()) + len(http_body.encode())
        
        # Binary Packed (Protobuf / Compact Schema): 2B ID, 4B TS, 2B Temp
        raw_count_10bit, _, _ = simulate_adc(ideal_v, bits=10)
        binary_pack = struct.pack("!H I H", 1, int(time.time()), raw_count_10bit)
        mqtt_header = b"\\x30" + bytes([len(binary_pack) + 2]) + b"\\x00\\x08tele/mot"
        mqtt_total = len(mqtt_header) + len(binary_pack)
        
        print(f"     • Web HTTP JSON:     {http_total:3d} bytes (Headers: {len(http_headers.encode())}B, Body: {len(http_body.encode())}B)")
        print(f"     • IoT Binary MQTT:    {mqtt_total:3d} bytes (Header: {len(mqtt_header)}B, Payload: {len(binary_pack)}B)")
        print(f"     • Bandwidth Savings:  {(1 - mqtt_total/http_total)*100:.1f}% data reduction!\\n")

    print("Takeaway for Trainees: Everything in IoT begins as an imperfect analog voltage.")
    print("Your choice of ADC bit-depth and wire protocol determines precision, battery life, and cellular cost.")

if __name__ == '__main__':
    main()
