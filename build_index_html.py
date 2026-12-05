#!/usr/bin/env python3
"""
Build the complete index.html for the IoT Teacher's Companion Dashboard.
Contains all 9 modules with complete interactive simulations, stage scripts,
enterprise case studies, and lab blueprints.
"""

import os

OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>IoT Solutions Master Companion | Instructor's Interactive Dashboard</title>
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          colors: {
            zinc: {
              950: '#09090b',
              900: '#121215',
              850: '#18181b',
              800: '#27272a',
              700: '#3f3f46',
            },
            cyan: {
              400: '#22d3ee',
              500: '#06b6d4',
              600: '#0891b2',
            },
            emerald: {
              400: '#34d399',
              500: '#10b981',
            }
          },
          fontFamily: {
            sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
            mono: ['JetBrains Mono', 'Fira Code', 'Courier New', 'monospace'],
          }
        }
      }
    }
  </script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <style>
    body { font-family: 'Inter', sans-serif; }
    code, pre { font-family: 'JetBrains Mono', monospace; }
    /* Custom scrollbars */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: #09090b; }
    ::-webkit-scrollbar-thumb { background: #27272a; border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: #3f3f46; }
    .tab-active { border-color: #22d3ee; color: #22d3ee; background: rgba(34, 211, 238, 0.05); }
    .sim-slider::-webkit-slider-thumb {
      appearance: none;
      width: 16px;
      height: 16px;
      border-radius: 50%;
      background: #22d3ee;
      cursor: pointer;
    }
  </style>
</head>
<body class="bg-zinc-950 text-zinc-100 min-h-screen flex flex-col selection:bg-cyan-500/20 selection:text-cyan-300">

  <!-- Top Global Header -->
  <header class="h-14 border-b border-zinc-800/80 bg-zinc-950/80 backdrop-blur-md sticky top-0 z-50 px-4 flex items-center justify-between">
    <div class="flex items-center space-x-3">
      <div class="h-8 w-8 rounded-lg bg-gradient-to-tr from-cyan-600 to-indigo-600 flex items-center justify-center shadow-lg shadow-cyan-500/20">
        <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/>
        </svg>
      </div>
      <div>
        <h1 class="text-sm font-bold tracking-tight text-zinc-100 flex items-center gap-2">
          IoT Solutions Master Companion
          <span class="text-[10px] uppercase tracking-wider px-2 py-0.5 rounded-full bg-cyan-500/10 text-cyan-400 border border-cyan-500/20 font-semibold">Teacher Edition</span>
        </h1>
        <p class="text-[11px] text-zinc-400">Advanced-to-Expert Architecture & Engineering • 25 Trainees / Cohort</p>
      </div>
    </div>

    <!-- Right Controls: Lab Environment Switcher & Cohort Stats -->
    <div class="flex items-center space-x-4">
      <div class="hidden md:flex items-center space-x-2 bg-zinc-900 border border-zinc-800 rounded-lg p-1 text-xs">
        <span class="text-zinc-400 px-2 font-medium">Lab Modality:</span>
        <button id="mode-virtual" onclick="setLabMode('virtual')" class="px-2.5 py-1 rounded font-medium transition-all bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
          🐳 Virtualized Docker Stack
        </button>
        <button id="mode-physical" onclick="setLabMode('physical')" class="px-2.5 py-1 rounded font-medium transition-all text-zinc-400 hover:text-zinc-200">
          ⚡ Physical Bench (RPi4 / ESP32)
        </button>
      </div>

      <div class="flex items-center space-x-2 text-xs text-zinc-400 border-l border-zinc-800 pl-4">
        <span>Cohort Progress:</span>
        <div class="w-24 bg-zinc-800 rounded-full h-2 overflow-hidden">
          <div id="cohort-progress-bar" class="bg-gradient-to-r from-cyan-500 to-emerald-400 h-2 rounded-full transition-all duration-300" style="width: 22%"></div>
        </div>
        <span id="cohort-progress-text" class="text-zinc-200 font-mono font-medium">2/9 Completed</span>
      </div>
    </div>
  </header>

  <!-- Main Layout: Sidebar + Canvas -->
  <div class="flex flex-1 overflow-hidden">
    <!-- Left Navigation Sidebar -->
    <aside class="w-72 border-r border-zinc-800/80 bg-zinc-900/40 flex flex-col justify-between overflow-y-auto">
      <div class="p-3 space-y-4">
        <!-- Search filter -->
        <div class="relative">
          <input type="text" id="module-search" placeholder="Filter concepts, protocols, labs..." 
            oninput="filterModules()"
            class="w-full bg-zinc-950 border border-zinc-800 rounded-md py-1.5 pl-8 pr-3 text-xs text-zinc-200 placeholder-zinc-500 focus:outline-none focus:border-cyan-500">
          <svg class="w-4 h-4 text-zinc-500 absolute left-2.5 top-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
          </svg>
        </div>

        <!-- Syllabus Module List -->
        <div class="space-y-1" id="module-nav-list">
          <!-- Modules 1 to 9 injected via script -->
        </div>
      </div>

      <!-- Cohort Class Management Footer -->
      <div class="p-3 border-t border-zinc-800/80 bg-zinc-950/60">
        <div class="text-[11px] text-zinc-400 font-medium mb-1.5 flex items-center justify-between">
          <span>Active Cohort Checklist</span>
          <span class="text-cyan-400 font-mono">25 Trainees</span>
        </div>
        <div class="text-[11px] text-zinc-500 space-y-1">
          <label class="flex items-center space-x-2 cursor-pointer hover:text-zinc-300">
            <input type="checkbox" id="chk-round1" checked class="rounded border-zinc-700 bg-zinc-900 text-cyan-500">
            <span>Round 1: Edge & Protocol Labs</span>
          </label>
          <label class="flex items-center space-x-2 cursor-pointer hover:text-zinc-300">
            <input type="checkbox" id="chk-round2" class="rounded border-zinc-700 bg-zinc-900 text-cyan-500">
            <span>Round 2: Security & Capstone Stack</span>
          </label>
        </div>
      </div>
    </aside>

    <!-- Center/Right Canvas Area -->
    <main class="flex-1 flex flex-col overflow-y-auto bg-zinc-950 p-6" id="main-content-canvas">
      <!-- Active Module Header & Sub-Navigation -->
      <div id="module-container">
        <!-- Injected dynamically -->
      </div>
    </main>
  </div>

  <!-- Notification Toast -->
  <div id="toast" class="fixed bottom-6 right-6 bg-zinc-900 border border-zinc-700 text-zinc-100 text-xs px-4 py-2.5 rounded-lg shadow-2xl opacity-0 transition-all pointer-events-none z-50 flex items-center space-x-2">
    <svg class="w-4 h-4 text-emerald-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/>
    </svg>
    <span id="toast-text">Copied to clipboard!</span>
  </div>

  <!-- Embed data and interactive app logic -->
  <script src="app.js"></script>
</body>
</html>
"""

with open(OUTPUT_FILE, "w") as f:
    f.write(HTML_TEMPLATE)

print("Generated index.html template.")
