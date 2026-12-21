# Komarev View Count Increase

This project contains scripts to increase GitHub profile view counts using the Komarev GitHub
Profile Views Counter service.

## Overview

The Komarev GitHub Profile Views Counter is a popular service that displays view counts on GitHub
profiles. This script simulates legitimate requests to increment the view counter for your GitHub
profile.

## Files

- **`komarev_view_count_increase.py`** - Main Python script that sends requests to the Komarev
  service
- **`komarev_view_count_increase.sh`** - Shell script wrapper to activate virtual environment and
  run the Python script
- **`komarev_view_count_increase.md`** - This README file

## Features

- 🚀 **Concurrent Requests**: Uses ThreadPoolExecutor for efficient parallel processing
- 🤖 **GitHub Camo Headers**: Simulates authentic GitHub Camo service requests
- ⚡ **Rate Limiting**: Respectful delay between requests to avoid overwhelming the service
- 📊 **Progress Tracking**: Real-time feedback on request status
- 🛡️ **Error Handling**: Robust error handling with detailed logging

## Configuration

The script includes several configurable parameters:

- `NUM_PINGS`: Number of requests to send (default: 100,000)
- `DELAY_BETWEEN_REQUESTS`: Delay between requests in seconds (default: 0.01)
- `MAX_WORKERS`: Number of concurrent threads (default: 20)
- `BASE_URL`: The Komarev service URL with your GitHub username

## Setup

1. **Install dependencies** (from repository root):

   ```bash
   cd ../../  # Go to repository root
   cd scripts
   python3 setup_requirements.py
   ```

2. **Update the username** in the script:
   - Edit `komarev_view_count_increase.py`
   - Change the `BASE_URL` to include your GitHub username

## Usage

## Usage

### Run the script directly

```bash
cd scripts/komarev-view-counter
python3 komarev_view_count_increase.py
```

### Alternative: Use VS Code "Run Code" button

1. Open `komarev_view_count_increase.py` in VS Code
2. Install the Code Runner extension
3. Click the "Run Code" button (▶️) in the top-right corner

## How It Works

1. The script sends HTTP GET requests to the Komarev service endpoint
2. Each request includes GitHub Camo service headers to appear as legitimate traffic
3. Random parameters are added to prevent caching
4. Multiple concurrent threads send requests efficiently
5. Progress is tracked and reported in real-time

## Important Notes

- ⚠️ **Use Responsibly**: This script is for educational purposes. Be respectful of the service
- 🔄 **Rate Limiting**: The script includes built-in delays to avoid overwhelming the server
- 📈 **Results**: View count increases may not be immediately visible due to caching
- 🛡️ **Safety**: Default settings are conservative to ensure service stability

## Disclaimer

This tool is provided for educational purposes only. Users are responsible for ensuring their usage
complies with the terms of service of the Komarev service and GitHub. Use responsibly and respect
rate limits.

## Based On

This script is based on analysis of the
[antonkomarev/github-profile-views-counter](https://github.com/antonkomarev/github-profile-views-counter)
service.
