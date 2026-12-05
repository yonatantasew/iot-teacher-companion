#!/usr/bin/env python3
"""
IoT Solutions Service Manager & Self-Contained Control Center (iot-ctl)
A unified multi-tier CLI & Self-Contained Web UI to inspect, manage, test, and control
all containerized and host services in the IoT Solutions Teacher Academy.

Services Managed:
  - emqx: Distributed MQTT Broker (Ports 1883, 8883, 18083)
  - influxdb: Time-Series Database (Port 8086)
  - grafana: Visualization Dashboards (Port 3000)
  - nodered: Visual Flow & Protocol Gateway (Port 1880)
  - kafka: Streaming Tier (KRaft Mode, Port 9092)
  - thingsboard: Device Management & Digital Twin (Port 9090)
  - frontend: React + Vite + TypeScript Dev Server (Port 5173)
  - telemetry: Edge Telemetry Deadband Sensor Publisher (Python script)

Usage:
  ./service_manager.py ui [--port PORT]     # Start self-contained UI Dashboard (Default: 5174)
  ./service_manager.py status [--json]      # Show CLI status table or JSON
  ./service_manager.py start [svc|all]      # Start service(s)
  ./service_manager.py stop [svc|all]       # Stop service(s)
  ./service_manager.py restart [svc|all]    # Restart service(s)
  ./service_manager.py logs <svc> [-n 50]   # View service logs
  ./service_manager.py test                 # Run pipeline tests
"""

import sys
import os
import time
import json
import socket
import argparse
import subprocess
import urllib.request
import urllib.error
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

# Base paths
ROOT_DIR = os.path.abspath(os.path.dirname(os.path.realpath(__file__)))
LABS_DIR = os.path.join(ROOT_DIR, "labs")
FRONTEND_DIR = os.path.join(ROOT_DIR, "frontend")
PID_DIR = os.path.join(ROOT_DIR, ".service_pids")
DOCKER_COMPOSE_FILE = os.path.join(LABS_DIR, "docker-compose.yml")

os.makedirs(PID_DIR, exist_ok=True)

SERVICES = {
    "emqx": {
        "name": "EMQX MQTT Broker",
        "type": "docker",
        "container": "iot_emqx",
        "compose_service": "emqx",
        "ports": [1883, 8883, 18083],
        "primary_port": 18083,
        "url": "http://localhost:18083",
        "creds": "admin / public",
        "category": "Ingestion Tier",
        "health_path": "/status",
    },
    "influxdb": {
        "name": "InfluxDB Time-Series DB",
        "type": "docker",
        "container": "iot_influxdb",
        "compose_service": "influxdb",
        "ports": [8086],
        "primary_port": 8086,
        "url": "http://localhost:8086",
        "creds": "iot_admin / iot_password123 (Org: industrial_iot)",
        "category": "Storage Tier",
        "health_path": "/health",
    },
    "grafana": {
        "name": "Grafana Visualizer",
        "type": "docker",
        "container": "iot_grafana",
        "compose_service": "grafana",
        "ports": [3000],
        "primary_port": 3000,
        "url": "http://localhost:3000",
        "creds": "admin / admin",
        "category": "Visualization Tier",
        "health_path": "/api/health",
    },
    "nodered": {
        "name": "Node-RED Integration",
        "type": "docker",
        "container": "iot_nodered",
        "compose_service": "nodered",
        "ports": [1880],
        "primary_port": 1880,
        "url": "http://localhost:1880",
        "creds": "None (Classroom Mode)",
        "category": "Gateway Tier",
        "health_path": "/",
    },
    "kafka": {
        "name": "Apache Kafka (KRaft)",
        "type": "docker",
        "container": "iot_kafka",
        "compose_service": "kafka",
        "ports": [9092],
        "primary_port": 9092,
        "url": None,
        "creds": "PLAINTEXT",
        "category": "Streaming Tier",
        "health_path": None,
    },
    "thingsboard": {
        "name": "ThingsBoard Digital Twin",
        "type": "docker",
        "container": "iot_thingsboard",
        "compose_service": "thingsboard",
        "ports": [9090],
        "primary_port": 9090,
        "url": "http://localhost:9090",
        "creds": "sysadmin@thingsboard.org / sysadmin",
        "category": "Twin Tier",
        "health_path": "/",
    },
    "frontend": {
        "name": "React + Vite Academy",
        "type": "host",
        "ports": [5173],
        "primary_port": 5173,
        "url": "http://localhost:5173",
        "creds": "Public Web App",
        "category": "Presentation Tier",
        "health_path": "/",
        "start_cmd": ["npm", "run", "dev", "--", "--host", "--port", "5173"],
        "cwd": FRONTEND_DIR,
        "pid_file": os.path.join(PID_DIR, "frontend.pid"),
        "log_file": os.path.join(PID_DIR, "frontend.log"),
    },
    "telemetry": {
        "name": "Edge Telemetry Simulator",
        "type": "host",
        "ports": [],
        "primary_port": None,
        "url": None,
        "creds": "Simulates 10 industrial machines",
        "category": "Simulation Tier",
        "health_path": None,
        "start_cmd": [sys.executable, os.path.join(LABS_DIR, "edge_deadband_gateway.py")],
        "cwd": LABS_DIR,
        "pid_file": os.path.join(PID_DIR, "telemetry.pid"),
        "log_file": os.path.join(PID_DIR, "telemetry.log"),
    },
}

# ANSI Colors
CLR_RESET = "\033[0m"
CLR_BOLD = "\033[1m"
CLR_GREEN = "\033[32m"
CLR_RED = "\033[31m"
CLR_YELLOW = "\033[33m"
CLR_CYAN = "\033[36m"
CLR_GRAY = "\033[90m"


def check_tcp_port(port, host="127.0.0.1", timeout=0.8):
    """Check if a TCP port is listening and measure response time in milliseconds."""
    t0 = time.time()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            latency_ms = round((time.time() - t0) * 1000, 1)
            return True, latency_ms
    except (socket.timeout, ConnectionRefusedError, OSError):
        return False, None


def get_docker_container_status(container_name):
    """Inspect docker container state via docker inspect."""
    try:
        res = subprocess.run(
            ["docker", "inspect", "--format", "{{json .State}}", container_name],
            capture_output=True,
            text=True,
            timeout=2.0
        )
        if res.returncode == 0 and res.stdout.strip():
            state = json.loads(res.stdout.strip())
            return {
                "exists": True,
                "running": state.get("Running", False),
                "status": state.get("Status", "unknown"),
                "health": state.get("Health", {}).get("Status", "none"),
            }
    except Exception:
        pass
    return {"exists": False, "running": False, "status": "not_created", "health": "none"}


