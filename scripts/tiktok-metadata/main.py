#!/usr/bin/env python3
"""
TikTok Metadata Extractor - Main Entry Point
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.tiktok_metadata_extractor import main

if __name__ == "__main__":
    main()
