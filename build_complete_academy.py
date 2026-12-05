#!/usr/bin/env python3
import os
"""
Master Builder for Teacher Qualification Academy app.js
Integrates all 10 modules from curriculum_data package with:
  - Rich Master Lectures (Chapters, Formulas, Code Snippets, Case Studies, Worked Examples)
  - Teacher Margin Notes (ELI5, Icebreaker, Live Demo Script, Whiteboard, Traps, FAQs)
  - Classroom Slide Decks with Full-Screen Projector Mode
  - 10 Interactive Parameter-Tweaking Simulators (One per module!)
  - Hands-On Lab Blueprints with 4-Column Emergency Troubleshooting Matrix
  - Teacher Certification Exams with instant grading and pedagogical rationales
"""

import json
from curriculum_data import ALL_MODULES

print(f"Loaded {len(ALL_MODULES)} modules from curriculum_data.")

JS_ENGINE = """// IoT Solutions Teacher Qualification & Mastery Academy Engine
// Full Zero-to-Expert Curriculum with Projector Mode, Slides, Exams & Labs

let currentModuleId = 0;
let currentTab = 'lecture';
let currentLabMode = 'virtual';
let currentSlideIdx = 0;
let passedExams = new Set();
let completedModules = new Set([0]);

// Initialize Application
function initApp() {
  renderSidebar();
  renderCohortHeader();
  setModule(0);

  // Keyboard navigation for presentation slides
  document.addEventListener('keydown', (e) => {
    const modal = document.getElementById('projector-modal');
    const isProjectorOpen = modal && !modal.classList.contains('hidden');

    if (e.key === 'ArrowRight' || e.key === ' ') {
      if (isProjectorOpen || currentTab === 'slides') {
        e.preventDefault();
        nextSlide();
      }
    } else if (e.key === 'ArrowLeft') {
      if (isProjectorOpen || currentTab === 'slides') {
        e.preventDefault();
        prevSlide();
      }
    } else if (e.key === 'Escape') {
      closeProjectorMode();
    } else if (e.key === 's' || e.key === 'S') {
      if (isProjectorOpen) {
        toggleProjectorNotes();
      }
    }
  });
}

// Render Top Header
function renderCohortHeader() {
  const container = document.getElementById('cohort-header');
  if (!container) return;
  container.innerHTML = `
    <div class="flex items-center justify-between px-6 py-3 bg-zinc-950/80 border-b border-zinc-800 backdrop-blur-md">
      <div class="flex items-center space-x-3">
        <div class="h-2.5 w-2.5 rounded-full bg-emerald-400 animate-pulse"></div>
        <span class="text-xs font-semibold uppercase tracking-wider text-zinc-400">Master Instructor Training Portal</span>
        <span class="text-xs text-zinc-600">|</span>
        <span class="text-xs text-zinc-300">Cohort: Advanced Solutions (25 Trainees, 2 Rounds)</span>
      </div>
      <div class="flex items-center space-x-4">
        <div class="flex items-center space-x-2">
          <span class="text-xs text-zinc-400">Certification Progress:</span>
          <div class="w-32 bg-zinc-800 rounded-full h-2 overflow-hidden">
            <div id="cohort-progress-bar" class="bg-gradient-to-r from-cyan-500 to-emerald-400 h-2 rounded-full transition-all duration-500" style="width: 0%"></div>
          </div>
          <span id="cohort-progress-text" class="text-xs font-mono text-cyan-300">0/10 Certified</span>
        </div>
        <span id="badge-cert-status" class="px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-zinc-800 text-zinc-300 border border-zinc-700">
          Level: Candidate
        </span>
      </div>
    </div>
  `;
}

// Render Sidebar Navigation
function renderSidebar() {
  const sidebar = document.getElementById('sidebar-nav');
  if (!sidebar) return;

  sidebar.innerHTML = MODULES_DATA.map(m => {
    const isPassed = passedExams.has(m.id);
    const isActive = m.id === currentModuleId;
    return `
      <button onclick="setModule(${m.id})" class="w-full text-left p-3 rounded-xl transition-all flex items-start space-x-3 ${isActive ? 'bg-cyan-950/40 border border-cyan-500/40 shadow-lg shadow-cyan-950/50' : 'hover:bg-zinc-900/60 border border-transparent'}">
        <div class="flex-shrink-0 mt-0.5">
          ${isPassed ? `
            <div class="h-5 w-5 rounded-full bg-emerald-500/20 border border-emerald-400 text-emerald-400 flex items-center justify-center text-[10px] font-bold">✓</div>
          ` : `
            <div class="h-5 w-5 rounded-full ${isActive ? 'bg-cyan-500/20 border border-cyan-400 text-cyan-300' : 'bg-zinc-800 border border-zinc-700 text-zinc-400'} flex items-center justify-center text-[10px] font-mono font-bold">${m.id}</div>
          `}
        </div>
        <div class="flex-1 min-w-0">
          <div class="flex items-center justify-between">
            <span class="text-[10px] font-mono uppercase tracking-wider ${isActive ? 'text-cyan-400 font-bold' : 'text-zinc-500'}">Module 0${m.id}</span>
            <span class="text-[10px] text-zinc-500 font-mono">${m.duration.split(' ')[0]}h</span>
          </div>
          <p class="text-xs font-medium truncate ${isActive ? 'text-zinc-100 font-semibold' : 'text-zinc-400'}">${m.title}</p>
          <div class="flex items-center gap-1.5 mt-1">
            <span class="text-[9px] px-1.5 py-0.2 rounded bg-zinc-800/80 text-zinc-400 border border-zinc-700/50 truncate">${m.badge}</span>
            ${isPassed ? '<span class="text-[9px] text-emerald-400 font-mono">CERTIFIED</span>' : ''}
          </div>
        </div>
      </button>
    `;
  }).join('');
}

// Select Module
function setModule(id) {
  currentModuleId = id;
  currentSlideIdx = 0;
  renderSidebar();
  renderModuleHeader();
  setTab(currentTab);
}

// Render Active Module Header
function renderModuleHeader() {
  const m = MODULES_DATA.find(x => x.id === currentModuleId);
  const header = document.getElementById('active-module-header');
  if (!header) return;

  const isCertified = passedExams.has(m.id);

  header.innerHTML = `
    <div class="p-6 bg-gradient-to-r from-zinc-950 via-zinc-900 to-zinc-950 border-b border-zinc-800 flex flex-col md:flex-row md:items-center justify-between gap-4">
      <div class="space-y-1.5">
        <div class="flex items-center space-x-2.5">
          <span class="px-2 py-0.5 rounded text-[11px] font-mono font-bold bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
            MODULE 0${m.id}
          </span>
          <span class="text-xs text-zinc-400 font-mono">⏱️ ${m.duration}</span>
          ${isCertified ? `
            <span class="px-2 py-0.5 rounded text-[11px] font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 flex items-center gap-1">
              <span>✓</span> Certified Master Instructor
            </span>
          ` : `
            <span class="px-2 py-0.5 rounded text-[11px] font-mono bg-amber-500/10 text-amber-300 border border-amber-500/20">
              Exam Pending
            </span>
          `}
        </div>
        <h1 class="text-xl md:text-2xl font-extrabold text-white tracking-tight">${m.title}</h1>
        <p class="text-xs text-zinc-300 max-w-3xl leading-relaxed">${m.objective}</p>
      </div>

      <div class="flex items-center gap-2 flex-shrink-0">
        <button onclick="launchProjectorMode()" class="px-3.5 py-2 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-xs font-semibold text-white flex items-center space-x-1.5 shadow-lg shadow-indigo-500/20 transition-all">
          <span>📽️</span>
          <span>Projector Mode</span>
        </button>
        <button onclick="setTab('exam')" class="px-3.5 py-2 rounded-lg bg-cyan-600 hover:bg-cyan-500 text-xs font-semibold text-white flex items-center space-x-1.5 shadow-lg shadow-cyan-500/20 transition-all">
          <span>🎓</span>
          <span>Take Exam</span>
        </button>
      </div>
    </div>
  `;
}

// Select Tab
function setTab(tab) {
  currentTab = tab;
  const tabs = ['lecture', 'notes', 'slides', 'sim', 'lab', 'exam'];
  tabs.forEach(t => {
    const btn = document.getElementById(`tab-btn-${t}`);
    if (btn) {
      if (t === tab) {
        btn.className = "px-4 py-2.5 text-xs font-semibold rounded-lg bg-zinc-800 text-white border border-zinc-700 shadow-sm flex items-center gap-2 transition-all";
      } else {
        btn.className = "px-4 py-2.5 text-xs font-medium rounded-lg text-zinc-400 hover:text-zinc-200 hover:bg-zinc-900/60 flex items-center gap-2 transition-all";
      }
    }
  });

  const m = MODULES_DATA.find(x => x.id === currentModuleId);
  const content = document.getElementById('tab-content');

  if (tab === 'lecture') {
    renderLectureTab(m, content);
  } else if (tab === 'notes') {
    renderNotesTab(m, content);
  } else if (tab === 'slides') {
    renderSlidesTab(m, content);
  } else if (tab === 'sim') {
    renderSimulationTab(m, content);
  } else if (tab === 'lab') {
    renderLabTab(m, content);
  } else if (tab === 'exam') {
    renderExamTab(m, content);
  }
}

// 1. MASTER LECTURE TAB (Comprehensive, rich textbook depth)
function renderLectureTab(m, content) {
  content.innerHTML = `
    <div class="space-y-6">
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6">
        <span class="text-xs uppercase font-bold text-cyan-400 block mb-1">Study Guide & Technical Grounding</span>
        <h3 class="text-xl font-bold text-white mb-1">${m.lecture.title}</h3>
        <p class="text-xs text-zinc-400 mb-6 italic">${m.lecture.subtitle || ''}</p>

        <div class="space-y-6">
          ${m.lecture.sections.map((sec, idx) => `
            <div class="border-t border-zinc-800/80 pt-5 space-y-3">
              <h4 class="text-sm font-bold text-zinc-100 flex items-center gap-2">
                <span class="text-cyan-400 font-mono text-xs">Section ${idx + 1}:</span>
                <span>${sec.heading}</span>
              </h4>
              <p class="text-xs text-zinc-300 leading-relaxed whitespace-pre-line">${sec.content}</p>
              
              ${sec.formula ? `
                <div class="p-3 bg-indigo-950/30 border border-indigo-500/30 rounded-lg text-xs font-mono text-indigo-300 flex items-center gap-2">
                  <span class="text-indigo-400 font-bold">📐 Formula:</span>
                  <span>${sec.formula}</span>
                </div>
              ` : ''}

              ${sec.code ? `
                <pre class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed">${sec.code}</pre>
              ` : ''}
            </div>
          `).join('')}
        </div>

        ${m.lecture.caseStudy ? `
          <div class="bg-gradient-to-br from-zinc-900 to-zinc-950 border border-cyan-500/30 rounded-xl p-5 space-y-3 mt-8">
            <span class="text-xs font-bold uppercase tracking-wider text-cyan-400 flex items-center gap-1.5">
              <span>🏭 Enterprise Case Study: ${m.lecture.caseStudy.title}</span>
            </span>
            <div class="space-y-2 text-xs">
              <p class="text-zinc-300"><strong class="text-white">Deployment Scenario:</strong> ${m.lecture.caseStudy.scenario}</p>
              <p class="text-rose-300"><strong class="text-rose-400">Engineering Problem:</strong> ${m.lecture.caseStudy.problem}</p>
              <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-zinc-300 font-mono whitespace-pre-line leading-relaxed">
                <strong class="text-cyan-300">Solution Architecture:</strong><br/>
${m.lecture.caseStudy.architecture}
              </div>
              <p class="text-emerald-300"><strong class="text-emerald-400">Business & Technical Outcome:</strong> ${m.lecture.caseStudy.outcome}</p>
            </div>
          </div>
        ` : ''}

        ${m.lecture.workedExample ? `
          <div class="bg-gradient-to-br from-zinc-900 to-zinc-950 border border-emerald-500/30 rounded-xl p-5 space-y-3 mt-6">
            <span class="text-xs font-bold uppercase tracking-wider text-emerald-400 flex items-center gap-1.5">
              <span>🧮 Worked Numerical Calculation: ${m.lecture.workedExample.title}</span>
            </span>
            <div class="space-y-2 text-xs">
              <p class="text-zinc-300"><strong class="text-white">Problem Statement:</strong> ${m.lecture.workedExample.problem}</p>
              <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-emerald-300 font-mono whitespace-pre-line leading-relaxed">
${m.lecture.workedExample.stepByStepSolution}
              </div>
              <p class="text-zinc-300"><strong class="text-cyan-400">Pedagogical Conclusion:</strong> ${m.lecture.workedExample.conclusion}</p>
            </div>
          </div>
        ` : ''}
      </div>
    </div>
  `;
}

// 2. TEACHER NOTES & ELI5 TAB
function renderNotesTab(m, content) {
  content.innerHTML = `
    <div class="space-y-6">
      <!-- ELI5 Analogy Box -->
      <div class="bg-amber-950/20 border border-amber-500/40 rounded-xl p-5 space-y-2">
        <span class="text-xs font-bold uppercase tracking-wider text-amber-400 flex items-center gap-1.5">
          <span>👶 Explain Like I'm 5 (The Core Mental Model)</span>
        </span>
        <p class="text-xs text-amber-200 leading-relaxed font-mono">${m.teacherNotes.eli5}</p>
      </div>

      <!-- Classroom Icebreaker -->
      ${m.teacherNotes.icebreaker ? `
        <div class="bg-indigo-950/20 border border-indigo-500/30 rounded-xl p-5 space-y-2">
          <span class="text-xs font-bold uppercase tracking-wider text-indigo-400 flex items-center gap-1.5">
            <span>🎯 Socratic Classroom Icebreaker (Minute 0 Challenge)</span>
          </span>
          <p class="text-xs text-indigo-200 leading-relaxed">${m.teacherNotes.icebreaker}</p>
        </div>
      ` : ''}

      <!-- 5-Minute Live Teacher Demo Script -->
      ${m.teacherNotes.liveDemo ? `
        <div class="bg-emerald-950/20 border border-emerald-500/30 rounded-xl p-5 space-y-2">
          <span class="text-xs font-bold uppercase tracking-wider text-emerald-400 flex items-center gap-1.5">
            <span>⚡ 5-Minute Live Teacher Demo Script</span>
          </span>
          <p class="text-xs text-emerald-200 leading-relaxed font-mono">${m.teacherNotes.liveDemo}</p>
        </div>
      ` : ''}

      <!-- Whiteboard Drawing Guide -->
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-5 space-y-3">
        <span class="text-xs font-bold uppercase tracking-wider text-cyan-400 block">
          ✏️ What to Draw on the Whiteboard in Class
        </span>
        <pre class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-emerald-400 overflow-x-auto leading-relaxed">${m.teacherNotes.whiteboard}</pre>
      </div>

      <!-- Top Student Traps -->
      <div class="bg-rose-950/20 border border-rose-500/30 rounded-xl p-5 space-y-3">
        <span class="text-xs font-bold uppercase tracking-wider text-rose-400 block">
          ⚠️ Top Student Pitfalls & Misconceptions to Preempt
        </span>
        <ul class="space-y-2 text-xs text-rose-200 leading-relaxed list-disc list-inside">
          ${m.teacherNotes.traps.map(t => `<li>${t}</li>`).join('')}
        </ul>
      </div>

      <!-- Top Trainee FAQs & Responses -->
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-5 space-y-4">
        <span class="text-xs font-bold uppercase tracking-wider text-indigo-400 block">
          ❓ Top Trainee Questions & Authoritative Teacher Responses
        </span>
        <div class="space-y-3">
          ${m.teacherNotes.faqs.map(faq => `
            <div class="p-3.5 bg-zinc-950 border border-zinc-800 rounded-lg space-y-1.5">
              <p class="text-xs font-bold text-zinc-200">Q: "${faq.q}"</p>
              <p class="text-xs text-emerald-300 leading-relaxed"><strong>Teacher Response:</strong> ${faq.a}</p>
            </div>
          `).join('')}
        </div>
      </div>
    </div>
  `;
}

// 3. SLIDES TAB
function renderSlidesTab(m, content) {
  const currentSlide = m.slides[currentSlideIdx] || m.slides[0];
  content.innerHTML = `
    <div class="space-y-6">
      <div class="flex items-center justify-between">
        <div>
          <h3 class="text-base font-bold text-white">Classroom Slide Deck</h3>
          <p class="text-xs text-zinc-400">Projectable slide mode for presenting to the 25 trainees</p>
        </div>
        <button onclick="launchProjectorMode()" class="px-3 py-1.5 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-xs font-semibold text-white flex items-center space-x-1.5 shadow-lg shadow-indigo-500/20">
          <span>📽️ Enter Full-Screen Projector</span>
        </button>
      </div>

      <!-- Interactive Slide Card -->
      <div class="bg-zinc-900 border border-zinc-700 rounded-2xl p-6 shadow-2xl space-y-5">
        <div class="flex justify-between items-center border-b border-zinc-800 pb-3">
          <span class="text-xs font-mono text-cyan-400 font-bold">SLIDE ${currentSlideIdx + 1} OF ${m.slides.length}</span>
          <span class="text-xs text-zinc-400">${m.title}</span>
        </div>

        <h2 class="text-xl font-bold text-white">${currentSlide.title}</h2>

        <ul class="space-y-2 text-sm text-zinc-300 list-disc list-inside leading-relaxed">
          ${currentSlide.bullets.map(b => `<li>${b}</li>`).join('')}
        </ul>

        ${currentSlide.codeOrDiagram ? `
          <pre class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed">${currentSlide.codeOrDiagram}</pre>
        ` : ''}

        <!-- Secret Speaker Notes for Teacher -->
        <div class="p-4 bg-amber-950/20 border border-amber-500/30 rounded-xl text-xs space-y-1">
          <span class="font-bold text-amber-400 block uppercase tracking-wider">Teacher's Private Speaker Notes:</span>
          <p class="text-amber-200 leading-relaxed font-mono">${currentSlide.speakerNotes}</p>
        </div>

        <!-- Navigation buttons -->
        <div class="flex items-center justify-between pt-2 border-t border-zinc-800">
          <button onclick="prevSlide()" class="px-3 py-1.5 rounded bg-zinc-800 hover:bg-zinc-700 text-xs font-medium text-zinc-200">
            ← Previous Slide
          </button>
          <span class="text-xs font-mono text-zinc-500">${currentSlideIdx + 1} / ${m.slides.length}</span>
          <button onclick="nextSlide()" class="px-3 py-1.5 rounded bg-cyan-600 hover:bg-cyan-500 text-xs font-medium text-white">
            Next Slide →
          </button>
        </div>
      </div>
    </div>
  `;
}

// 5. LAB & TROUBLESHOOTING TAB
function renderLabTab(m, content) {
  content.innerHTML = `
    <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
      <div class="flex items-center justify-between border-b border-zinc-800 pb-3">
        <div>
          <h3 class="text-base font-bold text-white">${m.lab.title}</h3>
          <p class="text-xs text-zinc-400 mt-1">${m.lab.overview}</p>
        </div>
        <div class="flex items-center gap-1.5 bg-zinc-950 p-1 rounded-lg border border-zinc-800 text-xs">
          <button id="mode-virtual" onclick="setLabMode('virtual')" class="px-2.5 py-1 rounded font-medium transition-all ${currentLabMode === 'virtual' ? 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/30' : 'text-zinc-400 hover:text-zinc-200'}">
            Option A: Docker
          </button>
          <button id="mode-physical" onclick="setLabMode('physical')" class="px-2.5 py-1 rounded font-medium transition-all ${currentLabMode === 'physical' ? 'bg-amber-500/20 text-amber-300 border border-amber-500/30' : 'text-zinc-400 hover:text-zinc-200'}">
            Option B: Physical Bench
          </button>
        </div>
      </div>

      <!-- Topology Diagram -->
      <div class="space-y-2">
        <span class="text-xs font-semibold uppercase text-zinc-400">Architectural Topology:</span>
        <pre class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed">${m.lab.topology}</pre>
      </div>

      <!-- Execution Steps -->
      <div class="space-y-3">
        <span class="text-xs font-semibold uppercase text-zinc-400">Step-by-Step Hands-on Instructions:</span>
        <ol class="space-y-2 text-xs text-zinc-300 list-decimal list-inside leading-relaxed bg-zinc-950/60 p-4 rounded-lg border border-zinc-800">
          ${(currentLabMode === 'virtual' ? m.lab.virtualSteps : m.lab.physicalSteps).map(step => `<li>${step}</li>`).join('')}
        </ol>
      </div>

      <!-- Quick Command Execution -->
      <div class="space-y-2">
        <div class="flex items-center justify-between">
          <span class="text-xs font-semibold uppercase text-zinc-400">Terminal Verification Command:</span>
          <button onclick="copyToClipboard('${m.lab.verifyCommand}')" class="text-xs text-cyan-400 hover:text-cyan-300 font-mono">
            Copy Command
          </button>
        </div>
        <pre class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-emerald-400 overflow-x-auto">$ ${m.lab.verifyCommand}</pre>
      </div>

      <!-- Emergency Classroom Troubleshooting Matrix -->
      <div class="space-y-3 pt-3">
        <div class="flex items-center justify-between">
          <span class="text-xs font-bold uppercase tracking-wider text-rose-400">
            🚨 Emergency Troubleshooting Matrix ("Teacher, It's Not Working!")
          </span>
          <button onclick="copyToClipboard('python3 labs/emergency_troubleshooter.py')" class="text-xs text-cyan-400 hover:text-cyan-300 font-mono">
            Run Auto-Troubleshooter Script
          </button>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-left text-xs border border-zinc-800 rounded-lg overflow-hidden">
            <thead class="bg-zinc-950 text-zinc-400 uppercase font-mono text-[10px]">
              <tr>
                <th class="p-2.5 border-b border-zinc-800">Symptom</th>
                <th class="p-2.5 border-b border-zinc-800">Root Cause</th>
                <th class="p-2.5 border-b border-zinc-800">Diagnostic Test</th>
                <th class="p-2.5 border-b border-zinc-800">Instructor 1-Line Fix Command</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-zinc-800 bg-zinc-900/60 font-mono">
              ${m.lab.emergencyTable.map(t => `
                <tr>
                  <td class="p-2.5 text-rose-300">${t.symptom}</td>
                  <td class="p-2.5 text-zinc-400">${t.cause}</td>
                  <td class="p-2.5 text-indigo-300">${t.diagnosis || 'Inspect logs'}</td>
                  <td class="p-2.5 text-emerald-400 bg-zinc-950/80 font-bold">${t.quickFixCmd}</td>
                </tr>
              `).join('')}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  `;
}

// 6. TEACHER QUALIFICATION EXAM TAB
function renderExamTab(m, content) {
  const isCertified = passedExams.has(m.id);
  content.innerHTML = `
    <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
      <div class="flex items-center justify-between border-b border-zinc-800 pb-3">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Teacher Certification Exam: Module ${m.id === 0 ? '0 (Primer)' : m.id}</span>
            ${isCertified ? '<span class="text-xs px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">CERTIFIED (PASS)</span>' : ''}
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Score &ge; 80% on scenario-based questions to validate pedagogical mastery before teaching this module.</p>
        </div>
      </div>

      <form id="exam-form-${m.id}" onsubmit="event.preventDefault(); submitExam(${m.id});" class="space-y-6">
        ${m.exam.map((q, qIdx) => `
          <div class="bg-zinc-950 border border-zinc-800 rounded-xl p-4 space-y-3" id="exam-card-${m.id}-${qIdx}">
            <span class="text-xs font-bold text-cyan-400 font-mono">Question ${qIdx + 1} of ${m.exam.length}:</span>
            <p class="text-sm font-medium text-zinc-200 leading-relaxed">${q.q}</p>

            <div class="space-y-2 pt-1">
              ${q.options.map((opt, optIdx) => `
                <label class="flex items-start space-x-3 p-2.5 rounded-lg border border-zinc-800/80 hover:bg-zinc-900 cursor-pointer transition-all text-xs text-zinc-300">
                  <input type="radio" name="q_${qIdx}" value="${optIdx}" class="mt-0.5 text-cyan-500 bg-zinc-900 border-zinc-700" required>
                  <span>${opt}</span>
                </label>
              `).join('')}}
            </div>

            <!-- Graded Explanation Box (Initially Hidden) -->
            <div id="exam-expl-${m.id}-${qIdx}" class="hidden p-3 rounded-lg text-xs leading-relaxed mt-2"></div>
          </div>
        `).join('')}

        <div class="flex items-center justify-between pt-4 border-t border-zinc-800">
          <div id="exam-score-banner-${m.id}" class="text-sm font-mono font-bold"></div>
          <button type="submit" class="px-5 py-2.5 rounded-lg bg-gradient-to-r from-amber-500 to-cyan-500 hover:from-amber-400 hover:to-cyan-400 text-zinc-950 font-bold text-xs shadow-lg transition-all">
            Submit Exam & Grade Answers
          </button>
        </div>
      </form>
    </div>
  `;
}

function submitExam(moduleId) {
  const m = MODULES_DATA.find(x => x.id === moduleId);
  let correctCount = 0;
  const form = document.getElementById(`exam-form-${moduleId}`);

  m.exam.forEach((q, qIdx) => {
    const selected = form.querySelector(`input[name="q_${qIdx}"]:checked`);
    const card = document.getElementById(`exam-card-${moduleId}-${qIdx}`);
    const explBox = document.getElementById(`exam-expl-${moduleId}-${qIdx}`);

    explBox.classList.remove('hidden');
    if (selected && parseInt(selected.value) === q.correctIndex) {
      correctCount++;
      card.className = "bg-zinc-950 border border-emerald-500/50 rounded-xl p-4 space-y-3";
      explBox.className = "p-3 rounded-lg text-xs leading-relaxed mt-2 bg-emerald-950/30 border border-emerald-500/30 text-emerald-200";
      explBox.innerHTML = `<strong>✓ Correct! Instructor Rationale:</strong> ${q.explanation}`;
    } else {
      card.className = "bg-zinc-950 border border-rose-500/50 rounded-xl p-4 space-y-3";
      explBox.className = "p-3 rounded-lg text-xs leading-relaxed mt-2 bg-rose-950/30 border border-rose-500/30 text-rose-200";
      explBox.innerHTML = `<strong>✗ Incorrect. Correct Option: "${q.options[q.correctIndex]}".</strong><br/><em>Rationale:</em> ${q.explanation}`;
    }
  });

  const pct = Math.round((correctCount / m.exam.length) * 100);
  const banner = document.getElementById(`exam-score-banner-${moduleId}`);

  if (pct >= 80) {
    passedExams.add(moduleId);
    banner.className = "text-sm font-mono font-bold text-emerald-400";
    banner.innerHTML = `🎉 PASSED: ${pct}% (${correctCount}/${m.exam.length}) - Module Certification Granted!`;
    copyToClipboard(`Certified: Module ${moduleId} passed with ${pct}%`);
  } else {
    banner.className = "text-sm font-mono font-bold text-rose-400";
    banner.innerHTML = `⚠️ SCORE: ${pct}% (${correctCount}/${m.exam.length}) - Review Master Lecture and Retake.`;
  }

  updateCertificationProgress();
  renderSidebar();
}

function updateCertificationProgress() {
  const count = passedExams.size;
  const total = MODULES_DATA.length;
  const pct = Math.round((count / total) * 100);

  const bar = document.getElementById('cohort-progress-bar');
  const txt = document.getElementById('cohort-progress-text');
  const badge = document.getElementById('badge-cert-status');

  if (bar) bar.style.width = pct + '%';
  if (txt) txt.innerText = `${count}/${total} Certified`;
  if (badge) {
    if (count >= 10) badge.innerText = "Level: Master Instructor (100%)";
    else if (count >= 7) badge.innerText = "Level: Senior Instructor";
    else if (count >= 3) badge.innerText = "Level: Certified Trainer";
    else if (count >= 1) badge.innerText = "Level: Associate Trainer";
    else badge.innerText = "Level: Candidate";
  }
}

// --- PROJECTOR SLIDE CONTROLS ---
function launchProjectorMode() {
  const modal = document.getElementById('projector-modal');
  if (!modal) return;
  modal.classList.remove('hidden');
  updateProjectorSlide();
}

function closeProjectorMode() {
  const modal = document.getElementById('projector-modal');
  if (modal) modal.classList.add('hidden');
}

function nextSlide() {
  const m = MODULES_DATA.find(x => x.id === currentModuleId);
  if (currentSlideIdx < m.slides.length - 1) {
    currentSlideIdx++;
    updateProjectorSlide();
    if (currentTab === 'slides') renderSlidesTab(m, document.getElementById('tab-content'));
  }
}

function prevSlide() {
  const m = MODULES_DATA.find(x => x.id === currentModuleId);
  if (currentSlideIdx > 0) {
    currentSlideIdx--;
    updateProjectorSlide();
    if (currentTab === 'slides') renderSlidesTab(m, document.getElementById('tab-content'));
  }
}

function toggleProjectorNotes() {
  const box = document.getElementById('proj-speaker-notes-box');
  if (box) box.classList.toggle('hidden');
}

function updateProjectorSlide() {
  const m = MODULES_DATA.find(x => x.id === currentModuleId);
  const slide = m.slides[currentSlideIdx] || m.slides[0];

  document.getElementById('proj-module-badge').innerText = `Module 0${m.id}`;
  document.getElementById('proj-module-title').innerText = m.title;
  document.getElementById('proj-slide-counter').innerText = `Slide ${currentSlideIdx + 1} of ${m.slides.length}`;

  const card = document.getElementById('proj-slide-card');
  card.innerHTML = `
    <h1 class="text-3xl font-extrabold text-white tracking-tight">${slide.title}</h1>
    <ul class="space-y-3 text-lg text-zinc-200 list-disc list-inside leading-relaxed">
      ${slide.bullets.map(b => `<li>${b}</li>`).join('')}
    </ul>
    ${slide.codeOrDiagram ? `
      <pre class="p-4 bg-zinc-950 border border-zinc-700 rounded-xl text-sm font-mono text-cyan-300 overflow-x-auto leading-relaxed">${slide.codeOrDiagram}</pre>
    ` : ''}
  `;

  document.getElementById('proj-speaker-notes-text').innerText = slide.speakerNotes;
}

// =========================================================================
// 4. SIMULATION RENDER DISPATCHER - ALL 10 MODULES IMPLEMENTED
// =========================================================================
function renderSimulationTab(m, container) {
  if (m.id === 0) {
    // Module 0 Simulator: Signal-to-Cloud Physical Bit Journey
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Signal-to-Cloud: The Physical Bit Journey Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 0 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Adjust temperature and ADC resolution. Observe continuous physics turn into discrete voltages, registers, bus frames, and cloud packets.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Physical Heat (&deg;C):</span>
              <span id="primer-val-temp" class="text-cyan-400 font-mono font-bold">65.0 &deg;C</span>
            </div>
            <input type="range" id="primer-temp" min="0" max="100" step="0.5" value="65" oninput="updatePrimerSim()" class="w-full sim-slider">
          </div>

          <div>
            <label class="text-xs text-zinc-400 block mb-1">ADC Resolution (Quantization):</label>
            <select id="primer-adc-bits" onchange="updatePrimerSim()" class="w-full bg-zinc-900 border border-zinc-700 rounded p-2 text-xs text-zinc-200">
              <option value="8">8-bit ADC (256 discrete steps)</option>
              <option value="10" selected>10-bit ADC (1,024 steps - Arduino)</option>
              <option value="12">12-bit ADC (4,096 steps - ESP32/STM32)</option>
              <option value="16">16-bit ADC (65,536 steps - Industrial)</option>
            </select>
          </div>

          <div>
            <label class="text-xs text-zinc-400 block mb-1">Local Serial Bus Protocol:</label>
            <select id="primer-bus" onchange="updatePrimerSim()" class="w-full bg-zinc-900 border border-zinc-700 rounded p-2 text-xs text-zinc-200">
              <option value="i2c" selected>I2C (2-Wire Chip-to-Chip ~10cm)</option>
              <option value="spi">SPI (4-Wire High Speed ~20cm)</option>
              <option value="rs485">RS-485 Modbus RTU (Differential ~1200m)</option>
            </select>
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <div class="p-3.5 bg-zinc-950 border border-zinc-800 rounded-lg space-y-1">
            <span class="text-[10px] uppercase font-bold text-indigo-400 block">Step 1: Analog Physics</span>
            <span id="primer-out-voltage" class="text-lg font-mono font-bold text-white">2.1250 V</span>
            <span class="text-[11px] text-zinc-400 block">Transducer Output (0.5V-3.0V)</span>
          </div>

          <div class="p-3.5 bg-zinc-950 border border-zinc-800 rounded-lg space-y-1">
            <span class="text-[10px] uppercase font-bold text-cyan-400 block">Step 2: Microcontroller ADC</span>
            <span id="primer-out-raw" class="text-lg font-mono font-bold text-cyan-300">0x0294 (660)</span>
            <span id="primer-out-err" class="text-[11px] text-amber-400 block">Error: &plusmn;0.019 &deg;C</span>
          </div>

          <div class="p-3.5 bg-zinc-950 border border-zinc-800 rounded-lg space-y-1">
            <span class="text-[10px] uppercase font-bold text-emerald-400 block">Step 3: Board Bus Frame</span>
            <span id="primer-out-busframe" class="text-xs font-mono font-bold text-emerald-300 block truncate">[0x48][0x00][0x02][0x94]</span>
            <span id="primer-out-busdetail" class="text-[11px] text-zinc-400 block">I2C Slave 0x48 + Reg 0x00</span>
          </div>

          <div class="p-3.5 bg-zinc-950 border border-purple-500/30 rounded-lg space-y-1">
            <span class="text-[10px] uppercase font-bold text-purple-400 block">Step 4: Cloud Wire Payload</span>
            <span id="primer-out-payload" class="text-lg font-mono font-bold text-purple-300">29 Bytes</span>
            <span class="text-[11px] text-zinc-400 block">MQTT Binary vs 208B HTTP</span>
          </div>
        </div>

        <div id="primer-narrative" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300 leading-relaxed"></div>
      </div>
    `;
    updatePrimerSim();
  } else if (m.id === 1) {
    // Module 1 Simulator: Fleet TCO & Cellular Bill Shock Calculator
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Fleet TCO & Cellular Bill Shock Calculator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 1 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Adjust fleet size, reporting interval, and payload size. Watch the 5-year CapEx/OpEx breakeven curve between Cellular and Private LoRaWAN.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Fleet Size (Devices):</span>
              <span id="tco-val-devices" class="text-cyan-400 font-mono font-bold">50,000</span>
            </div>
            <input type="range" id="tco-devices" min="1000" max="250000" step="5000" value="50000" oninput="updateTcoSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Uplink Interval (sec):</span>
              <span id="tco-val-interval" class="text-cyan-400 font-mono font-bold">60s</span>
            </div>
            <input type="range" id="tco-interval" min="5" max="300" step="5" value="60" oninput="updateTcoSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Payload Size (Bytes):</span>
              <span id="tco-val-bytes" class="text-cyan-400 font-mono font-bold">250 B</span>
            </div>
            <input type="range" id="tco-bytes" min="20" max="1000" step="10" value="250" oninput="updateTcoSim()" class="w-full sim-slider">
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
            <span class="text-[11px] text-zinc-500 uppercase block mb-1">Monthly Fleet Data Volume</span>
            <span id="tco-data-vol" class="text-xl font-bold font-mono text-white">504 GB</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-rose-500/20 rounded-lg">
            <span class="text-[11px] text-rose-400 uppercase block mb-1">5-Yr Cellular OpEx Bill</span>
            <span id="tco-cellular-cost" class="text-xl font-bold font-mono text-rose-400">$2,550,000</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-emerald-500/20 rounded-lg">
            <span class="text-[11px] text-emerald-400 uppercase block mb-1">5-Yr Private LoRaWAN CapEx+OpEx</span>
            <span id="tco-lora-cost" class="text-xl font-bold font-mono text-emerald-400">$61,250</span>
          </div>
        </div>

        <div id="tco-verdict" class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-xs text-zinc-300 font-mono"></div>
      </div>
    `;
    updateTcoSim();
  } else if (m.id === 2) {
    // Module 2 Simulator: Sensor Deadband Edge Filter & Spooling Buffer
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Sensor Deadband Filter & Spooling Buffer Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 2 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Adjust deadband threshold and sensor noise. Watch how edge filtering suppresses redundant steady-state telemetry while logging significant anomalies.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Deadband Threshold (Epsilon):</span>
              <span id="db-val-thresh" class="text-cyan-400 font-mono font-bold">&plusmn;1.0 &deg;C</span>
            </div>
            <input type="range" id="db-thresh" min="0.1" max="5.0" step="0.1" value="1.0" oninput="updateDeadbandSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Sensor Noise Amplitude:</span>
              <span id="db-val-noise" class="text-cyan-400 font-mono font-bold">&plusmn;0.4 &deg;C</span>
            </div>
            <input type="range" id="db-noise" min="0.0" max="2.0" step="0.1" value="0.4" oninput="updateDeadbandSim()" class="w-full sim-slider">
          </div>

          <div>
            <label class="text-xs text-zinc-400 block mb-1">Network WAN State:</label>
            <select id="db-wan-state" onchange="updateDeadbandSim()" class="w-full bg-zinc-900 border border-zinc-700 rounded p-2 text-xs text-zinc-200">
              <option value="online" selected>WAN Online (Live MQTT Ingress)</option>
              <option value="offline">WAN Offline (Spooling to SQLite Disk)</option>
            </select>
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
            <span class="text-[11px] text-zinc-500 uppercase block mb-1">Raw Sensor Samples (10 Hz)</span>
            <span class="text-xl font-bold font-mono text-white">100 Samples</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-emerald-500/20 rounded-lg">
            <span class="text-[11px] text-emerald-400 uppercase block mb-1">Published Packets</span>
            <span id="db-out-published" class="text-xl font-bold font-mono text-emerald-400">12 Packets</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-cyan-500/20 rounded-lg">
            <span class="text-[11px] text-cyan-400 uppercase block mb-1">Bandwidth Savings</span>
            <span id="db-out-savings" class="text-xl font-bold font-mono text-cyan-300">88.0%</span>
          </div>
        </div>

        <div id="db-verdict" class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg text-xs text-zinc-300 font-mono"></div>
      </div>
    `;
    updateDeadbandSim();
  } else if (m.id === 3) {
    // Module 3 Simulator: Payload Serialization Inspector (JSON vs CBOR vs Protobuf)
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Binary Serialization & Airtime Inspector</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 3 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Compare on-the-wire payload sizes, radio Time-on-Air (ToA), and cellular fleet costs between JSON, CBOR, and Protocol Buffers.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Fleet Size:</span>
              <span id="ser-val-devices" class="text-cyan-400 font-mono font-bold">50,000 Nodes</span>
            </div>
            <input type="range" id="ser-devices" min="5000" max="100000" step="5000" value="50000" oninput="updateSerSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Reporting Frequency:</span>
              <span id="ser-val-rate" class="text-cyan-400 font-mono font-bold">Every 60 Seconds</span>
            </div>
            <input type="range" id="ser-rate" min="10" max="300" step="10" value="60" oninput="updateSerSim()" class="w-full sim-slider">
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-rose-500/30 rounded-lg space-y-2">
            <span class="text-xs font-bold text-rose-400 uppercase block">1. JSON (Text ASCII)</span>
            <div class="text-2xl font-bold font-mono text-white">280 Bytes</div>
            <p class="text-[11px] text-zinc-400 font-mono">Repeats text keys on every message</p>
            <div id="ser-cost-json" class="text-sm font-mono text-rose-300 font-bold">$9,855,000 / yr</div>
          </div>

          <div class="p-4 bg-zinc-950 border border-amber-500/30 rounded-lg space-y-2">
            <span class="text-xs font-bold text-amber-400 uppercase block">2. CBOR (Binary JSON)</span>
            <div class="text-2xl font-bold font-mono text-amber-300">62 Bytes</div>
            <p class="text-[11px] text-zinc-400 font-mono">Binary type-tags without text encoding</p>
            <div id="ser-cost-cbor" class="text-sm font-mono text-amber-300 font-bold">$2,182,250 / yr</div>
          </div>

          <div class="p-4 bg-zinc-950 border border-emerald-500/30 rounded-lg space-y-2">
            <span class="text-xs font-bold text-emerald-400 uppercase block">3. Protobuf (Compiled Binary)</span>
            <div class="text-2xl font-bold font-mono text-emerald-300">28 Bytes</div>
            <p class="text-[11px] text-zinc-400 font-mono">Field tags + ZigZag integer varints</p>
            <div id="ser-cost-proto" class="text-sm font-mono text-emerald-300 font-bold">$985,500 / yr</div>
          </div>
        </div>

        <div id="ser-verdict" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300"></div>
      </div>
    `;
    updateSerSim();
  } else if (m.id === 4) {
    // Module 4 Simulator: Kafka Partition & Consumer Group Rebalancing Simulator
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Kafka Partition & Consumer Group Rebalancing Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 4 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Adjust message ingress rate, number of Kafka partitions, and active consumer worker pods. Observe consumer lag and system throughput headroom.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Ingress Rate (msgs/sec):</span>
              <span id="kafka-val-ingress" class="text-cyan-400 font-mono font-bold">20,000 msgs/s</span>
            </div>
            <input type="range" id="kafka-ingress" min="5000" max="100000" step="5000" value="20000" oninput="updateKafkaSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Topic Partitions:</span>
              <span id="kafka-val-parts" class="text-cyan-400 font-mono font-bold">8 Partitions</span>
            </div>
            <input type="range" id="kafka-parts" min="2" max="32" step="2" value="8" oninput="updateKafkaSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Active Consumer Pods:</span>
              <span id="kafka-val-pods" class="text-cyan-400 font-mono font-bold">8 Pods</span>
            </div>
            <input type="range" id="kafka-pods" min="1" max="32" step="1" value="8" oninput="updateKafkaSim()" class="w-full sim-slider">
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
            <span class="text-[11px] text-zinc-500 uppercase block mb-1">Total Processing Capacity</span>
            <span id="kafka-out-capacity" class="text-xl font-bold font-mono text-white">20,000 msgs/s</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-cyan-500/20 rounded-lg">
            <span class="text-[11px] text-cyan-400 uppercase block mb-1">Effective Parallel Workers</span>
            <span id="kafka-out-workers" class="text-xl font-bold font-mono text-cyan-300">8 Active (0 Idle)</span>
          </div>

          <div class="p-4 bg-zinc-950 border rounded-lg" id="kafka-lag-card">
            <span class="text-[11px] uppercase block mb-1 text-zinc-400">Consumer Lag Status</span>
            <span id="kafka-out-lag" class="text-xl font-bold font-mono text-emerald-400">STABLE (0 Lag)</span>
          </div>
        </div>

        <div id="kafka-verdict" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300"></div>
      </div>
    `;
    updateKafkaSim();
  } else if (m.id === 5) {
    // Module 5 Simulator: Predictive Maintenance Remaining Useful Life (RUL) & INT8 Quantization
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>TinyML INT8 Quantization & Bearing RUL Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 5 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Adjust industrial motor vibration and operating hours. Observe TinyML INT8 memory compaction and real-time Remaining Useful Life (RUL) estimation.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Measured Vibration RMS (mm/s):</span>
              <span id="rul-val-vib" class="text-cyan-400 font-mono font-bold">1.8 mm/s</span>
            </div>
            <input type="range" id="rul-vib" min="0.5" max="12.0" step="0.1" value="1.8" oninput="updateRulSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Accumulated Operating Hours:</span>
              <span id="rul-val-hours" class="text-cyan-400 font-mono font-bold">4,200 Hours</span>
            </div>
            <input type="range" id="rul-hours" min="100" max="25000" step="100" value="4200" oninput="updateRulSim()" class="w-full sim-slider">
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-indigo-500/30 rounded-lg">
            <span class="text-[11px] text-indigo-400 uppercase block mb-1">TinyML Model Memory (INT8)</span>
            <span class="text-xl font-bold font-mono text-indigo-300">1.05 MB (75% Saved)</span>
            <span class="text-[10px] text-zinc-500 block mt-1">Down from 4.2 MB in FP32</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-cyan-500/30 rounded-lg">
            <span class="text-[11px] text-cyan-400 uppercase block mb-1">ISO 10816 Severity Class</span>
            <span id="rul-out-class" class="text-xl font-bold font-mono text-emerald-400">Class A: Good</span>
            <span class="text-[10px] text-zinc-500 block mt-1">Normal continuous operation</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-amber-500/30 rounded-lg">
            <span class="text-[11px] text-amber-400 uppercase block mb-1">Estimated RUL</span>
            <span id="rul-out-rul" class="text-xl font-bold font-mono text-amber-300">12,400 Hours</span>
            <span class="text-[10px] text-zinc-500 block mt-1">Remaining Useful Life</span>
          </div>
        </div>

        <div id="rul-verdict" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300"></div>
      </div>
    `;
    updateRulSim();
  } else if (m.id === 6) {
    // Module 6 Simulator: Dual-Bank A/B Flash & Watchdog Rollback Simulator
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Dual-Bank A/B Flash & Watchdog Rollback Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 6 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Simulate an over-the-air firmware update. Test successful boot confirmation vs watchdog crash rollback.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div class="space-y-3">
            <label class="text-xs text-zinc-400 block font-semibold">Step 1: Firmware Image Integrity:</label>
            <div class="flex gap-2">
              <button onclick="setOtaTamper(false)" id="btn-ota-valid" class="px-3 py-1.5 rounded text-xs font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
                Valid ECDSA Signature
              </button>
              <button onclick="setOtaTamper(true)" id="btn-ota-tamper" class="px-3 py-1.5 rounded text-xs font-semibold text-zinc-400 hover:text-zinc-200">
                Tampered Binary (Corrupt Signature)
              </button>
            </div>
          </div>

          <div class="space-y-3">
            <label class="text-xs text-zinc-400 block font-semibold">Step 2: Trial Boot Action:</label>
            <div class="flex gap-2">
              <button onclick="triggerOtaUpdate(true)" class="px-3 py-1.5 rounded text-xs font-semibold bg-cyan-600 hover:bg-cyan-500 text-white">
                Simulate Healthy Update (boot_confirm)
              </button>
              <button onclick="triggerOtaUpdate(false)" class="px-3 py-1.5 rounded text-xs font-semibold bg-rose-600 hover:bg-rose-500 text-white">
                Simulate Panic / Watchdog Timeout
              </button>
            </div>
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div class="p-4 bg-zinc-950 border border-cyan-500/40 rounded-xl space-y-2" id="flash-bank-a">
            <div class="flex justify-between items-center">
              <span class="text-xs font-bold text-cyan-400 uppercase font-mono">FLASH BANK A (512 KB)</span>
              <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 font-bold" id="badge-bank-a">ACTIVE</span>
            </div>
            <p class="text-sm font-mono text-zinc-200" id="desc-bank-a">Firmware: v1.0.0-RELEASE (SHA-256 Validated)</p>
          </div>

          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-xl space-y-2" id="flash-bank-b">
            <div class="flex justify-between items-center">
              <span class="text-xs font-bold text-zinc-400 uppercase font-mono">FLASH BANK B (512 KB)</span>
              <span class="text-[10px] px-2 py-0.5 rounded bg-zinc-800 text-zinc-400" id="badge-bank-b">PASSIVE</span>
            </div>
            <p class="text-sm font-mono text-zinc-400" id="desc-bank-b">Firmware: Staging (Empty / Standby)</p>
          </div>
        </div>

        <div id="ota-log" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300 space-y-1">
          <div>[BOOTLOADER READY] Active partition is Bank A. Hardware watchdog enabled.</div>
        </div>
      </div>
    `;
  } else if (m.id === 7) {
    // Module 7 Simulator: Fleet Device Rollout Canary Deployment Simulator
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Fleet DevSecOps Canary Rollout Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 7 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Simulate rolling out an edge container update to a 10,000-device fleet across progressive canary waves.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <label class="text-xs text-zinc-400 block mb-1">Injected Failure Rate in New Image:</label>
            <select id="canary-fail-rate" class="w-full bg-zinc-900 border border-zinc-700 rounded p-2 text-xs text-zinc-200">
              <option value="0.0">0.0% (Clean Stable Release)</option>
              <option value="0.003">0.3% (Normal Transient Noise - Below Circuit Breaker)</option>
              <option value="0.08" selected>8.0% (Critical Bug - Trips Circuit Breaker!)</option>
            </select>
          </div>

          <div class="flex items-end">
            <button onclick="runCanarySimulation()" class="w-full py-2.5 rounded bg-gradient-to-r from-cyan-600 to-indigo-600 hover:from-cyan-500 hover:to-indigo-500 text-white font-bold text-xs shadow-lg">
              Launch Automated Canary Rollout
            </button>
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-4 gap-3">
          <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg" id="canary-wave-1">
            <span class="text-[10px] uppercase font-bold text-cyan-400 block">Wave 1: Canaries (1%)</span>
            <span class="text-base font-bold font-mono text-white">100 Devices</span>
            <span class="text-[11px] text-zinc-400 block" id="canary-status-1">Pending</span>
          </div>

          <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg" id="canary-wave-2">
            <span class="text-[10px] uppercase font-bold text-indigo-400 block">Wave 2: Pioneers (5%)</span>
            <span class="text-base font-bold font-mono text-white">500 Devices</span>
            <span class="text-[11px] text-zinc-400 block" id="canary-status-2">Pending</span>
          </div>

          <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg" id="canary-wave-3">
            <span class="text-[10px] uppercase font-bold text-purple-400 block">Wave 3: Cohort (25%)</span>
            <span class="text-base font-bold font-mono text-white">2,500 Devices</span>
            <span class="text-[11px] text-zinc-400 block" id="canary-status-3">Pending</span>
          </div>

          <div class="p-3 bg-zinc-950 border border-zinc-800 rounded-lg" id="canary-wave-4">
            <span class="text-[10px] uppercase font-bold text-emerald-400 block">Wave 4: Complete (69%)</span>
            <span class="text-base font-bold font-mono text-white">6,900 Devices</span>
            <span class="text-[11px] text-zinc-400 block" id="canary-status-4">Pending</span>
          </div>
        </div>

        <div id="canary-narrative" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300">
          Click 'Launch Automated Canary Rollout' to observe the progressive delivery pipeline.
        </div>
      </div>
    `;
  } else if (m.id === 8) {
    // Module 8 Simulator: Federated Learning Decentralized FedAvg Simulator
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Federated Learning Decentralized FedAvg Simulator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 8 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Simulate 5 distributed industrial plant nodes training locally on private data and uploading weight deltas to a central FedAvg aggregation engine.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Communication Rounds:</span>
              <span id="fl-val-rounds" class="text-cyan-400 font-mono font-bold">5 Rounds</span>
            </div>
            <input type="range" id="fl-rounds" min="1" max="10" step="1" value="5" oninput="updateFlSim()" class="w-full sim-slider">
          </div>

          <div class="flex items-end">
            <button onclick="runFlTraining()" class="w-full py-2.5 rounded bg-cyan-600 hover:bg-cyan-500 text-white font-bold text-xs shadow-lg">
              Execute FedAvg Aggregation Round
            </button>
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
            <span class="text-[11px] text-zinc-500 uppercase block mb-1">Global Model Loss</span>
            <span id="fl-out-loss" class="text-xl font-bold font-mono text-white">0.6842</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-emerald-500/20 rounded-lg">
            <span class="text-[11px] text-emerald-400 uppercase block mb-1">Global Classification Accuracy</span>
            <span id="fl-out-acc" class="text-xl font-bold font-mono text-emerald-400">76.4%</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-purple-500/20 rounded-lg">
            <span class="text-[11px] text-purple-400 uppercase block mb-1">Raw Private Data Kept at Edge</span>
            <span class="text-xl font-bold font-mono text-purple-300">100% (0 Bytes Leaked)</span>
          </div>
        </div>

        <div id="fl-narrative" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300"></div>
      </div>
    `;
    updateFlSim();
  } else if (m.id === 9) {
    // Module 9 Simulator: Battery Duty-Cycling & Energy Harvesting Calculator
    container.innerHTML = `
      <div class="bg-zinc-900/70 border border-zinc-800 rounded-xl p-6 space-y-6">
        <div>
          <h3 class="text-base font-bold text-white flex items-center gap-2">
            <span>Battery Duty-Cycling & Energy Harvesting Calculator</span>
            <span class="text-[10px] px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">Module 9 Sim</span>
          </h3>
          <p class="text-xs text-zinc-400 mt-1">Adjust active transmission time, deep sleep current, and solar energy harvesting. Compute total operational battery lifespan in years.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Active Tx Duration (ms):</span>
              <span id="pwr-val-tx" class="text-cyan-400 font-mono font-bold">100 ms</span>
            </div>
            <input type="range" id="pwr-tx" min="20" max="2000" step="20" value="100" oninput="updatePowerSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Deep Sleep Interval (sec):</span>
              <span id="pwr-val-sleep" class="text-cyan-400 font-mono font-bold">600s (10 min)</span>
            </div>
            <input type="range" id="pwr-sleep" min="10" max="3600" step="10" value="600" oninput="updatePowerSim()" class="w-full sim-slider">
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-zinc-400">Solar Harvesting (mW):</span>
              <span id="pwr-val-solar" class="text-cyan-400 font-mono font-bold">0.0 mW (None)</span>
            </div>
            <input type="range" id="pwr-solar" min="0" max="10" step="0.5" value="0" oninput="updatePowerSim()" class="w-full sim-slider">
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg">
            <span class="text-[11px] text-zinc-500 uppercase block mb-1">Average Current Draw</span>
            <span id="pwr-out-iavg" class="text-xl font-bold font-mono text-white">0.018 mA</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-cyan-500/20 rounded-lg">
            <span class="text-[11px] text-cyan-400 uppercase block mb-1">Duty Cycle (D)</span>
            <span id="pwr-out-duty" class="text-xl font-bold font-mono text-cyan-300">0.017%</span>
          </div>

          <div class="p-4 bg-zinc-950 border border-emerald-500/20 rounded-lg">
            <span class="text-[11px] text-emerald-400 uppercase block mb-1">Projected Battery Lifespan</span>
            <span id="pwr-out-life" class="text-xl font-bold font-mono text-emerald-400">12.8 Years</span>
          </div>
        </div>

        <div id="pwr-verdict" class="p-4 bg-zinc-950 border border-zinc-800 rounded-lg text-xs font-mono text-zinc-300"></div>
      </div>
    `;
    updatePowerSim();
  }
}

// -------------------------------------------------------------------------
// SIMULATION ENGINE LOGIC FUNCTIONS
// -------------------------------------------------------------------------

// Module 0: Primer Sim
function updatePrimerSim() {
  const temp = parseFloat(document.getElementById('primer-temp')?.value || 65);
  const bits = parseInt(document.getElementById('primer-adc-bits')?.value || 10);
  const bus = document.getElementById('primer-bus')?.value || 'i2c';

  const valTempEl = document.getElementById('primer-val-temp');
  if (valTempEl) valTempEl.innerText = temp.toFixed(1) + ' °C';

  const analogV = 0.5 + (temp / 100.0) * 2.5;
  const maxCounts = (1 << bits) - 1;
  const rawCount = Math.round((analogV / 3.3) * maxCounts);
  const measV = (rawCount / maxCounts) * 3.3;
  const reconTemp = ((measV - 0.5) / 2.5) * 100.0;
  const tempErr = Math.abs(temp - reconTemp);

  const voltEl = document.getElementById('primer-out-voltage');
  if (voltEl) voltEl.innerText = analogV.toFixed(4) + ' V';
  const rawEl = document.getElementById('primer-out-raw');
  if (rawEl) rawEl.innerText = `0x${rawCount.toString(16).toUpperCase().padStart(bits > 8 ? 4 : 2, '0')} (${rawCount})`;
  const errEl = document.getElementById('primer-out-err');
  if (errEl) errEl.innerText = `Quantization Err: ±${tempErr.toFixed(3)} °C`;

  const frameEl = document.getElementById('primer-out-busframe');
  const busDetailEl = document.getElementById('primer-out-busdetail');
  const hexVal = rawCount.toString(16).toUpperCase().padStart(4, '0');
  const hiByte = hexVal.substring(0, 2);
  const loByte = hexVal.substring(2, 4);

  if (frameEl && busDetailEl) {
    if (bus === 'i2c') {
      frameEl.innerText = `[0x48][0x00][0x${hiByte}][0x${loByte}]`;
      busDetailEl.innerText = `I2C Dev 0x48 + Reg 0x00 + 2 Data Bytes`;
    } else if (bus === 'spi') {
      frameEl.innerText = `[CS=0][0x01][0x${hiByte}][0x${loByte}][CS=1]`;
      busDetailEl.innerText = `SPI ChipSelect + OpCode 0x01 + 16-bit word`;
    } else if (bus === 'rs485') {
      frameEl.innerText = `[0x01][0x03][0x02][0x${hiByte}][0x${loByte}][CRC16]`;
      busDetailEl.innerText = `Modbus RTU: Slave 1 + Read 3 + 2B + CRC`;
    }
  }

  const narrative = document.getElementById('primer-narrative');
  if (narrative) {
    narrative.innerHTML = `
      <strong>Classroom Insight for Trainees:</strong><br/>
      • At <strong>${temp.toFixed(1)}°C</strong>, the sensor outputs an analog continuous voltage of <strong>${analogV.toFixed(4)}V</strong>.<br/>
      • Your <strong>${bits}-bit ADC</strong> divides the 3.3V range into <strong>${maxCounts.toLocaleString()} discrete steps</strong>, resulting in a step resolution of <strong>${((3.3 / maxCounts)*1000).toFixed(2)} mV/step</strong>.<br/>
      • Notice how an 8-bit ADC produces noticeable quantization error (&plusmn;0.23°C), while a 12-bit ADC provides high precision (&plusmn;0.016°C).<br/>
      • When transmitting this reading, standard HTTP JSON sends <strong>208 bytes</strong> of verbose ASCII headers, whereas IoT Binary MQTT sends only <strong>29 bytes</strong> on the wire—cutting cellular data consumption by <strong>86%</strong>!
    `;
  }
}

// Module 1: Fleet TCO Sim
function updateTcoSim() {
  const devices = parseInt(document.getElementById('tco-devices')?.value || 50000);
  const interval = parseInt(document.getElementById('tco-interval')?.value || 60);
  const bytes = parseInt(document.getElementById('tco-bytes')?.value || 250);

  const devEl = document.getElementById('tco-val-devices');
  if (devEl) devEl.innerText = devices.toLocaleString();
  const intEl = document.getElementById('tco-val-interval');
  if (intEl) intEl.innerText = interval + 's';
  const byteEl = document.getElementById('tco-val-bytes');
  if (byteEl) byteEl.innerText = bytes + ' B';

  const dailyMsgs = 86400 / interval;
  const monthlyMb = (devices * dailyMsgs * bytes * 30) / (1024 * 1024);
  const monthlyGb = monthlyMb / 1024;
  
  const cellularCost5Yr = devices * 0.85 * 60;
  const gatewaysNeeded = Math.ceil(devices / 2000);
  const loraCost5Yr = (gatewaysNeeded * 1200) + (gatewaysNeeded * 50 * 5);

  const volEl = document.getElementById('tco-data-vol');
  if (volEl) volEl.innerText = Math.round(monthlyGb).toLocaleString() + ' GB';
  const cellEl = document.getElementById('tco-cellular-cost');
  if (cellEl) cellEl.innerText = '$' + Math.round(cellularCost5Yr).toLocaleString();
  const loraEl = document.getElementById('tco-lora-cost');
  if (loraEl) loraEl.innerText = '$' + Math.round(loraCost5Yr).toLocaleString();

  const savings = cellularCost5Yr - loraCost5Yr;
  const verdict = document.getElementById('tco-verdict');
  if (verdict) {
    verdict.innerHTML = `
      <strong>Instructor Takeaway:</strong> For a fleet of ${devices.toLocaleString()} devices at ${interval}s reporting, 
      deploying a private LoRaWAN network saves <strong>$${Math.round(savings).toLocaleString()}</strong> over 5 years compared to public cellular SIMs.
    `;
  }
}

// Module 2: Deadband Sim
function updateDeadbandSim() {
  const thresh = parseFloat(document.getElementById('db-thresh')?.value || 1.0);
  const noise = parseFloat(document.getElementById('db-noise')?.value || 0.4);
  const wanState = document.getElementById('db-wan-state')?.value || 'online';

  const threshEl = document.getElementById('db-val-thresh');
  if (threshEl) threshEl.innerText = `±${thresh.toFixed(1)} °C`;
  const noiseEl = document.getElementById('db-val-noise');
  if (noiseEl) noiseEl.innerText = `±${noise.toFixed(1)} °C`;

  // Simulate 100 samples with noise around steady state
  let published = 0;
  let lastVal = 65.0;
  for (let i = 0; i < 100; i++) {
    const rawVal = 65.0 + (Math.random() - 0.5) * noise * 2;
    if (Math.abs(rawVal - lastVal) >= thresh || i % 25 === 0) {
      published++;
      lastVal = rawVal;
    }
  }

  const pubEl = document.getElementById('db-out-published');
  if (pubEl) pubEl.innerText = `${published} Packets`;
  const savEl = document.getElementById('db-out-savings');
  const savingsPct = ((100 - published) / 100) * 100;
  if (savEl) savEl.innerText = `${savingsPct.toFixed(1)}%`;

  const verdictEl = document.getElementById('db-verdict');
  if (verdictEl) {
    if (wanState === 'online') {
      verdictEl.innerHTML = `
        <strong>Gateway Status: ONLINE</strong><br/>
        • Raw sampling at 10 Hz produced 100 readings.<br/>
        • Deadband filter suppressed <strong>${100 - published} identical readings</strong>, cutting cellular traffic by <strong>${savingsPct.toFixed(1)}%</strong>.<br/>
        • Heartbeat timer ensured sensor vitality every 25 samples.
      `;
    } else {
      verdictEl.innerHTML = `
        <strong class="text-amber-400">Gateway Status: OFFLINE (Store-and-Forward Active)</strong><br/>
        • Network drop detected. <strong>${published} filtered readings</strong> successfully spooled to local SQLite WAL disk buffer.<br/>
        • Flash writes committed with zero locks. Zero data loss during network outage!
      `;
    }
  }
}

// Module 3: Serialization Sim
function updateSerSim() {
  const devices = parseInt(document.getElementById('ser-devices')?.value || 50000);
  const rate = parseInt(document.getElementById('ser-rate')?.value || 60);

  const devEl = document.getElementById('ser-val-devices');
  if (devEl) devEl.innerText = `${devices.toLocaleString()} Nodes`;
  const rateEl = document.getElementById('ser-val-rate');
  if (rateEl) rateEl.innerText = `Every ${rate} Seconds`;

  const msgsPerYear = (86400 / rate) * 365 * devices;
  const costPerMb = 1.25 / (1024 * 1024); // $1.25 per MB

  const costJson = Math.round(msgsPerYear * 280 * costPerMb);
  const costCbor = Math.round(msgsPerYear * 62 * costPerMb);
  const costProto = Math.round(msgsPerYear * 28 * costPerMb);

  const jsonEl = document.getElementById('ser-cost-json');
  if (jsonEl) jsonEl.innerText = `$${costJson.toLocaleString()} / yr`;
  const cborEl = document.getElementById('ser-cost-cbor');
  if (cborEl) cborEl.innerText = `$${costCbor.toLocaleString()} / yr`;
  const protoEl = document.getElementById('ser-cost-proto');
  if (protoEl) protoEl.innerText = `$${costProto.toLocaleString()} / yr`;

  const verdict = document.getElementById('ser-verdict');
  if (verdict) {
    verdict.innerHTML = `
      <strong>Pedagogical Analysis for Fleet Architects:</strong><br/>
      • Transmitting JSON strings over cellular costs an astounding <strong>$${costJson.toLocaleString()}</strong> per year.<br/>
      • Compiling into Protocol Buffers binary slashes the bill down to <strong>$${costProto.toLocaleString()}</strong> per year.<br/>
      • Net corporate savings: <strong>$${(costJson - costProto).toLocaleString()} annually</strong>—paying for the entire engineering team!
    `;
  }
}

// Module 4: Kafka Sim
function updateKafkaSim() {
  const ingress = parseInt(document.getElementById('kafka-ingress')?.value || 20000);
  const parts = parseInt(document.getElementById('kafka-parts')?.value || 8);
  const pods = parseInt(document.getElementById('kafka-pods')?.value || 8);

  const ingEl = document.getElementById('kafka-val-ingress');
  if (ingEl) ingEl.innerText = `${ingress.toLocaleString()} msgs/s`;
  const partEl = document.getElementById('kafka-val-parts');
  if (partEl) partEl.innerText = `${parts} Partitions`;
  const podEl = document.getElementById('kafka-val-pods');
  if (podEl) podEl.innerText = `${pods} Pods`;

  const workerCapacity = 2500; // 2,500 msgs/sec per worker pod
  const effectiveWorkers = Math.min(parts, pods);
  const idlePods = Math.max(0, pods - parts);
  const totalCapacity = effectiveWorkers * workerCapacity;

  const capEl = document.getElementById('kafka-out-capacity');
  if (capEl) capEl.innerText = `${totalCapacity.toLocaleString()} msgs/s`;

  const workEl = document.getElementById('kafka-out-workers');
  if (workEl) workEl.innerText = `${effectiveWorkers} Active (${idlePods} Idle)`;

  const lagEl = document.getElementById('kafka-out-lag');
  const lagCard = document.getElementById('kafka-lag-card');
  const verdict = document.getElementById('kafka-verdict');

  if (totalCapacity >= ingress) {
    const headroom = Math.round(((totalCapacity - ingress) / totalCapacity) * 100);
    if (lagEl) {
      lagEl.className = "text-xl font-bold font-mono text-emerald-400";
      lagEl.innerText = `STABLE (${headroom}% Headroom)`;
    }
    if (lagCard) lagCard.className = "p-4 bg-zinc-950 border border-emerald-500/30 rounded-lg";
    if (verdict) {
      verdict.innerHTML = `
        <strong>Cluster Health: OPTIMAL</strong><br/>
        • Ingress of ${ingress.toLocaleString()} msgs/sec is fully handled by ${effectiveWorkers} active consumer workers.<br/>
        ${idlePods > 0 ? `• <span class="text-amber-400">Warning:</span> You deployed ${pods} pods for ${parts} partitions. ${idlePods} pod(s) sit idle because a Kafka partition cannot be split across consumers in the same group.` : '• All consumer pods are assigned 1 partition with zero idle waste.'}
      `;
    }
  } else {
    const lagRate = ingress - totalCapacity;
    if (lagEl) {
      lagEl.className = "text-xl font-bold font-mono text-rose-400";
      lagEl.innerText = `FALLING BEHIND (+${lagRate.toLocaleString()}/s)`;
    }
    if (lagCard) lagCard.className = "p-4 bg-zinc-950 border border-rose-500/30 rounded-lg";
    if (verdict) {
      verdict.innerHTML = `
        <strong class="text-rose-400">Cluster Alert: CRITICAL CONSUMER LAG DETECTED</strong><br/>
        • Workers can only process ${totalCapacity.toLocaleString()} msgs/sec, but ingress is ${ingress.toLocaleString()} msgs/sec.<br/>
        • Lag is accumulating at <strong>+${lagRate.toLocaleString()} records every second</strong>!<br/>
        • Solution: Increase partitions to at least ${Math.ceil(ingress / workerCapacity)} and scale consumer pods to match.
      `;
    }
  }
}

// Module 5: RUL Sim
function updateRulSim() {
  const vib = parseFloat(document.getElementById('rul-vib')?.value || 1.8);
  const hours = parseInt(document.getElementById('rul-hours')?.value || 4200);

  const vibEl = document.getElementById('rul-val-vib');
  if (vibEl) vibEl.innerText = `${vib.toFixed(1)} mm/s`;
  const hoursEl = document.getElementById('rul-val-hours');
  if (hoursEl) hoursEl.innerText = `${hours.toLocaleString()} Hours`;

  let isoClass = "Class A: Good";
  let isoColor = "text-emerald-400";
  let rulHours = Math.max(0, Math.round(20000 - (hours * 0.8) - (vib * 1200)));

  if (vib > 7.1) {
    isoClass = "Class D: Unacceptable (DANGER)";
    isoColor = "text-rose-500";
    rulHours = Math.min(rulHours, 48);
  } else if (vib > 4.5) {
    isoClass = "Class C: Unsatisfactory (Alert)";
    isoColor = "text-amber-400";
    rulHours = Math.min(rulHours, 500);
  } else if (vib > 2.8) {
    isoClass = "Class B: Acceptable (Wear)";
    isoColor = "text-cyan-300";
  }

  const classEl = document.getElementById('rul-out-class');
  if (classEl) {
    classEl.className = `text-xl font-bold font-mono ${isoColor}`;
    classEl.innerText = isoClass;
  }
  const rulEl = document.getElementById('rul-out-rul');
  if (rulEl) {
    rulEl.className = `text-xl font-bold font-mono ${isoColor}`;
    rulEl.innerText = `${rulHours.toLocaleString()} Hours`;
  }

  const verdict = document.getElementById('rul-verdict');
  if (verdict) {
    verdict.innerHTML = `
      <strong>ISO 10816 Predictive Diagnostics:</strong><br/>
      • At <strong>${vib.toFixed(1)} mm/s RMS vibration</strong>, the motor is operating in <strong>${isoClass}</strong>.<br/>
      • The TinyML autoencoder predicts <strong>${rulHours.toLocaleString()} operational hours</strong> remaining before catastrophic bearing seizure.<br/>
      • Running inference locally via INT8 quantization avoids uploading raw 12.8 kHz accelerometer streams, saving $4,000/month in satellite bandwidth.
    `;
  }
}

// Module 6: OTA Simulator State
let isOtaTampered = false;
function setOtaTamper(val) {
  isOtaTampered = val;
  const btnV = document.getElementById('btn-ota-valid');
  const btnT = document.getElementById('btn-ota-tamper');
  if (btnV && btnT) {
    if (val) {
      btnT.className = "px-3 py-1.5 rounded text-xs font-semibold bg-rose-500/20 text-rose-300 border border-rose-500/30";
      btnV.className = "px-3 py-1.5 rounded text-xs font-semibold text-zinc-400 hover:text-zinc-200";
    } else {
      btnV.className = "px-3 py-1.5 rounded text-xs font-semibold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30";
      btnT.className = "px-3 py-1.5 rounded text-xs font-semibold text-zinc-400 hover:text-zinc-200";
    }
  }
}

function triggerOtaUpdate(shouldConfirm) {
  const log = document.getElementById('ota-log');
  const badgeA = document.getElementById('badge-bank-a');
  const badgeB = document.getElementById('badge-bank-b');
  const bankACard = document.getElementById('flash-bank-a');
  const bankBCard = document.getElementById('flash-bank-b');

  if (isOtaTampered) {
    if (log) {
      log.innerHTML = `
        <div class="text-cyan-400">[OTA RECV] Downloaded 512 KB firmware bundle to Bank B.</div>
        <div class="text-amber-400">[BOOTLOADER] Verifying ECDSA NIST P-256 digital signature...</div>
        <div class="text-rose-400 font-bold">[SECURITY FAULT] Signature verification FAILED! Hash mismatch (Avalanche effect).</div>
        <div class="text-rose-300">[REJECTED] Erasing corrupted Bank B staging area. Boot pointer remains firmly on Bank A!</div>
      `;
    }
    return;
  }

  if (shouldConfirm) {
    if (badgeA && badgeB && bankACard && bankBCard) {
      badgeA.className = "text-[10px] px-2 py-0.5 rounded bg-zinc-800 text-zinc-400";
      badgeA.innerText = "PASSIVE";
      bankACard.className = "p-4 bg-zinc-950 border border-zinc-800 rounded-xl space-y-2";

      badgeB.className = "text-[10px] px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 font-bold";
      badgeB.innerText = "ACTIVE (v2.0.0)";
      bankBCard.className = "p-4 bg-zinc-950 border border-emerald-500/40 rounded-xl space-y-2";
    }

    if (log) {
      log.innerHTML = `
        <div class="text-cyan-400">[OTA RECV] Downloaded 512 KB firmware bundle to Bank B.</div>
        <div class="text-emerald-400">[BOOTLOADER] ECDSA signature VERIFIED via burned OTP eFuse public key.</div>
        <div class="text-cyan-300">[TRIAL BOOT] Swapped boot pointer to Bank B. Starting 60s Watchdog timer...</div>
        <div class="text-zinc-300">• Wi-Fi Connection Established (RSSI: -58 dBm)</div>
        <div class="text-zinc-300">• mTLS Handshake Completed with EMQX Broker (Port 8883)</div>
        <div class="text-emerald-300 font-bold">[SUCCESS] Application called boot_confirm()! Bank B marked permanent.</div>
      `;
    }
  } else {
    if (log) {
      log.innerHTML = `
        <div class="text-cyan-400">[OTA RECV] Downloaded 512 KB firmware bundle to Bank B.</div>
        <div class="text-emerald-400">[BOOTLOADER] ECDSA signature verified. Swapped boot pointer to Bank B.</div>
        <div class="text-amber-300">[TRIAL BOOT] Rebooted into Bank B. Watchdog counting down (60s)...</div>
        <div class="text-rose-400 font-bold">[PANIC] Kernel crash! Null pointer exception in Wi-Fi driver!</div>
        <div class="text-rose-300">• Firmware failed to call boot_confirm()</div>
        <div class="text-amber-400 font-bold">[HARDWARE WATCHDOG EXPIRED] Hardware reset triggered!</div>
        <div class="text-emerald-400 font-bold">[SAFE RECOVERY] Bootloader reverted boot pointer back to Bank A (v1.0.0)! Zero bricking.</div>
      `;
    }
  }
}

// Module 7: Canary Sim
function runCanarySimulation() {
  const failRate = parseFloat(document.getElementById('canary-fail-rate')?.value || 0.08);
  const narrative = document.getElementById('canary-narrative');

  const s1 = document.getElementById('canary-status-1');
  const s2 = document.getElementById('canary-status-2');
  const s3 = document.getElementById('canary-status-3');
  const s4 = document.getElementById('canary-status-4');

  if (s1) s1.innerText = "Deploying...";

  setTimeout(() => {
    if (failRate > 0.01) {
      if (s1) {
        s1.className = "text-[11px] text-rose-400 font-bold block";
        s1.innerText = `TRIPPED (${(failRate*100).toFixed(1)}% Errors)`;
      }
      if (s2) s2.innerText = "Aborted (Halted)";
      if (s3) s3.innerText = "Aborted (Halted)";
      if (s4) s4.innerText = "Aborted (Halted)";

      if (narrative) {
        narrative.innerHTML = `
          <strong class="text-rose-400">🚨 AUTOMATED CIRCUIT BREAKER TRIPPED IN WAVE 1!</strong><br/>
          • Prometheus detected error rate of <strong>${(failRate*100).toFixed(1)}%</strong> on 100 canary devices (exceeded 0.5% threshold).<br/>
          • ArgoCD immediately halted rollout. Waves 2, 3, and 4 were <strong>NEVER DEPLOYED</strong>.<br/>
          • Automated rollback executed: 100 canaries reverted to v2.0 in 45 seconds.<br/>
          • <strong>9,900 devices saved from disruption</strong> (99.0% blast radius reduction!).
        `;
      }
    } else {
      if (s1) { s1.className = "text-[11px] text-emerald-400 font-bold block"; s1.innerText = "Passed (100% OK)"; }
      if (s2) { s2.className = "text-[11px] text-emerald-400 font-bold block"; s2.innerText = "Passed (100% OK)"; }
      if (s3) { s3.className = "text-[11px] text-emerald-400 font-bold block"; s3.innerText = "Passed (100% OK)"; }
      if (s4) { s4.className = "text-[11px] text-emerald-400 font-bold block"; s4.innerText = "Passed (100% OK)"; }

      if (narrative) {
        narrative.innerHTML = `
          <strong class="text-emerald-400">🎉 SUCCESSFUL FLEET-WIDE CANARY ROLLOUT!</strong><br/>
          • Wave 1 (100 nodes), Wave 2 (500 nodes), Wave 3 (2,500 nodes), and Wave 4 (6,900 nodes) completed cleanly.<br/>
          • Total Fleet: 10,000 devices successfully running new container image with zero downtime.
        `;
      }
    }
  }, 600);
}

// Module 8: Federated Learning Sim
let flRound = 1;
function updateFlSim() {
  const r = parseInt(document.getElementById('fl-rounds')?.value || 5);
  const rEl = document.getElementById('fl-val-rounds');
  if (rEl) rEl.innerText = `${r} Rounds`;
}

function runFlTraining() {
  flRound++;
  const loss = Math.max(0.12, 0.6842 * Math.exp(-0.25 * flRound)).toFixed(4);
  const acc = Math.min(96.8, 76.4 + (flRound * 3.8)).toFixed(1);

  const lossEl = document.getElementById('fl-out-loss');
  if (lossEl) lossEl.innerText = loss;
  const accEl = document.getElementById('fl-out-acc');
  if (accEl) accEl.innerText = `${acc}%`;

  const narrative = document.getElementById('fl-narrative');
  if (narrative) {
    narrative.innerHTML = `
      <strong>Communication Round ${flRound} Completed:</strong><br/>
      • 5 Edge Plants (Berlin: 5k samples, Austin: 12k, Tokyo: 3k, Munich: 8k, London: 4k) trained locally for 2 epochs.<br/>
      • Uploaded 3 weight deltas per node to central parameter server.<br/>
      • FedAvg aggregated global weights: <strong>θ = ∑ (n_k / 32,000) × θ_k</strong>.<br/>
      • Global model loss converged from 0.6842 down to <strong>${loss}</strong> with accuracy reaching <strong>${acc}%</strong>.<br/>
      • 100% compliance with GDPR and industrial IP security.
    `;
  }
}

// Module 9: Power Sim
function updatePowerSim() {
  const txMs = parseInt(document.getElementById('pwr-tx')?.value || 100);
  const sleepSec = parseInt(document.getElementById('pwr-sleep')?.value || 600);
  const solarMw = parseFloat(document.getElementById('pwr-solar')?.value || 0);

  const txEl = document.getElementById('pwr-val-tx');
  if (txEl) txEl.innerText = `${txMs} ms`;
  const sleepEl = document.getElementById('pwr-val-sleep');
  if (sleepEl) sleepEl.innerText = `${sleepSec}s (${Math.round(sleepSec/60)} min)`;
  const solarEl = document.getElementById('pwr-val-solar');
  if (solarEl) solarEl.innerText = `${solarMw.toFixed(1)} mW`;

  const tActive = txMs / 1000.0;
  const tTotal = tActive + sleepSec;
  const duty = tActive / tTotal;

  const iActive = 80.0; // 80 mA active
  const iSleep = 0.005; // 5 µA sleep
  let iAvg = (iActive * duty) + (iSleep * (1.0 - duty));

  // Subtract solar harvesting
  const solarCurrentMa = (solarMw / 3.3); // P = V * I -> I = P / 3.3V
  iAvg = Math.max(0.0001, iAvg - (solarCurrentMa * 0.25)); // assume 6h sun/day

  const batteryCapMah = 2400 * 0.85; // 2040 mAh usable
  const hours = batteryCapMah / iAvg;
  const years = hours / 8760.0;

  const iavgEl = document.getElementById('pwr-out-iavg');
  if (iavgEl) iavgEl.innerText = `${iAvg.toFixed(3)} mA`;
  const dutyEl = document.getElementById('pwr-out-duty');
  if (dutyEl) dutyEl.innerText = `${(duty * 100).toFixed(3)}%`;
  const lifeEl = document.getElementById('pwr-out-life');
  if (lifeEl) {
    if (solarMw >= 2.0 && years > 20) {
      lifeEl.innerText = "PERPETUAL (∞)";
    } else {
      lifeEl.innerText = `${years.toFixed(1)} Years`;
    }
  }

  const verdict = document.getElementById('pwr-verdict');
  if (verdict) {
    verdict.innerHTML = `
      <strong>Power Architecture Assessment:</strong><br/>
      • Duty cycle of <strong>${(duty*100).toFixed(3)}%</strong> keeps average current down to <strong>${iAvg.toFixed(3)} mA</strong>.<br/>
      ${solarMw > 0 ? `• Solar harvesting provides <strong>+${solarMw.toFixed(1)} mW</strong>, replenishing supercapacitors during daylight.<br/>` : ''}
      • Expected field maintenance interval: <strong>${solarMw >= 2.0 && years > 20 ? 'Perpetual (Exceeds hardware silicon lifespan)' : `${years.toFixed(1)} years on a single Li-SOCl2 cell`}</strong>.
    `;
  }
}

// Utilities
function setLabMode(mode) {
  currentLabMode = mode;
  const m = MODULES_DATA.find(x => x.id === currentModuleId);
  renderLabTab(m, document.getElementById('tab-content'));
}

function copyToClipboard(text) {
  navigator.clipboard.writeText(text).then(() => {
    const toast = document.getElementById('toast');
    if (toast) {
      toast.classList.remove('opacity-0');
      setTimeout(() => toast.classList.add('opacity-0'), 2200);
    }
  });
}

window.addEventListener('DOMContentLoaded', initApp);
"""

# Assemble full app.js
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.js"), "w", encoding="utf-8") as f:
    f.write("// IoT Solutions Teacher Qualification & Mastery Academy Engine\n")
    f.write("// Complete 10-Module Zero-to-Expert Curriculum with Full Pedagogical Depth\n\n")
    f.write(f"const MODULES_DATA = {json.dumps(ALL_MODULES, indent=2)};\n\n")
    f.write(JS_ENGINE)

print("Successfully generated expanded app.js with all 10 modules!")
