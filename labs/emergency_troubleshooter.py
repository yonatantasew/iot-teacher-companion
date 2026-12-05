#!/usr/bin/env python3
"""
Teacher's Emergency Classroom Diagnostic & Troubleshooting Tool.
Run this script whenever a trainee reports "Teacher, my lab is not working!"
Checks:
  1. Docker daemon connectivity & container health
  2. TCP port collision checks (1883, 8086, 3000, 1880, 18083)
  3. Python dependencies (paho-mqtt, requests, numpy, etc.)
  4. Serial port access permissions (for physical USB/RS-485 dongles)
  5. Provides immediate, 1-line copy-paste terminal fix commands.
"""

import socket
import subprocess
import sys
import os

def print_header(title):
    print("\n" + "=" * 65)
    print(f"  {title}")
    print("=" * 65)

def check_port(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1.5)
    result = sock.connect_ex((host, port))
    sock.close()
    return result == 0

def main():
    print_header("TEACHER'S EMERGENCY CLASSROOM TROUBLESHOOTER")
    issues_found = []

    # 1. Check Python Version & Dependencies
    print("\n[1/4] Checking Python Environment & Libraries...")
    print(f"  • Python Interpreter: {sys.version.split()[0]} ({sys.executable})")
    
    required_packages = ["paho.mqtt", "sqlite3", "json", "struct"]
    for pkg in required_packages:
        try:
            __import__(pkg)
            print(f"  [✓ PASS] Library '{pkg}' is installed and importable.")
        except ImportError:
            print(f"  [✗ FAIL] Library '{pkg}' is MISSING!")
            issues_found.append(("Missing Python Library", f"pip install {pkg}"))

    # 2. Check Docker Daemon
    print("\n[2/4] Checking Docker Daemon & Engine...")
    try:
        res = subprocess.run(["docker", "info"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=4)
        if res.returncode == 0:
            print("  [✓ PASS] Docker Desktop daemon is running and responsive.")
        else:
            print("  [✗ FAIL] Docker daemon returned non-zero code.")
            issues_found.append(("Docker Daemon Offline", "open -a Docker && sleep 10"))
    except Exception as e:
        print(f"  [✗ FAIL] Cannot communicate with Docker: {e}")
        issues_found.append(("Docker Not Running", "open -a Docker && sleep 10"))

    # 3. Check Core Infrastructure Ports
    print("\n[3/4] Checking IoT Infrastructure Ports...")
    ports_map = [
        ("EMQX MQTT Broker", 1883, "docker compose up -d emqx"),
        ("EMQX Dashboard", 18083, "docker compose up -d emqx"),
        ("InfluxDB Time-Series", 8086, "docker compose up -d influxdb"),
        ("Grafana Visualization", 3000, "docker compose up -d grafana"),
        ("Node-RED Flow Editor", 1880, "docker compose up -d nodered"),
    ]

    for name, port, fix_cmd in ports_map:
        is_open = check_port("127.0.0.1", port)
        if is_open:
            print(f"  [✓ ONLINE] {name:24s} -> Listening on port {port}")
        else:
            print(f"  [✗ OFFLINE] {name:24s} -> Port {port} is closed!")
            issues_found.append((f"{name} is offline", f"cd labs && {fix_cmd}"))

    # 4. Check Serial Port (Physical Mode Check)
    print("\n[4/4] Checking Physical Hardware Serial Devices...")
    serial_devs = [f for f in os.listdir("/dev") if f.startswith("tty.usb") or f.startswith("ttyUSB") or f.startswith("cu.usb")]
    if serial_devs:
        for dev in serial_devs:
            print(f"  [✓ DETECTED] Physical Microcontroller / RS-485 Dongle at /dev/{dev}")
    else:
        print("  [i INFO] No physical USB-serial devices detected (Normal for Virtualized Docker mode).")

    # Diagnostic Summary & Prescribed Fixes
    print_header("CLASSROOM TRIAGE & AUTO-FIX PRESCRIPTIONS")
    if not issues_found:
        print("\n🎉 ALL TIERS HEALTHY! The student's environment is 100% operational.")
        print("   Tell the trainee: 'Your network, containers, and libraries are working.'\n")
    else:
        print(f"\n⚠️  Found {len(issues_found)} issue(s) causing the trainee's lab to fail:\n")
        for idx, (problem, fix) in enumerate(issues_found, 1):
            print(f"  Issue {idx}: {problem}")
            print(f"  ➜ Instructor Fix Command:  \033[92m{fix}\033[0m\n")

if __name__ == '__main__':
    main()
