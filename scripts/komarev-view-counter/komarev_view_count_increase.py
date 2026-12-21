#!/usr/bin/env python3

"""
GitHub Profile View Counter Script
This script simulates GitHub's Camo service requests to increment the profile view counter.
Based on analysis of https://github.com/antonkomarev/github-profile-views-counter
"""

import requests
import random
import time
import threading
from concurrent.futures import ThreadPoolExecutor

# Configuration
BASE_URL = "https://komarev.com/ghpvc/?username=UsamaSarwar&label=Profile+views&color=9F7AEA&style=flat"
NUM_PINGS = 100000  # Safe limit: 100-1000 per session
DELAY_BETWEEN_REQUESTS = 0.01  # seconds - Respectful rate limiting
MAX_WORKERS = 20  # Safe limit: 5-20 concurrent threads

# GitHub Camo service headers - this is the key!
HEADERS = {
    'User-Agent': 'github-camo (https://github.com/atmos/camo)',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Accept-Encoding': 'gzip, deflate, br',
    'DNT': '1',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1',
}

def send_request(i):
    """Send a single request with GitHub Camo headers"""
    try:
        # Add random parameter to avoid caching
        rand = random.randint(1, 1000000)
        url = f"{BASE_URL}&_={rand}"
        
        response = requests.get(url, headers=HEADERS, timeout=10)
        print(f"✓ Ping {i} of {NUM_PINGS} completed. Status: {response.status_code}")
        
        if response.status_code != 200:
            print(f"  Warning: Non-200 status code for request {i}")
            
        return True
    except Exception as e:
        print(f"✗ Ping {i} failed: {str(e)}")
        return False

def main():
    print(f"🚀 Starting to ping GitHub profile view counter {NUM_PINGS} times...")
    print(f"📊 Using URL: {BASE_URL}")
    print(f"🤖 Simulating GitHub Camo service requests...")
    print(f"⚡ Using {MAX_WORKERS} concurrent workers")
    print("=" * 60)
    
    successful_requests = 0
    failed_requests = 0
    
    # Use ThreadPoolExecutor for concurrent requests
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        # Submit all requests
        futures = [executor.submit(send_request, i) for i in range(1, NUM_PINGS + 1)]
        
        # Process results
        for future in futures:
            try:
                if future.result():
                    successful_requests += 1
                else:
                    failed_requests += 1
            except Exception as e:
                print(f"✗ Request failed with exception: {e}")
                failed_requests += 1
            
            # Small delay between processing results
            time.sleep(DELAY_BETWEEN_REQUESTS)
    
    print("=" * 60)
    print(f"🎉 Script finished!")
    print(f"✅ Successful requests: {successful_requests}")
    print(f"❌ Failed requests: {failed_requests}")
    print(f"📈 Your GitHub profile view counter should now be incremented by ~{successful_requests} views")
    print("=" * 60)

if __name__ == "__main__":
    main()