def get_pid_process_status(pid_file):
    """Check if a process with PID in pid_file is running."""
    if not os.path.exists(pid_file):
        return False, None
    try:
        with open(pid_file, "r") as f:
            pid = int(f.read().strip())
        os.kill(pid, 0)
        return True, pid
    except (OSError, ValueError):
        return False, None


def get_service_status(svc_key):
    """Compute consolidated status for a service."""
    cfg = SERVICES.get(svc_key)
    if not cfg:
        return {"error": f"Unknown service: {svc_key}"}

    res = {
        "id": svc_key,
        "name": cfg["name"],
        "category": cfg["category"],
        "type": cfg["type"],
        "primary_port": cfg["primary_port"],
        "ports": cfg["ports"],
        "url": cfg["url"],
        "creds": cfg["creds"],
        "is_online": False,
        "latency_ms": None,
        "details": "",
    }

    if cfg["type"] == "docker":
        d_stat = get_docker_container_status(cfg["container"])
        res["docker"] = d_stat
        if cfg["primary_port"]:
            tcp_ok, latency = check_tcp_port(cfg["primary_port"])
            res["is_online"] = tcp_ok
            res["latency_ms"] = latency
            if tcp_ok:
                res["details"] = f"Port {cfg['primary_port']} listening ({latency} ms)"
            else:
                res["details"] = f"Container {d_stat['status']}, port {cfg['primary_port']} offline"
        else:
            res["is_online"] = d_stat["running"]
            res["details"] = f"Container {d_stat['status']}"

    elif cfg["type"] == "host":
        if cfg["primary_port"]:
            tcp_ok, latency = check_tcp_port(cfg["primary_port"])
            res["is_online"] = tcp_ok
            res["latency_ms"] = latency
            if tcp_ok:
                res["details"] = f"Port {cfg['primary_port']} active ({latency} ms)"
            else:
                res["details"] = f"Port {cfg['primary_port']} offline"
        else:
            is_proc, pid = get_pid_process_status(cfg.get("pid_file", ""))
            res["is_online"] = is_proc
            res["details"] = f"Process running (PID {pid})" if is_proc else "Process stopped"

    return res


def cmd_status(json_mode=False):
    """Print status of all services."""
    results = [get_service_status(k) for k in SERVICES]
    online_count = sum(1 for r in results if r["is_online"])

    if json_mode:
        print(json.dumps({"online": online_count, "total": len(results), "services": results}, indent=2))
        return

    print(f"\n{CLR_BOLD}{CLR_CYAN}IoT Solutions Services & Multi-Tier Environment Status{CLR_RESET}")
    print(f"{CLR_GRAY}Overall Health: {CLR_BOLD}{online_count}/{len(results)} Services Online{CLR_RESET}\n")

    header = f"{'SERVICE':<25} {'CATEGORY':<20} {'PORTS':<16} {'STATUS':<12} {'LATENCY':<10} {'DETAILS':<35}"
    print(CLR_BOLD + header + CLR_RESET)
    print("-" * len(header))

    for r in results:
        status_str = f"{CLR_GREEN}ONLINE{CLR_RESET}" if r["is_online"] else f"{CLR_RED}STOPPED{CLR_RESET}"
        latency_str = f"{r['latency_ms']} ms" if r["latency_ms"] is not None else "--"
        ports_str = ",".join(str(p) for p in r["ports"]) if r["ports"] else "None"
        print(f"{r['name']:<25} {r['category']:<20} {ports_str:<16} {status_str:<21} {latency_str:<10} {r['details']:<35}")

    print("\n" + CLR_BOLD + "Dashboards & Endpoints:" + CLR_RESET)
    for r in results:
        if r["url"]:
            print(f"  • {r['name']:<25} {CLR_CYAN}{r['url']:<26}{CLR_RESET} [Creds: {r['creds']}]")
    print()


def get_pids_listening_on_port(port):
    """Find all PIDs listening on a specific TCP port."""
    try:
        res = subprocess.run(
            ["lsof", "-ti", f"tcp:{port}", "-sTCP:LISTEN"],
            capture_output=True,
            text=True,
            timeout=2.0
        )
        if res.returncode == 0 and res.stdout.strip():
            return [int(p) for p in res.stdout.strip().split() if p.isdigit()]
    except Exception:
        pass
    return []


def stop_host_service(cfg):
    """Robustly terminate a host service by port, pid_file, and process pattern."""
    pids_to_kill = set()

    # 1. Check listening port
    if cfg.get("primary_port"):
        for p in get_pids_listening_on_port(cfg["primary_port"]):
            pids_to_kill.add(p)

    # 2. Check pid_file
    pid_file = cfg.get("pid_file")
    if pid_file and os.path.exists(pid_file):
        try:
            with open(pid_file, "r") as f:
                pids_to_kill.add(int(f.read().strip()))
        except Exception:
            pass

    # 3. Check for specific script patterns
    if cfg.get("id") == "telemetry" or "edge_deadband_gateway" in str(cfg.get("start_cmd", "")):
        try:
            res = subprocess.run(["pgrep", "-f", "edge_deadband_gateway.py"], capture_output=True, text=True)
            for p in res.stdout.strip().split():
                if p.isdigit():
                    pids_to_kill.add(int(p))
        except Exception:
            pass

    # Send SIGTERM first
    for pid in pids_to_kill:
        try:
            os.kill(pid, 15)
        except OSError:
            pass

    # If still alive after 0.5s, force kill with SIGKILL
    if pids_to_kill:
        time.sleep(0.5)
        for pid in pids_to_kill:
            try:
                os.kill(pid, 0)
                os.kill(pid, 9)
            except OSError:
                pass

    if pid_file and os.path.exists(pid_file):
        try:
            os.remove(pid_file)
        except Exception:
            pass


