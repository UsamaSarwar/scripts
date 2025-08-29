#!/usr/bin/env python3
"""
TikTok Batch Extractor - Entry Point
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Import and run the batch extractor
if __name__ == "__main__":
    from src.batch_extractor import main
    sys.exit(main())
