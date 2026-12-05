#!/usr/bin/env python3
import os
"""
Updates index.html for Teacher Qualification Academy:
- Adds Teacher Certification Badge & Progress Tracker
- Adds Projector Mode button & Modal
- Refines tab buttons to feature all 6 modes:
  1. 📖 Master Lecture & Deep Study
  2. 📝 Teacher Notes & ELI5
  3. 🖥️ Presentation Slides
  4. ⚡ Interactive Simulator
  5. 🛠️ Lab & Troubleshooting
  6. 🎓 Teacher Qualification Exam
"""

INDEX_HTML_CONTENT = """<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>IoT Solutions Teacher Qualification & Mastery Academy</title>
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
      <div class="h-8 w-8 rounded-lg bg-gradient-to-tr from-amber-500 via-cyan-500 to-indigo-600 flex items-center justify-center shadow-lg shadow-cyan-500/20">
        <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"/>
        </svg>
      </div>
      <div>
        <h1 class="text-sm font-bold tracking-tight text-zinc-100 flex items-center gap-2">
          IoT Teacher Qualification & Mastery Academy
          <span class="text-[10px] uppercase tracking-wider px-2 py-0.5 rounded-full bg-amber-500/10 text-amber-400 border border-amber-500/20 font-semibold">Zero &rarr; Expert</span>
        </h1>
        <p class="text-[11px] text-zinc-400">Complete Pedagogical Training, Slide Decks, Teacher Notes & Certification Exams</p>
      </div>
    </div>

    <!-- Right Controls: Mode Toggle, Slide Launcher & Certification Stats -->
    <div class="flex items-center space-x-3">
      <!-- Projector Slide Mode Button -->
      <button onclick="launchProjectorMode()" class="px-2.5 py-1 rounded-md text-xs font-semibold bg-indigo-500/20 text-indigo-300 border border-indigo-500/30 hover:bg-indigo-500/30 transition-all flex items-center space-x-1.5">
        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"/>
        </svg>
        <span>📽️ Slide Projector</span>
      </button>

      <!-- Lab Modality Switcher -->
      <div class="hidden lg:flex items-center space-x-1 bg-zinc-900 border border-zinc-800 rounded-lg p-0.5 text-xs">
        <button id="mode-virtual" onclick="setLabMode('virtual')" class="px-2 py-1 rounded font-medium transition-all bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
          🐳 Docker
        </button>
        <button id="mode-physical" onclick="setLabMode('physical')" class="px-2 py-1 rounded font-medium transition-all text-zinc-400 hover:text-zinc-200">
          ⚡ Hardware Bench
        </button>
      </div>

      <!-- Teacher Certification Progress -->
      <div class="flex items-center space-x-2 text-xs text-zinc-400 border-l border-zinc-800 pl-3">
        <span class="hidden sm:inline">Certified:</span>
        <div class="w-20 bg-zinc-800 rounded-full h-2 overflow-hidden">
          <div id="cohort-progress-bar" class="bg-gradient-to-r from-amber-500 to-emerald-400 h-2 rounded-full transition-all duration-300" style="width: 10%"></div>
        </div>
        <span id="cohort-progress-text" class="text-zinc-200 font-mono font-medium text-[11px]">1/10 Exams</span>
      </div>
    </div>
  </header>

  <!-- Main Layout -->
  <div class="flex flex-1 overflow-hidden">
    <!-- Left Navigation Sidebar -->
    <aside class="w-72 border-r border-zinc-800/80 bg-zinc-900/40 flex flex-col justify-between overflow-y-auto">
      <div class="p-3 space-y-4">
        <!-- Search filter -->
        <div class="relative">
          <input type="text" id="module-search" placeholder="Search lectures, slides, exams..." 
            oninput="filterModules()"
            class="w-full bg-zinc-950 border border-zinc-800 rounded-md py-1.5 pl-8 pr-3 text-xs text-zinc-200 placeholder-zinc-500 focus:outline-none focus:border-cyan-500">
          <svg class="w-4 h-4 text-zinc-500 absolute left-2.5 top-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
          </svg>
        </div>

        <!-- Syllabus Module List -->
        <div class="space-y-1" id="module-nav-list">
          <!-- Injected dynamically -->
        </div>
      </div>

      <!-- Teacher Academy Certification Status Footer -->
      <div class="p-3 border-t border-zinc-800/80 bg-zinc-950/60">
        <div class="text-[11px] text-zinc-400 font-medium mb-1.5 flex items-center justify-between">
          <span>Instructor Qualification</span>
          <span class="text-amber-400 font-mono font-bold" id="badge-cert-status">Level: Candidate</span>
        </div>
        <p class="text-[10px] text-zinc-500 leading-normal">Complete master lectures and achieve &ge;80% on each module exam to earn the Lead IoT Instructor Certification.</p>
      </div>
    </aside>

    <!-- Center/Right Canvas Area -->
    <main class="flex-1 flex flex-col overflow-y-auto bg-zinc-950 p-6" id="main-content-canvas">
      <div id="module-container">
        <!-- Injected dynamically -->
      </div>
    </main>
  </div>

  <!-- Full-Screen Projector Slide Modal -->
  <div id="projector-modal" class="fixed inset-0 bg-black/95 backdrop-blur-xl z-50 hidden flex flex-col justify-between p-8">
    <div class="flex items-center justify-between border-b border-zinc-800 pb-4">
      <div class="flex items-center space-x-3">
        <span id="proj-module-badge" class="px-2.5 py-1 rounded bg-cyan-500/20 text-cyan-300 font-mono text-xs font-bold">Module 00</span>
        <h2 id="proj-module-title" class="text-base font-bold text-white">Foundations & Primer</h2>
      </div>
      <div class="flex items-center space-x-4">
        <button onclick="toggleProjectorNotes()" id="btn-toggle-notes" class="px-3 py-1 rounded bg-zinc-800 hover:bg-zinc-700 text-xs text-zinc-200">
          📝 Toggle Speaker Notes (S)
        </button>
        <button onclick="closeProjectorMode()" class="px-3 py-1 rounded bg-rose-500/20 text-rose-300 hover:bg-rose-500/30 text-xs font-semibold">
          ✕ Exit Projector (Esc)
        </button>
      </div>
    </div>

    <!-- Main Projector Slide Canvas -->
    <div class="flex-1 flex flex-col justify-center items-center max-w-5xl mx-auto w-full my-6">
      <div id="proj-slide-card" class="w-full bg-zinc-900/90 border border-zinc-700 rounded-2xl p-8 shadow-2xl space-y-6">
        <!-- Slide content injected here -->
      </div>

      <!-- Speaker Notes Collapsible Drawer -->
      <div id="proj-speaker-notes-box" class="w-full mt-4 p-4 bg-amber-950/20 border border-amber-500/40 rounded-xl text-xs text-amber-200 hidden">
        <span class="font-bold text-amber-400 block mb-1 uppercase tracking-wider">Teacher's Private Speaker Notes & Delivery Prompts:</span>
        <div id="proj-speaker-notes-text" class="leading-relaxed font-mono"></div>
      </div>
    </div>

    <!-- Projector Navigation Footer -->
    <div class="flex items-center justify-between border-t border-zinc-800 pt-4 max-w-5xl mx-auto w-full">
      <button onclick="prevSlide()" class="px-4 py-2 rounded-lg bg-zinc-800 hover:bg-zinc-700 text-xs font-semibold text-zinc-200 flex items-center space-x-1">
        <span>← Previous Slide</span>
      </button>
      <span id="proj-slide-counter" class="text-xs font-mono text-zinc-400">Slide 1 of 6</span>
      <button onclick="nextSlide()" class="px-4 py-2 rounded-lg bg-cyan-600 hover:bg-cyan-500 text-xs font-semibold text-white flex items-center space-x-1">
        <span>Next Slide →</span>
      </button>
    </div>
  </div>

  <!-- Notification Toast -->
  <div id="toast" class="fixed bottom-6 right-6 bg-zinc-900 border border-zinc-700 text-zinc-100 text-xs px-4 py-2.5 rounded-lg shadow-2xl opacity-0 transition-all pointer-events-none z-50 flex items-center space-x-2">
    <svg class="w-4 h-4 text-emerald-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/>
    </svg>
    <span id="toast-text">Copied to clipboard!</span>
  </div>

  <script src="app.js"></script>
</body>
</html>
"""

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html"), "w", encoding="utf-8") as f:
    f.write(INDEX_HTML_CONTENT)

print("Updated index.html for Teacher Qualification Academy.")