def cmd_start(service_name):
    """Start service or all services."""
    targets = list(SERVICES.keys()) if service_name == "all" else [service_name]

    for t in targets:
        if t not in SERVICES:
            continue
        cfg = SERVICES[t]
        if cfg["type"] == "docker":
            cmd = ["docker", "compose", "-f", DOCKER_COMPOSE_FILE, "up", "-d", cfg["compose_service"]]
            subprocess.run(cmd, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        elif cfg["type"] == "host":
            # If port is already listening, service is already up
            if cfg.get("primary_port"):
                pids = get_pids_listening_on_port(cfg["primary_port"])
                if pids:
                    continue

            with open(cfg["log_file"], "a") as log_f:
                env = dict(os.environ, CI="true")
                proc = subprocess.Popen(
                    cfg["start_cmd"],
                    cwd=cfg["cwd"],
                    stdout=log_f,
                    stderr=subprocess.STDOUT,
                    stdin=subprocess.DEVNULL,
                    env=env,
                    start_new_session=True
                )
            with open(cfg["pid_file"], "w") as f:
                f.write(str(proc.pid))


def cmd_stop(service_name):
    """Stop service or all services."""
    targets = list(SERVICES.keys()) if service_name == "all" else [service_name]

    for t in targets:
        if t not in SERVICES:
            continue
        cfg = SERVICES[t]
        if cfg["type"] == "docker":
            cmd = ["docker", "compose", "-f", DOCKER_COMPOSE_FILE, "stop", cfg["compose_service"]]
            subprocess.run(cmd, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        elif cfg["type"] == "host":
            stop_host_service(cfg)


def cmd_restart(service_name):
    cmd_stop(service_name)
    time.sleep(0.8)
    cmd_start(service_name)


def get_service_logs(service_name, lines=50):
    """Fetch recent log lines as string."""
    if service_name not in SERVICES:
        return f"Unknown service: {service_name}"

    cfg = SERVICES[service_name]
    if cfg["type"] == "docker":
        try:
            res = subprocess.run(
                ["docker", "compose", "-f", DOCKER_COMPOSE_FILE, "logs", f"--tail={lines}", cfg["compose_service"]],
                capture_output=True,
                text=True,
                timeout=4.0
            )
            return res.stdout or res.stderr or f"No logs recorded for {service_name}."
        except Exception as e:
            return f"Error reading docker logs: {e}"
    elif cfg["type"] == "host":
        log_file = cfg.get("log_file")
        if not log_file or not os.path.exists(log_file):
            return f"No log file found at {log_file}."
        try:
            res = subprocess.run(["tail", f"-n{lines}", log_file], capture_output=True, text=True)
            return res.stdout or f"Log file empty."
        except Exception as e:
            return f"Error reading log file: {e}"
    return "Unavailable"


def run_pipeline_test():
    """Run structured test of all endpoints."""
    tests = [
        {"id": "frontend", "name": "React + Vite Academy UI", "port": 5173, "url": "http://localhost:5173"},
        {"id": "emqx_mqtt", "name": "EMQX MQTT TCP Ingestion", "port": 1883, "url": "tcp://localhost:1883"},
        {"id": "emqx_dash", "name": "EMQX Management API", "port": 18083, "url": "http://localhost:18083"},
        {"id": "influxdb", "name": "InfluxDB v2 Storage", "port": 8086, "url": "http://localhost:8086/health"},
        {"id": "grafana", "name": "Grafana Dashboards", "port": 3000, "url": "http://localhost:3000/api/health"},
        {"id": "nodered", "name": "Node-RED Flow Runtime", "port": 1880, "url": "http://localhost:1880"},
    ]

    results = []
    for t in tests:
        tcp_ok, latency = check_tcp_port(t["port"])
        results.append({
            "id": t["id"],
            "name": t["name"],
            "port": t["port"],
            "url": t["url"],
            "passed": tcp_ok,
            "latency_ms": latency if tcp_ok else None,
            "status": "PASS" if tcp_ok else "FAIL",
            "message": f"Responding in {latency} ms" if tcp_ok else "Port connection refused / offline"
        })

    all_passed = all(r["passed"] for r in results)
    return {
        "timestamp": time.time(),
        "passed": all_passed,
        "score": f"{sum(1 for r in results if r['passed'])}/{len(results)} Passed",
        "tests": results
    }


# ============================================================================
# SELF-CONTAINED EMBEDDED WEB DASHBOARD HTML / CSS / JS
# ============================================================================
HTML_DASHBOARD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>IoT Multi-Tier Service Fleet Control Center</title>
  <style>
    :root {
      --bg: #09090b;
      --card-bg: #121215;
      --card-border: #27272a;
      --text: #f4f4f5;
      --text-muted: #a1a1aa;
      --cyan: #06b6d4;
      --cyan-glow: rgba(6, 182, 212, 0.15);
      --emerald: #10b981;
      --emerald-glow: rgba(16, 185, 129, 0.15);
      --rose: #f43f5e;
      --amber: #f59e0b;
      --zinc-800: #27272a;
      --zinc-900: #18181b;
      --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background-color: var(--bg);
      color: var(--text);
      font-family: var(--font-sans);
      line-height: 1.5;
      -webkit-font-smoothing: antialiased;
      padding-bottom: 60px;
    }
    /* Top Bar */
    header {
      background-color: rgba(18, 18, 21, 0.85);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--zinc-800);
      position: sticky;
      top: 0;
      z-index: 50;
      padding: 14px 24px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
    }
    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
    }
    .brand-icon {
      width: 32px;
      height: 32px;
      border-radius: 8px;
      background: linear-gradient(135deg, rgba(6,182,212,0.2), rgba(16,185,129,0.2));
      border: 1px solid rgba(6,182,212,0.3);
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--cyan);
      font-weight: bold;
      font-size: 16px;
    }
    .brand-title {
      font-size: 15px;
      font-weight: 700;
      color: #fff;
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .brand-sub {
      font-size: 12px;
      color: var(--text-muted);
    }
    .badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 3px 10px;
      border-radius: 9999px;
      font-size: 11px;
      font-weight: 600;
      font-family: var(--font-mono);
      border: 1px solid transparent;
    }
    .badge-green {
      background-color: rgba(16, 185, 129, 0.15);
      color: #6ee7b7;
      border-color: rgba(16, 185, 129, 0.3);
    }
    .badge-red {
      background-color: rgba(244, 63, 94, 0.15);
      color: #fda4af;
      border-color: rgba(244, 63, 94, 0.3);
    }
    .badge-cyan {
      background-color: var(--cyan-glow);
      color: #67e8f9;
      border-color: rgba(6, 182, 212, 0.3);
    }
    .pulse-dot {
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background-color: var(--emerald);
      animation: pulse 1.8s infinite;
    }
    @keyframes pulse {
      0% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.6); }
      70% { box-shadow: 0 0 0 7px rgba(16, 185, 129, 0); }
      100% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }
    }
    .header-actions {
      display: flex;
      align-items: center;
      gap: 10px;
    }
    /* Buttons */
    .btn {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 7px 14px;
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s ease;
      border: 1px solid var(--zinc-800);
      background: var(--zinc-900);
      color: var(--text);
      text-decoration: none;
    }
    .btn:hover {
      background: #27272a;
      border-color: #3f3f46;
      color: #fff;
    }
    .btn-primary {
      background: linear-gradient(135deg, #0891b2, #0284c7);
      border-color: rgba(6,182,212,0.4);
      color: #fff;
      box-shadow: 0 2px 10px rgba(6,182,212,0.2);
    }
    .btn-primary:hover {
      background: linear-gradient(135deg, #06b6d4, #0369a1);
    }
    .btn-danger {
      background: rgba(244, 63, 94, 0.1);
      border-color: rgba(244, 63, 94, 0.3);
      color: #fda4af;
    }
    .btn-danger:hover {
      background: rgba(244, 63, 94, 0.25);
    }
    .btn-success {
      background: rgba(16, 185, 129, 0.15);
      border-color: rgba(16, 185, 129, 0.3);
      color: #6ee7b7;
    }
    .btn-success:hover {
      background: rgba(16, 185, 129, 0.25);
    }
    .btn-sm {
      padding: 4px 8px;
      font-size: 11px;
    }

    /* Container */
    .container {
      max-width: 1380px;
      margin: 24px auto;
      padding: 0 20px;
    }

    /* Quick Stats Bar */
    .hero-banner {
      background: linear-gradient(to right, #121215, #18181b, #121215);
      border: 1px solid var(--zinc-800);
      border-radius: 14px;
      padding: 18px 22px;
      margin-bottom: 24px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
    }
    .hero-info h1 {
      font-size: 18px;
      font-weight: 700;
      color: #fff;
      margin-bottom: 4px;
    }
    .hero-info p {
      font-size: 13px;
      color: var(--text-muted);
    }
    .hero-ctas {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    /* Section Headings */
    .section-title {
      font-size: 14px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--text-muted);
      margin-bottom: 14px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    /* Services Grid */
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
      gap: 18px;
      margin-bottom: 30px;
    }
    .card {
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: 14px;
      padding: 18px;
      display: flex;
      flex-col: column;
      flex-direction: column;
      justify-content: space-between;
      transition: all 0.2s ease;
      position: relative;
      overflow: hidden;
    }
    .card:hover {
      border-color: #3f3f46;
      box-shadow: 0 4px 20px rgba(0,0,0,0.4);
    }
    .card-top {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 12px;
    }
    .card-title {
      font-size: 15px;
      font-weight: 700;
      color: #fff;
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .card-category {
      font-size: 10px;
      font-family: var(--font-mono);
      color: var(--cyan);
      text-transform: uppercase;
      margin-top: 2px;
    }
    .card-meta {
      font-size: 12px;
      font-family: var(--font-mono);
      color: var(--text-muted);
      margin-bottom: 14px;
      display: flex;
      flex-direction: column;
      gap: 6px;
      background: rgba(0,0,0,0.3);
      padding: 10px;
      border-radius: 8px;
      border: 1px solid #1f1f23;
    }
    .meta-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .meta-val {
      color: var(--text);
      font-weight: 600;
    }
    .creds-box {
      display: flex;
      align-items: center;
      gap: 6px;
      background: rgba(255,255,255,0.04);
      padding: 4px 8px;
      border-radius: 6px;
      font-size: 11px;
      cursor: pointer;
    }
    .creds-box:hover {
      background: rgba(255,255,255,0.08);
      color: var(--cyan);
    }
    .card-actions {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      padding-top: 12px;
      border-top: 1px solid var(--zinc-800);
    }
    .btn-group {
      display: flex;
      gap: 6px;
    }

    /* Live Terminal Console */
    .terminal-section {
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: 14px;
      overflow: hidden;
      margin-bottom: 30px;
    }
    .terminal-header {
      background: #18181b;
      padding: 12px 18px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      border-bottom: 1px solid var(--zinc-800);
    }
    .terminal-title {
      font-size: 13px;
      font-weight: 700;
      color: #fff;
      display: flex;
      align-items: center;
      gap: 8px;
      font-family: var(--font-mono);
    }
    .terminal-controls {
      display: flex;
      align-items: center;
      gap: 10px;
    }
    select, input {
      background: #09090b;
      border: 1px solid var(--zinc-800);
      color: #fff;
      padding: 5px 10px;
      border-radius: 6px;
      font-size: 12px;
      font-family: var(--font-mono);
      outline: none;
    }
    select:focus, input:focus {
      border-color: var(--cyan);
    }
    .terminal-body {
      background: #09090b;
      padding: 16px;
      font-family: var(--font-mono);
      font-size: 12px;
      color: #d4d4d8;
      max-height: 420px;
      min-height: 250px;
      overflow-y: auto;
      white-space: pre-wrap;
      word-break: break-all;
    }

    /* Diagnostic Modal / Panel */
    .diag-box {
      background: rgba(6, 182, 212, 0.05);
      border: 1px solid rgba(6, 182, 212, 0.2);
      border-radius: 12px;
      padding: 16px;
      margin-bottom: 24px;
      display: none;
    }
    .diag-title {
      font-size: 14px;
      font-weight: 700;
      color: var(--cyan);
      margin-bottom: 10px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }
    .diag-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 8px 12px;
      background: rgba(0,0,0,0.4);
      border: 1px solid var(--zinc-800);
      border-radius: 6px;
      margin-bottom: 6px;
      font-family: var(--font-mono);
      font-size: 12px;
    }

    /* Toast Notification */
    #toast {
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: #18181b;
      border: 1px solid var(--cyan);
      color: #fff;
      padding: 10px 16px;
      border-radius: 8px;
      font-size: 12px;
      font-weight: 600;
      box-shadow: 0 4px 20px rgba(0,0,0,0.6);
      transform: translateY(100px);
      opacity: 0;
      transition: all 0.3s ease;
      z-index: 100;
    }
    #toast.show {
      transform: translateY(0);
      opacity: 1;
    }
  </style>
</head>
<body>

  <!-- Top Header Navigation -->
  <header>
    <div class="brand">
      <div class="brand-icon">⚡</div>
      <div>
        <div class="brand-title">
          <span>IoT Multi-Tier Fleet &amp; Service Control Center</span>
          <span class="badge badge-green" id="header-status-badge">
            <span class="pulse-dot"></span>
            <span id="header-online-text">5/8 Online</span>
          </span>
        </div>
        <div class="brand-sub">Self-Contained Autonomous Control Engine • Capstone Industrial Stack</div>
      </div>
    </div>

    <div class="header-actions">
      <button class="btn btn-primary" onclick="runDiagnosticTest()">
        <span>⚡ Run Pipeline Test</span>
      </button>
      <button class="btn" onclick="triggerBatchAction('start')">
        <span>▶ Start All</span>
      </button>
      <button class="btn" onclick="triggerBatchAction('restart')">
        <span>↺ Restart All</span>
      </button>
      <button class="btn btn-danger" onclick="triggerBatchAction('stop')">
        <span>■ Stop All</span>
      </button>
      <button class="btn" style="border-color: rgba(244,63,94,0.4); color: #fda4af;" onclick="shutdownTool()" title="Stop and shutdown this Service Control Center tool">
        <span>🛑 Power Off Tool</span>
      </button>
      <button class="btn" onclick="fetchServices(true)" title="Manual Refresh">
        <span>🔄</span>
      </button>
    </div>
  </header>

  <div class="container">
    <!-- Hero / CLI Helper Banner -->
    <div class="hero-banner">
      <div class="hero-info">
        <h1>Autonomous Operations &amp; Microservices Fleet</h1>
        <p>Inspect container health, stream real-time logs, verify socket endpoints, and trigger live telemetry generators.</p>
      </div>
      <div class="hero-ctas">
        <a href="http://localhost:5173" target="_blank" class="btn btn-primary">
          <span>🎓 Open Learning Academy Portal (5173) ↗</span>
        </a>
        <a href="http://localhost:18083" target="_blank" class="btn">
          <span>Broker Console (18083) ↗</span>
        </a>
        <a href="http://localhost:3000" target="_blank" class="btn">
          <span>Grafana (3000) ↗</span>
        </a>
      </div>
    </div>

    <!-- Diagnostic Panel (Populated on Run Pipeline Test) -->
    <div class="diag-box" id="diag-panel">
      <div class="diag-title">
        <span id="diag-summary">End-to-End Pipeline Health Probes</span>
        <button class="btn btn-sm" onclick="document.getElementById('diag-panel').style.display='none'">Close</button>
      </div>
      <div id="diag-items"></div>
    </div>

    <!-- Services Grid -->
    <div class="section-title">
      <span>Multi-Tier Infrastructure Services</span>
      <span class="brand-sub" id="refresh-indicator">Auto-refreshing every 3s</span>
    </div>

    <div class="grid" id="services-grid">
      <!-- Dynamic Service Cards -->
    </div>

    <!-- Live Terminal & Logs Section -->
    <div class="terminal-section">
      <div class="terminal-header">
        <div class="terminal-title">
          <span>📺 Live Service Terminal &amp; Streaming Logs:</span>
          <select id="log-service-select" onchange="fetchLogs()">
            <option value="emqx">EMQX MQTT Broker (iot_emqx)</option>
            <option value="influxdb">InfluxDB Time-Series DB (iot_influxdb)</option>
            <option value="grafana">Grafana Visualizer (iot_grafana)</option>
            <option value="nodered">Node-RED Flow Gateway (iot_nodered)</option>
            <option value="kafka">Apache Kafka Streaming (iot_kafka)</option>
            <option value="thingsboard">ThingsBoard Digital Twin (iot_thingsboard)</option>
            <option value="frontend">React + Vite Dev Server</option>
            <option value="telemetry">Edge Telemetry Simulator</option>
          </select>
        </div>

        <div class="terminal-controls">
          <label style="font-size: 11px; color: var(--text-muted); display: flex; align-items: center; gap: 4px;">
            <input type="checkbox" id="log-autofollow" checked> Auto-Scroll
          </label>
          <select id="log-lines-select" onchange="fetchLogs()">
            <option value="30">30 Lines</option>
            <option value="50" selected>50 Lines</option>
            <option value="100">100 Lines</option>
            <option value="250">250 Lines</option>
          </select>
          <button class="btn btn-sm" onclick="copyLogs()">📋 Copy Logs</button>
          <button class="btn btn-sm" onclick="fetchLogs()">🔄 Refresh</button>
        </div>
      </div>

      <div class="terminal-body" id="terminal-output">Loading live service stream logs...</div>
    </div>
  </div>

  <div id="toast">Credentials copied to clipboard!</div>

  <script>
    let currentServices = [];
    let logInterval = null;

    function showToast(msg) {
      const t = document.getElementById('toast');
      t.innerText = msg;
      t.classList.add('show');
      setTimeout(() => t.classList.remove('show'), 2200);
    }

    function copyToClipboard(text, label) {
      navigator.clipboard.writeText(text);
      showToast(label ? `Copied: ${text}` : 'Copied to clipboard!');
    }

    async function fetchServices(manual = false) {
      try {
        const res = await fetch('/api/services');
        if (!res.ok) throw new Error('API offline');
        const data = await res.json();
        currentServices = data.services;
        renderServices(data);
      } catch (err) {
        console.error('Fetch error:', err);
      }
    }

    function renderServices(data) {
      const grid = document.getElementById('services-grid');
      const badge = document.getElementById('header-status-badge');
      const text = document.getElementById('header-online-text');

      text.innerText = `${data.online}/${data.total} Online`;
      badge.className = data.online >= 5 ? 'badge badge-green' : 'badge badge-red';

      grid.innerHTML = data.services.map(s => {
        const isOnline = s.is_online;
        const statusBadge = isOnline 
          ? `<span class="badge badge-green">ONLINE ${s.latency_ms ? '(' + s.latency_ms + ' ms)' : ''}</span>`
          : `<span class="badge badge-red">STOPPED</span>`;

        const portsStr = s.ports && s.ports.length ? s.ports.join(', ') : 'Internal / Process';

        return `
          <div class="card" id="card-${s.id}">
            <div>
              <div class="card-top">
                <div>
                  <div class="card-title">
                    <span class="pulse-dot" style="background-color: ${isOnline ? 'var(--emerald)' : 'var(--zinc-800)'}"></span>
                    <span>${s.name}</span>
                  </div>
                  <div class="card-category">${s.category} • ${s.type.toUpperCase()}</div>
                </div>
                ${statusBadge}
              </div>

              <div class="card-meta">
                <div class="meta-row">
                  <span>Ports:</span>
                  <span class="meta-val">${portsStr}</span>
                </div>
                <div class="meta-row">
                  <span>Health:</span>
                  <span class="meta-val" style="color: ${isOnline ? '#6ee7b7' : '#fda4af'}">${s.details}</span>
                </div>
                ${s.creds ? `
                  <div class="meta-row">
                    <span>Credentials:</span>
                    <div class="creds-box" onclick="copyToClipboard('${s.creds}', '${s.name} Creds')" title="Click to copy">
                      <span style="max-width: 160px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">${s.creds}</span>
                      <span>📋</span>
                    </div>
                  </div>
                ` : ''}
              </div>
            </div>

            <div class="card-actions">
              <div class="btn-group">
                ${isOnline ? `
                  <button class="btn btn-sm btn-danger" onclick="controlService('${s.id}', 'stop')">Stop</button>
                  <button class="btn btn-sm" onclick="controlService('${s.id}', 'restart')">Restart</button>
                ` : `
                  <button class="btn btn-sm btn-success" onclick="controlService('${s.id}', 'start')">Start</button>
                `}
                <button class="btn btn-sm" onclick="selectAndShowLog('${s.id}')">Logs</button>
              </div>

              ${s.url ? `
                <a href="${s.url}" target="_blank" class="btn btn-sm btn-primary">Open UI ↗</a>
              ` : ''}
            </div>
          </div>
        `;
      }).join('');
    }

    async function controlService(serviceId, action) {
      showToast(`${action.toUpperCase()} command dispatched for ${serviceId}...`);
      try {
        await fetch(`/api/services/${serviceId}/${action}`, { method: 'POST' });
        setTimeout(() => {
          fetchServices();
          fetchLogs();
        }, 1200);
      } catch (e) {
        showToast(`Failed: ${e.message}`);
      }
    }

    async function triggerBatchAction(action) {
      showToast(`Executing ${action.toUpperCase()} on all services...`);
      for (const s of currentServices) {
        fetch(`/api/services/${s.id}/${action}`, { method: 'POST' });
      }
      setTimeout(() => {
        fetchServices();
        fetchLogs();
      }, 2000);
    }

    async function fetchLogs() {
      const svc = document.getElementById('log-service-select').value;
      const lines = document.getElementById('log-lines-select').value;
      const out = document.getElementById('terminal-output');
      const autoScroll = document.getElementById('log-autofollow').checked;

      try {
        const res = await fetch(`/api/logs/${svc}?lines=${lines}`);
        const text = await res.text();
        out.innerText = text || 'No logs found.';
        if (autoScroll) {
          out.scrollTop = out.scrollHeight;
        }
      } catch (err) {
        out.innerText = `Error loading logs: ${err.message}`;
      }
    }

    function selectAndShowLog(svcId) {
      const sel = document.getElementById('log-service-select');
      sel.value = svcId;
      fetchLogs();
      document.querySelector('.terminal-section').scrollIntoView({ behavior: 'smooth' });
    }

    function copyLogs() {
      const text = document.getElementById('terminal-output').innerText;
      copyToClipboard(text, 'Terminal Logs');
    }

    async function runDiagnosticTest() {
      const panel = document.getElementById('diag-panel');
      const summary = document.getElementById('diag-summary');
      const list = document.getElementById('diag-items');
      
      panel.style.display = 'block';
      summary.innerText = "Executing synthetic latency and port verification probes...";
      list.innerHTML = "<div style='color: var(--cyan); padding: 8px;'>Running probes against Ports 1883, 18083, 8086, 3000, 1880, 5173...</div>";
      panel.scrollIntoView({ behavior: 'smooth' });

      try {
        const res = await fetch('/api/test');
        const data = await res.json();
        summary.innerText = `Diagnostic Probes Completed: ${data.score} (${data.passed ? 'ALL CHECKS PASSED' : 'ATTENTION REQUIRED'})`;

        list.innerHTML = data.tests.map(t => `
          <div class="diag-item">
            <div>
              <strong style="color: ${t.passed ? '#6ee7b7' : '#fda4af'}">[${t.status}]</strong>
              <span style="color: #fff; margin-left: 6px;">${t.name}</span>
              <span style="color: var(--text-muted); font-size: 11px; margin-left: 6px;">(Port ${t.port})</span>
            </div>
            <div style="color: ${t.passed ? 'var(--cyan)' : '#fda4af'}">
              ${t.latency_ms ? t.latency_ms + ' ms' : t.message}
            </div>
          </div>
        `).join('');
      } catch (err) {
        const errDiv = document.createElement('div');
        errDiv.style.color = 'var(--rose)';
        errDiv.textContent = `Diagnostic Error: ${err.message}`;
        list.replaceChildren(errDiv);
      }
    }

    async function shutdownTool() {
      if (!confirm("Are you sure you want to stop and power off the Service Control Center on port 5174?")) {
        return;
      }
      showToast("Shutting down Service Control Center...");
      try {
        await fetch('/api/shutdown', { method: 'POST' });
      } catch (e) {}

      document.body.innerHTML = `
        <div style="min-height: 100vh; display: flex; align-items: center; justify-content: center; background: #09090b; color: #fff; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; text-align: center; padding: 20px;">
          <div style="max-width: 520px; background: #121215; border: 1px solid #27272a; border-radius: 16px; padding: 36px; box-shadow: 0 10px 40px rgba(0,0,0,0.6);">
            <div style="font-size: 42px; margin-bottom: 16px;">🛑</div>
            <h2 style="font-size: 20px; font-weight: bold; margin-bottom: 10px;">Service Control Center Stopped</h2>
            <p style="color: #a1a1aa; font-size: 14px; margin-bottom: 24px; line-height: 1.6;">
              The management server on port 5174 has been shut down cleanly and port 5174 is now free.
            </p>
            <div style="background: #000; border: 1px solid #27272a; padding: 12px; border-radius: 8px; font-family: monospace; font-size: 13px; color: #06b6d4;">
              iot-ctl ui start
            </div>
            <p style="color: #71717a; font-size: 12px; margin-top: 16px;">
              Run the command above in your terminal whenever you wish to restart the tool.
            </p>
          </div>
        </div>
      `;
    }

    // Initialize & Auto Poll
    fetchServices();
    fetchLogs();
    setInterval(fetchServices, 3000);
    setInterval(fetchLogs, 5000);
  </script>
</body>
</html>
"""


class UnifiedServiceServer(BaseHTTPRequestHandler):
    """Zero-dependency HTTP Handler serving the self-contained UI and REST API."""

    @staticmethod
    def _is_allowed_origin(origin):
        if not origin:
            return False
        parsed = urlparse(origin)
        return parsed.scheme in ("http", "https") and parsed.hostname in ("localhost", "127.0.0.1")

    def send_cors_headers(self):
        origin = self.headers.get("Origin", "")
        if self._is_allowed_origin(origin):
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Vary", "Origin")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def do_OPTIONS(self):
        origin = self.headers.get("Origin", "")
        if origin and not self._is_allowed_origin(origin):
            self.send_response(403)
            self.end_headers()
            return
        self.send_response(200)
        self.send_cors_headers()
        self.end_headers()

    def do_GET(self):
        url = urlparse(self.path)
        path = url.path.rstrip("/")
        query = parse_qs(url.query)

        # 1. Root: Serve Self-Contained Web UI Dashboard
        if path == "" or path == "/index.html" or path == "/ui":
            body = HTML_DASHBOARD.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        # 2. REST API: Get Services Status
        if path == "/api/services":
            statuses = [get_service_status(k) for k in SERVICES]
            payload = {
                "timestamp": time.time(),
                "online": sum(1 for s in statuses if s["is_online"]),
                "total": len(statuses),
                "services": statuses
            }
            body = json.dumps(payload).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_cors_headers()
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        # 3. REST API: Get Logs
        if path.startswith("/api/logs/"):
            svc_id = path.replace("/api/logs/", "")
            lines = 50
            if "lines" in query:
                try:
                    lines = int(query["lines"][0])
                except Exception:
                    pass
            logs = get_service_logs(svc_id, lines=lines)
            body = logs.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_cors_headers()
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        # 4. REST API: Run Pipeline Diagnostic
        if path == "/api/test":
            res = run_pipeline_test()
            body = json.dumps(res).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_cors_headers()
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        self.send_response(404)
        self.end_headers()

    def do_POST(self):
        origin = self.headers.get("Origin", "")
        if origin and not self._is_allowed_origin(origin):
            self.send_response(403)
            self.end_headers()
            return

        path = urlparse(self.path).path.rstrip("/")

        # Shutdown endpoint
        if path in ["/api/shutdown", "/api/hub/stop"]:
            self.send_response(200)
            self.send_cors_headers()
            body = json.dumps({"status": "shutting_down"}).encode("utf-8")
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            import threading
            threading.Thread(target=lambda: (time.sleep(0.4), os._exit(0))).start()
            return

        parts = path.strip("/").split("/")

        # Format: /api/services/<svc_id>/<action>
        if len(parts) >= 4 and parts[0] == "api" and parts[1] == "services":
            svc_id = parts[2]
            action = parts[3]

            if action == "start":
                cmd_start(svc_id)
            elif action == "stop":
                cmd_stop(svc_id)
            elif action == "restart":
                cmd_restart(svc_id)

            status = get_service_status(svc_id) if svc_id in SERVICES else {"error": "unknown service"}
            body = json.dumps({"status": "ok", "service": status}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_cors_headers()
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(400)
            self.end_headers()


UI_PID_FILE = os.path.join(PID_DIR, "service_hub.pid")
UI_LOG_FILE = os.path.join(PID_DIR, "service_hub.log")


def get_ui_pids(port=5174):
    """Find all PIDs for the UI service."""
    pids = set(get_pids_listening_on_port(port))
    if os.path.exists(UI_PID_FILE):
        try:
            with open(UI_PID_FILE, "r") as f:
                p = int(f.read().strip())
                os.kill(p, 0)
                pids.add(p)
        except Exception:
            pass
    return list(pids)


def cmd_ui_status(port=5174):
    """Check if the UI Control Center is running."""
    pids = get_ui_pids(port=port)
    if pids:
        print(f"\n{CLR_BOLD}{CLR_GREEN}⚡ Service Control Center UI is RUNNING{CLR_RESET}")
        print(f"  • Status:  {CLR_GREEN}ACTIVE{CLR_RESET}")
        print(f"  • PID:     {pids}")
        print(f"  • URL:     {CLR_BOLD}{CLR_CYAN}http://localhost:{port}/{CLR_RESET}")
        print(f"  • Stop:    {CLR_GRAY}iot-ctl ui stop{CLR_RESET}\n")
        return True
    else:
        print(f"\n{CLR_BOLD}{CLR_RED}■ Service Control Center UI is STOPPED{CLR_RESET}")
        print(f"  • Port {port} is free.")
        print(f"  • Start:   {CLR_BOLD}{CLR_CYAN}iot-ctl ui start{CLR_RESET}\n")
        return False


def cmd_ui_stop(port=5174):
    """Stop the UI Control Center cleanly."""
    pids = get_ui_pids(port=port)
    if not pids:
        print(f"\n{CLR_YELLOW}Service Control Center is not running on port {port}.{CLR_RESET}\n")
        return

    print(f"\n{CLR_YELLOW}Stopping Service Control Center (PID {pids})...{CLR_RESET}")
    for p in pids:
        try:
            os.kill(p, 15)
        except OSError:
            pass

    time.sleep(0.5)
    for p in pids:
        try:
            os.kill(p, 0)
            os.kill(p, 9)
        except OSError:
            pass

    if os.path.exists(UI_PID_FILE):
        try:
            os.remove(UI_PID_FILE)
        except Exception:
            pass

    print(f"{CLR_BOLD}{CLR_GREEN}✔ Service Control Center stopped cleanly. Port {port} is now free.{CLR_RESET}\n")


def cmd_ui_start(port=5174, foreground=False):
    """Start the UI Control Center (daemon by default)."""
    pids = get_ui_pids(port=port)
    if pids:
        print(f"\n{CLR_BOLD}{CLR_GREEN}⚡ Service Control Center is already running (PID {pids})!{CLR_RESET}")
        print(f"👉 UI Dashboard: {CLR_BOLD}{CLR_CYAN}http://localhost:{port}/{CLR_RESET}\n")
        return

    if foreground:
        cmd_serve_ui(port=port)
        return

    # Start in background daemon mode
    with open(UI_LOG_FILE, "a") as log_f:
        proc = subprocess.Popen(
            [sys.executable, os.path.realpath(__file__), "ui", "run", "--port", str(port)],
            stdout=log_f,
            stderr=subprocess.STDOUT,
            start_new_session=True
        )
    with open(UI_PID_FILE, "w") as f:
        f.write(str(proc.pid))

    # Verify it starts
    for _ in range(12):
        time.sleep(0.2)
        tcp_ok, _ = check_tcp_port(port)
        if tcp_ok:
            break

    print(f"\n{CLR_BOLD}{CLR_CYAN}======================================================================{CLR_RESET}")
    print(f"{CLR_BOLD}{CLR_GREEN}⚡ Service Control Center launched in background (PID {proc.pid})!{CLR_RESET}")
    print(f"👉 UI Dashboard: {CLR_BOLD}{CLR_CYAN}http://localhost:{port}/{CLR_RESET}")
    print(f"👉 Stop command: {CLR_BOLD}iot-ctl ui stop{CLR_RESET}")
    print(f"{CLR_BOLD}{CLR_CYAN}======================================================================{CLR_RESET}\n")


def cmd_ui_restart(port=5174):
    """Restart the UI Control Center."""
    cmd_ui_stop(port=port)
    time.sleep(0.5)
    cmd_ui_start(port=port, foreground=False)


def cmd_serve_ui(port=5174, host="127.0.0.1"):
    """Start the self-contained UI server on port 5174 (foreground)."""
    server_address = (host, port)
    httpd = HTTPServer(server_address, UnifiedServiceServer)
    print(f"\n{CLR_BOLD}{CLR_CYAN}======================================================================{CLR_RESET}")
    print(f"{CLR_BOLD}{CLR_GREEN}⚡ IoT Multi-Tier Fleet & Service Control Center LIVE!{CLR_RESET}")
    print(f"👉 UI Dashboard: {CLR_BOLD}{CLR_CYAN}http://localhost:{port}/{CLR_RESET}")
    print(f"👉 REST API:     {CLR_BOLD}{CLR_CYAN}http://localhost:{port}/api/services{CLR_RESET}")
    print(f"{CLR_GRAY}Self-contained standalone tool. Control Docker, view live logs, run tests.{CLR_RESET}")
    print(f"{CLR_BOLD}{CLR_CYAN}======================================================================{CLR_RESET}\n")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down Service Control Center...")
        httpd.server_close()


def main():
    parser = argparse.ArgumentParser(description="IoT Multi-Tier Service Fleet Control Center (iot-ctl)")
    subparsers = parser.add_subparsers(dest="command")

    # ui
    p_ui = subparsers.add_parser("ui", help="Manage the self-contained Web UI Control Center")
    p_ui.add_argument("action", nargs="?", default="start", choices=["start", "stop", "restart", "status", "run"], help="Action: start (default), stop, restart, status, run")
    p_ui.add_argument("--port", type=int, default=5174, help="Port to listen on (default: 5174)")
    p_ui.add_argument("--foreground", action="store_true", help="Run in foreground instead of daemon")

    # serve alias
    p_serve = subparsers.add_parser("serve", help="Run UI in foreground")
    p_serve.add_argument("--port", type=int, default=5174, help="Port to listen on (default: 5174)")

    # status
    p_status = subparsers.add_parser("status", help="Show status of all services")
    p_status.add_argument("service", nargs="?", default=None, help="Optional service name or 'ui'")
    p_status.add_argument("--json", action="store_true", help="Output JSON")

    # start
    p_start = subparsers.add_parser("start", help="Start service or all services")
    p_start.add_argument("service", nargs="?", default="all", help="Service name, 'ui', or 'all'")

    # stop
    p_stop = subparsers.add_parser("stop", help="Stop service or all services")
    p_stop.add_argument("service", nargs="?", default="all", help="Service name, 'ui', or 'all'")

    # restart
    p_restart = subparsers.add_parser("restart", help="Restart service or all services")
    p_restart.add_argument("service", nargs="?", default="all", help="Service name, 'ui', or 'all'")

    # logs
    p_logs = subparsers.add_parser("logs", help="View logs for a service")
    p_logs.add_argument("service", help="Service name")
    p_logs.add_argument("-n", "--lines", type=int, default=50, help="Number of lines")

    # test
    subparsers.add_parser("test", help="Run end-to-end multi-tier pipeline integration tests")

    args = parser.parse_args()

    # Route UI actions
    if args.command in ["ui", "serve"] or not args.command:
        port = getattr(args, "port", 5174)
        action = getattr(args, "action", "start")
        if args.command == "serve":
            action = "run"

        if action == "start":
            cmd_ui_start(port=port, foreground=getattr(args, "foreground", False))
        elif action == "stop":
            cmd_ui_stop(port=port)
        elif action == "restart":
            cmd_ui_restart(port=port)
        elif action == "status":
            cmd_ui_status(port=port)
        elif action == "run":
            cmd_serve_ui(port=port)

    elif args.command == "status":
        if getattr(args, "service", None) in ["ui", "hub"]:
            cmd_ui_status()
        else:
            cmd_status(json_mode=getattr(args, "json", False))

    elif args.command == "start":
        if args.service in ["ui", "hub"]:
            cmd_ui_start()
        else:
            cmd_start(args.service)
            time.sleep(1)
            cmd_status()

    elif args.command == "stop":
        if args.service in ["ui", "hub"]:
            cmd_ui_stop()
        else:
            cmd_stop(args.service)
            time.sleep(1)
            cmd_status()

    elif args.command == "restart":
        if args.service in ["ui", "hub"]:
            cmd_ui_restart()
        else:
            cmd_restart(args.service)
            time.sleep(1)
            cmd_status()

    elif args.command == "logs":
        if args.service in ["ui", "hub"]:
            if os.path.exists(UI_LOG_FILE):
                with open(UI_LOG_FILE, "r") as f:
                    print("".join(f.readlines()[-args.lines:]))
            else:
                print("No UI logs found.")
        else:
            print(get_service_logs(args.service, lines=args.lines))

    elif args.command == "test":
        res = run_pipeline_test()
        print(f"\n{CLR_BOLD}{CLR_CYAN}Pipeline Test Results: {res['score']}{CLR_RESET}")
        for t in res["tests"]:
            status_clr = CLR_GREEN if t["passed"] else CLR_RED
            print(f"  [{status_clr}{t['status']}{CLR_RESET}] {t['name']:<30} Port {t['port']:<6} {t['message']}")
        print()


if __name__ == "__main__":
    main()
