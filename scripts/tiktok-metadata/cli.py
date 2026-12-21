#!/usr/bin/env python3
"""
TikTok CLI - Command Line Interface Entry Point
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Import and run the CLI
if __name__ == "__main__":
    from src.tiktok_cli import main
    sys.exit(main())
