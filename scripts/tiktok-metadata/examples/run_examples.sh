#!/bin/bash
# Example script to extract metadata from a single video

echo "🎯 TikTok Metadata Extractor - Example Usage"
echo "============================================="

# Set the video URL
VIDEO_URL="https://www.tiktok.com/@usamasarwarpro/video/7445336333809110280"

echo "📹 Extracting metadata from: $VIDEO_URL"
echo

# Method 1: Interactive mode
echo "1️⃣  Running interactive extractor..."
echo "$VIDEO_URL" | python ../main.py

echo
echo "2️⃣  Running CLI mode..."
python ../cli.py "$VIDEO_URL" --json

echo
echo "3️⃣  Running batch mode..."
python ../batch.py sample_urls.txt example_batch_output.json

echo "✅ Examples completed! Check the ../output/ folder for results."
