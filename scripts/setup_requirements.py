#!/usr/bin/env python3
"""
Setup Requirements Script
This script installs required Python packages for all scripts in this collection.
It handles different system configurations automatically.
"""

import subprocess
import sys
import os

def install_package(package_name):
    """Install a Python package with proper error handling."""
    print(f"📦 Installing {package_name}...")
    
    try:
        # Try pip3 first
        result = subprocess.run([sys.executable, '-m', 'pip', 'install', package_name], 
                              capture_output=True, text=True, check=True)
        print(f"✅ Successfully installed {package_name}")
        return True
    except subprocess.CalledProcessError:
        try:
            # Try with --user flag
            result = subprocess.run([sys.executable, '-m', 'pip', 'install', '--user', package_name], 
                                  capture_output=True, text=True, check=True)
            print(f"✅ Successfully installed {package_name} (user-level)")
            return True
        except subprocess.CalledProcessError:
            try:
                # Try with --break-system-packages for newer Python versions
                result = subprocess.run([sys.executable, '-m', 'pip', 'install', '--break-system-packages', package_name], 
                                      capture_output=True, text=True, check=True)
                print(f"✅ Successfully installed {package_name} (system-level)")
                return True
            except subprocess.CalledProcessError as e:
                print(f"❌ Failed to install {package_name}: {e}")
                return False

def check_package(package_name):
    """Check if a package is already installed."""
    try:
        __import__(package_name)
        print(f"✅ {package_name} is already installed")
        return True
    except ImportError:
        return False

def main():
    """Main setup function."""
    print("🚀 Setting up Python requirements for Scripts Collection")
    print("=" * 60)
    
    # List of required packages
    required_packages = [
        'requests'
    ]
    
    # Check Python version
    print(f"🐍 Python version: {sys.version}")
    print(f"📍 Python executable: {sys.executable}")
    print("-" * 60)
    
    # Install packages
    all_successful = True
    for package in required_packages:
        if not check_package(package):
            if not install_package(package):
                all_successful = False
    
    print("-" * 60)
    if all_successful:
        print("🎉 All requirements installed successfully!")
        print("✨ You can now run any script in this collection.")
    else:
        print("⚠️  Some packages failed to install.")
        print("💡 Try running this script with sudo or check your Python installation.")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
