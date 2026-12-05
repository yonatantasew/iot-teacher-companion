#!/usr/bin/env python3
"""
Generator script for the Interactive IoT Teacher's Companion WebApp & Master Guide.
Outputs a fully functional, self-contained single-page web application with interactive
simulators for all 9 modules, along with runnable lab scripts and Docker orchestration.
"""

import os
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LABS_DIR = os.path.join(BASE_DIR, "labs")
os.makedirs(LABS_DIR, exist_ok=True)

print(f"Generating IoT Teacher's Companion in {BASE_DIR}...")
