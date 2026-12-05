import React, { useState, useEffect, useCallback } from 'react';
import {
  Server,
  X,
  ExternalLink,
  RefreshCw,
  Play,
  Square,
  RotateCcw,
  CheckCircle2,
  AlertTriangle,
  Copy,
  Check,
  Terminal,
  Activity
} from 'lucide-react';

export interface ServiceInfo {
  id: string;
  name: string;
  category: string;
  type: 'docker' | 'host';
  primary_port: number | null;
  ports: number[];
  url: string | null;
  creds: string;
  is_online: boolean;
  latency_ms: number | null;
  details: string;
}

interface PipelineTestItem {
  id: string;
  name: string;
  port: number;
  passed: boolean;
  status: string;
  message: string;
}

interface PipelineTestResponse {
  score: string;
  passed: boolean;
  tests: PipelineTestItem[];
}

interface ServicesModalProps {
  isOpen: boolean;
  onClose: () => void;
}

const SERVICE_MANAGER_URL = 'http://localhost:5174';

const FALLBACK_SERVICES: ServiceInfo[] = [
  {
    id: 'emqx',
    name: 'EMQX MQTT Broker',
    category: 'Ingestion Tier',
    type: 'docker',
    primary_port: 18083,
    ports: [1883, 8883, 18083],
    url: 'http://localhost:18083',
    creds: 'admin / public',
    is_online: false,
    latency_ms: null,
    details: 'Service manager offline — status unknown',
  },
  {
    id: 'influxdb',
    name: 'InfluxDB Time-Series DB',
    category: 'Storage Tier',
    type: 'docker',
    primary_port: 8086,
    ports: [8086],
    url: 'http://localhost:8086',
    creds: 'iot_admin / iot_password123 (Org: industrial_iot)',
    is_online: false,
    latency_ms: null,
    details: 'Service manager offline — status unknown',
  },
  {
    id: 'grafana',
    name: 'Grafana Visualizer',
    category: 'Visualization Tier',
    type: 'docker',
    primary_port: 3000,
    ports: [3000],
    url: 'http://localhost:3000',
    creds: 'admin / admin',
    is_online: false,
    latency_ms: null,
    details: 'Service manager offline — status unknown',
  },
  {
    id: 'nodered',
    name: 'Node-RED Integration',
    category: 'Gateway Tier',
    type: 'docker',
    primary_port: 1880,
    ports: [1880],
    url: 'http://localhost:1880',
    creds: 'None (Classroom Mode)',
    is_online: false,
    latency_ms: null,
    details: 'Service manager offline — status unknown',
  },
  {
    id: 'kafka',
    name: 'Apache Kafka (KRaft)',
    category: 'Streaming Tier',
    type: 'docker',
    primary_port: 9092,
    ports: [9092],
    url: null,
    creds: 'PLAINTEXT',
    is_online: false,
    latency_ms: null,
    details: 'Service manager offline — status unknown',
  },
  {
    id: 'thingsboard',
    name: 'ThingsBoard Digital Twin',
    category: 'Twin Tier',
    type: 'docker',
    primary_port: 9090,
    ports: [9090],
    url: 'http://localhost:9090',
    creds: 'sysadmin@thingsboard.org / sysadmin',
    is_online: false,
    latency_ms: null,
    details: 'Service manager offline — status unknown',
  },
  {
    id: 'frontend',
    name: 'React + Vite Academy',
    category: 'Presentation Tier',
    type: 'host',
    primary_port: 5173,
    ports: [5173],
    url: 'http://localhost:5173',
    creds: 'Public Web App',
    is_online: false,
    latency_ms: null,
    details: 'Service manager offline — status unknown',
  },
  {
    id: 'telemetry',
    name: 'Edge Telemetry Simulator',
    category: 'Simulation Tier',
    type: 'host',
    primary_port: null,
    ports: [],
    url: null,
    creds: 'Simulates 10 industrial machines',
    is_online: false,
    latency_ms: null,
    details: 'Service manager offline — status unknown',
  },
];

async function queryServicesApi(): Promise<{ services: ServiceInfo[] | null; reachable: boolean }> {
  try {
    const res = await fetch(`${SERVICE_MANAGER_URL}/api/services`);
    if (!res.ok) {
      return { services: null, reachable: false };
    }
    const data = await res.json();
    if (Array.isArray(data.services)) {
      return { services: data.services, reachable: true };
    }
    return { services: null, reachable: false };
  } catch {
    return { services: null, reachable: false };
  }
}

