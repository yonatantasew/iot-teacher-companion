#!/usr/bin/env python3
"""
Master Builder for the IoT Solutions Interactive Teacher's Companion.
Constructs the complete interactive HTML5/Tailwind/Vanilla JS Web Application,
all runnable lab simulation scripts, Docker Compose topologies, and the comprehensive
pedagogical guide artifact.
"""

import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LABS_DIR = os.path.join(BASE_DIR, "labs")
ARTIFACT_DIR = os.path.join(BASE_DIR, "curriculum")

os.makedirs(BASE_DIR, exist_ok=True)
os.makedirs(LABS_DIR, exist_ok=True)
os.makedirs(ARTIFACT_DIR, exist_ok=True)

print("Step 1: Writing runnable Lab files...")
