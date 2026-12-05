#!/usr/bin/env python3
"""
Academy Portal Generator for IoT Teacher's Companion.
Restructures index.html and app.js into a comprehensive Teacher Qualification & Mastery Academy:
  - 6 Sub-Tabs per module:
      1. 📖 Master Lecture & Deep Study (Plain English -> Engineering Mechanics)
      2. 📝 Teacher's Margin Notes & ELI5 (Analogies, Whiteboard Diagrams, Student FAQs)
      3. 🖥️ Interactive Presentation Slides (Keyboard navigable slides with speaker notes)
      4. ⚡ "Brilliant-Style" Interactive Simulator
      5. 🛠️ Lab Blueprint & Emergency Troubleshooting Matrix ("What Can Go Wrong")
      6. 🎓 Teacher Qualification Exam (Interactive scenario questions with grading & rationales)
"""

import os
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INDEX_HTML = os.path.join(BASE_DIR, "index.html")
APP_JS = os.path.join(BASE_DIR, "app.js")

print("Building Teacher Qualification Academy Portal...")