export const ServicesModal: React.FC<ServicesModalProps> = ({ isOpen, onClose }) => {
  const isLocalHost =
    typeof window !== 'undefined' &&
    ['localhost', '127.0.0.1'].includes(window.location.hostname);

  const [services, setServices] = useState<ServiceInfo[]>(FALLBACK_SERVICES);
  const [managerReachable, setManagerReachable] = useState<boolean | null>(
    isLocalHost ? null : false
  );
  const [loading, setLoading] = useState<boolean>(false);
  const [copiedId, setCopiedId] = useState<string | null>(null);
  const [actionLoading, setActionLoading] = useState<Record<string, boolean>>({});
  const [testResult, setTestResult] = useState<string | null>(null);

  const refreshServices = useCallback(async (showSpinner = true) => {
    if (showSpinner) {
      setLoading(true);
    }
    const { services: nextServices, reachable } = await queryServicesApi();
    setManagerReachable(reachable);
    if (nextServices) {
      setServices(nextServices);
    }
    if (showSpinner) {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    if (!isOpen || !isLocalHost) return;

    let cancelled = false;
    const poll = async () => {
      const { services: nextServices, reachable } = await queryServicesApi();
      if (cancelled) return;
      setManagerReachable(reachable);
      if (nextServices) {
        setServices(nextServices);
      }
      setLoading(false);
    };

    void poll();
    const interval = setInterval(() => {
      void poll();
    }, 4000);

    return () => {
      cancelled = true;
      clearInterval(interval);
    };
  }, [isOpen, isLocalHost]);

  const handleCopy = (text: string, id: string) => {
    navigator.clipboard.writeText(text);
    setCopiedId(id);
    setTimeout(() => setCopiedId(null), 2000);
  };

  const handleAction = async (serviceId: string, action: 'start' | 'stop' | 'restart') => {
    try {
      setActionLoading((prev) => ({ ...prev, [serviceId]: true }));
      const res = await fetch(`${SERVICE_MANAGER_URL}/api/services/${serviceId}/${action}`, {
        method: 'POST',
      });
      if (!res.ok) {
        setTestResult(`Action "${action}" on ${serviceId} failed (HTTP ${res.status}).`);
      }
      await refreshServices(false);
    } catch {
      setManagerReachable(false);
      setTestResult(`Cannot ${action} "${serviceId}": Service Manager (port 5174) is offline. Run ./iot-ctl ui first.`);
    } finally {
      setActionLoading((prev) => ({ ...prev, [serviceId]: false }));
    }
  };

  const handleRunDiagnostic = async () => {
    setTestResult('Running end-to-end diagnostic probes via Service Manager (/api/test)...');
    try {
      const [testRes] = await Promise.all([
        fetch(`${SERVICE_MANAGER_URL}/api/test`),
        refreshServices(false),
      ]);
      if (!testRes.ok) {
        setTestResult(`Diagnostic probe failed (HTTP ${testRes.status}).`);
        return;
      }
      const data: PipelineTestResponse = await testRes.json();
      const failedNames = data.tests.filter((t) => !t.passed).map((t) => `${t.name} (${t.port})`);
      if (failedNames.length === 0) {
        setTestResult(`Diagnostic Complete: ${data.score}. All core telemetry channels functional.`);
      } else {
        setTestResult(`Diagnostic Complete: ${data.score}. Offline: ${failedNames.join(', ')}.`);
      }
    } catch {
      setManagerReachable(false);
      setTestResult('Service Manager (port 5174) is offline. Start it with `./iot-ctl ui` to run live probes.');
    }
  };

  if (!isOpen) return null;

  const onlineCount = services.filter((s) => s.is_online).length;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-sm animate-in fade-in duration-200">
      <div className="bg-zinc-950 border border-zinc-800 rounded-2xl w-full max-w-4xl max-h-[90vh] flex flex-col shadow-2xl overflow-hidden">
        {/* Header */}
        <div className="flex items-center justify-between px-6 py-4 border-b border-zinc-800/80 bg-zinc-900/60">
          <div className="flex items-center space-x-3">
            <div className="p-2 rounded-xl bg-cyan-500/10 border border-cyan-500/20 text-cyan-400">
              <Server className="w-5 h-5" />
            </div>
            <div>
              <div className="flex items-center gap-2">
                <h2 className="text-base font-bold text-white">
                  Multi-Tier Service Manager
                </h2>
                <span
                  className={`px-2 py-0.5 rounded-full text-[10px] font-mono font-bold border ${
                    managerReachable === false
                      ? 'bg-amber-500/15 text-amber-300 border-amber-500/30'
                      : 'bg-emerald-500/20 text-emerald-300 border-emerald-500/30'
                  }`}
                >
                  {managerReachable === false ? 'Manager Offline' : `${onlineCount}/${services.length} Online`}
                </span>
              </div>
              <p className="text-xs text-zinc-400">
                Monitor and control Docker containers, broker ports, storage backends, and host processes
              </p>
            </div>
          </div>

          <div className="flex items-center space-x-2">
            <a
              href="http://localhost:5174/"
              target="_blank"
              rel="noopener noreferrer"
              className="hidden sm:flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg text-xs font-semibold bg-cyan-600/20 hover:bg-cyan-600/30 text-cyan-300 border border-cyan-500/30 transition"
              title="Open Standalone Self-Contained Management Dashboard"
            >
              <span>Self-Contained UI (5174)</span>
              <ExternalLink className="w-3.5 h-3.5" />
            </a>
            <button
              onClick={() => void refreshServices(true)}
              disabled={loading}
              className="p-2 rounded-lg bg-zinc-800 hover:bg-zinc-700 text-zinc-300 transition"
              title="Refresh Status"
            >
              <RefreshCw className={`w-4 h-4 ${loading ? 'animate-spin text-cyan-400' : ''}`} />
            </button>
            <button
              onClick={onClose}
              className="p-2 rounded-lg bg-zinc-800 hover:bg-zinc-700 text-zinc-400 hover:text-white transition"
            >
              <X className="w-4 h-4" />
            </button>
          </div>
        </div>

        {/* Content Body */}
        <div className="flex-1 overflow-y-auto p-6 space-y-6">
          {managerReachable === false && (
            <div className="p-3.5 bg-amber-500/10 border border-amber-500/30 rounded-xl flex items-start gap-3 text-xs text-amber-200">
              <AlertTriangle className="w-4 h-4 text-amber-400 flex-shrink-0 mt-0.5" />
              <div>
                {isLocalHost ? (
                  <>
                    <span className="font-semibold">Service Manager API (port 5174) is not reachable.</span>{' '}
                    Live status and Start/Stop controls require the local control hub. Run{' '}
                    <code className="px-1.5 py-0.5 rounded bg-black/50 border border-amber-500/20 text-amber-300">
                      python3 service_manager.py ui
                    </code>{' '}
                    (or <code className="px-1.5 py-0.5 rounded bg-black/50 border border-amber-500/20 text-amber-300">./iot-ctl ui</code>) to connect.
                  </>
                ) : (
                  <>
                    <span className="font-semibold">Hosted Academy Mode:</span>{' '}
                    The Docker lab stack (EMQX, Kafka, InfluxDB, Grafana, ThingsBoard, Node-RED) runs locally on your lab machine or VM, not in the cloud web host. Clone the repo and run{' '}
                    <code className="px-1.5 py-0.5 rounded bg-black/50 border border-amber-500/20 text-amber-300">
                      python3 service_manager.py ui
                    </code>{' '}
                    locally to manage containers.
                  </>
                )}
              </div>
            </div>
          )}

          {/* Quick CLI Banner */}
          <div className="p-3.5 bg-zinc-900/90 border border-zinc-800 rounded-xl flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3">
            <div className="flex items-center space-x-2 text-xs font-mono text-zinc-300">
              <Terminal className="w-4 h-4 text-cyan-400 flex-shrink-0" />
              <span>Unified CLI Tool:</span>
              <code className="text-cyan-300 bg-black/60 px-2 py-0.5 rounded border border-zinc-800">
                ./iot-ctl status
              </code>
              <span className="text-zinc-500 hidden sm:inline">|</span>
              <code className="text-zinc-400 bg-black/60 px-2 py-0.5 rounded border border-zinc-800 hidden sm:inline">
                ./iot-ctl start all
              </code>
              <code className="text-zinc-400 bg-black/60 px-2 py-0.5 rounded border border-zinc-800 hidden sm:inline">
                ./iot-ctl test
              </code>
            </div>

            <button
              onClick={handleRunDiagnostic}
              className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-cyan-600 hover:bg-cyan-500 text-white shadow-md transition"
            >
              <Activity className="w-3.5 h-3.5" />
              <span>Run Pipeline Test</span>
            </button>
          </div>

          {testResult && (
            <div className="p-3 bg-zinc-900 border border-cyan-500/30 rounded-lg text-xs font-mono text-cyan-300">
              {testResult}
            </div>
          )}

          {/* Service Cards Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {services.map((svc) => (
              <div
                key={svc.id}
                className={`p-4 bg-zinc-900/70 border rounded-xl flex flex-col justify-between space-y-3 transition ${
                  svc.is_online ? 'border-zinc-800 hover:border-zinc-700' : 'border-zinc-800/50 opacity-80'
                }`}
              >
                <div>
                  <div className="flex items-start justify-between gap-2">
                    <div>
                      <div className="flex items-center gap-2">
                        <span
                          className={`w-2.5 h-2.5 rounded-full ${
                            svc.is_online ? 'bg-emerald-400 shadow-sm shadow-emerald-400/50' : 'bg-zinc-600'
                          }`}
                        />
                        <h3 className="text-sm font-bold text-white">{svc.name}</h3>
                      </div>
                      <span className="text-[10px] font-mono text-zinc-500 uppercase tracking-wider block mt-0.5">
                        {svc.category} • {svc.type.toUpperCase()}
                      </span>
                    </div>

                    <div className="text-right">
                      <span
                        className={`text-[10px] px-2 py-0.5 rounded font-bold font-mono ${
                          svc.is_online
                            ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/30'
                            : 'bg-zinc-800 text-zinc-400 border border-zinc-700'
                        }`}
                      >
                        {svc.is_online ? 'ONLINE' : 'STOPPED'}
                      </span>
                      {svc.latency_ms !== null && (
                        <span className="text-[10px] text-zinc-500 font-mono block mt-0.5">
                          {svc.latency_ms} ms
                        </span>
                      )}
                    </div>
                  </div>

                  <div className="mt-3 text-xs text-zinc-400 space-y-1 font-mono">
                    <div className="flex items-center justify-between">
                      <span className="text-zinc-500">Ports:</span>
                      <span className="text-zinc-200">
                        {svc.ports.length > 0 ? svc.ports.join(', ') : 'Internal / Process'}
                      </span>
                    </div>
                    {svc.creds && (
                      <div className="flex items-center justify-between gap-2">
                        <span className="text-zinc-500">Creds:</span>
                        <div className="flex items-center gap-1.5 truncate">
                          <span className="text-zinc-300 truncate max-w-[170px]" title={svc.creds}>
                            {svc.creds}
                          </span>
                          <button
                            onClick={() => handleCopy(svc.creds, svc.id)}
                            className="p-1 rounded bg-zinc-800 hover:bg-zinc-700 text-zinc-400 hover:text-white"
                            title="Copy credentials"
                          >
                            {copiedId === svc.id ? (
                              <Check className="w-3 h-3 text-emerald-400" />
                            ) : (
                              <Copy className="w-3 h-3" />
                            )}
                          </button>
                        </div>
                      </div>
                    )}
                  </div>
                </div>

                {/* Footer Controls */}
                <div className="pt-3 border-t border-zinc-800/80 flex items-center justify-between gap-2">
                  <div className="flex items-center gap-1.5">
                    {svc.is_online ? (
                      <>
                        <button
                          onClick={() => handleAction(svc.id, 'stop')}
                          disabled={actionLoading[svc.id]}
                          className="px-2 py-1 rounded text-[11px] font-semibold bg-zinc-800 hover:bg-zinc-700 text-zinc-300 transition flex items-center gap-1 cursor-pointer"
                        >
                          <Square className="w-3 h-3 text-rose-400" />
                          <span>Stop</span>
                        </button>
                        <button
                          onClick={() => handleAction(svc.id, 'restart')}
                          disabled={actionLoading[svc.id]}
                          className="px-2 py-1 rounded text-[11px] font-semibold bg-zinc-800 hover:bg-zinc-700 text-zinc-300 transition flex items-center gap-1 cursor-pointer"
                        >
                          <RotateCcw className="w-3 h-3 text-amber-400" />
                          <span>Restart</span>
                        </button>
                      </>
                    ) : (
                      <button
                        onClick={() => handleAction(svc.id, 'start')}
                        disabled={actionLoading[svc.id]}
                        className="px-2.5 py-1 rounded text-[11px] font-semibold bg-emerald-600/30 hover:bg-emerald-600/50 text-emerald-200 border border-emerald-500/40 transition flex items-center gap-1 cursor-pointer"
                      >
                        <Play className="w-3 h-3 fill-current" />
                        <span>Start</span>
                      </button>
                    )}
                  </div>

                  {svc.url && (
                    <a
                      href={svc.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="flex items-center gap-1 text-xs text-cyan-400 hover:text-cyan-300 font-semibold transition"
                    >
                      <span>Open UI</span>
                      <ExternalLink className="w-3.5 h-3.5" />
                    </a>
                  )}
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Footer */}
        <div className="px-6 py-3 bg-zinc-950 border-t border-zinc-800 text-xs text-zinc-500 flex flex-col sm:flex-row items-center justify-between gap-2">
          <div className="flex items-center gap-2">
            <CheckCircle2 className="w-4 h-4 text-emerald-400" />
            <span>Docker Compose: <code className="text-zinc-400">labs/docker-compose.yml</code></span>
          </div>
          <span>CLI Utility: <code className="text-zinc-400">./iot-ctl [status|start|stop|restart|logs|test]</code></span>
        </div>
      </div>
    </div>
  );
};
