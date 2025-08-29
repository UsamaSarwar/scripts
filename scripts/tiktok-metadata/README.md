# TikTok Metadata Extractor

A comprehensive Python toolkit to extract metadata from TikTok videos including views, likes,
comments, shares, author information, and more.

## Project Structure

```
tiktok-metadata/
├── 📁 src/                    # Source code
│   ├── tiktok_metadata_extractor.py  # Main extractor class
│   ├── tiktok_cli.py              # Command line interface
│   └── batch_extractor.py         # Batch processing
├── 📁 tests/                  # Test files
│   ├── test_extractor.py          # Simple integration test
│   └── test_unit.py               # Unit tests
├── 📁 examples/               # Example files and scripts
│   ├── sample_urls.txt            # Sample URLs for testing
│   ├── test_urls.txt              # More test URLs
│   └── run_examples.sh            # Example usage script
├── 📁 output/                 # Generated output files
│   └── (JSON metadata files)      # Extracted metadata
├── 📄 main.py                 # Interactive mode entry point
├── 📄 cli.py                  # CLI entry point
├── 📄 batch.py                # Batch processing entry point
├── 📄 requirements.txt        # Dependencies
└── 📄 README.md              # This file
```

## Features

- 📊 **Video Statistics**: Views, likes, comments, shares, downloads
- 👤 **Author Information**: Username, nickname, verification status, follower count, etc.
- 🎥 **Video Details**: Description, duration, creation date, resolution
- 🎵 **Music Information**: Track title, artist, original audio status
- 📈 **Engagement Rates**: Like rate, comment rate, share rate calculations
- 💾 **Export Options**: Save metadata to JSON file
- 🔄 **Multiple Extraction Methods**: SIGI_STATE, UNIVERSAL_DATA, regex fallbacks

## Installation

1. Install Python 3.6 or higher
2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Interactive Mode

```bash
python main.py
```

### Command Line Interface

```bash
# Basic usage
python cli.py https://www.tiktok.com/@username/video/1234567890

# Save to JSON file
python cli.py https://www.tiktok.com/@username/video/1234567890 --json

# Quiet mode (minimal output)
python cli.py https://www.tiktok.com/@username/video/1234567890 --quiet --json

# Custom JSON filename
python cli.py https://www.tiktok.com/@username/video/1234567890 --json --output my_video.json
```

### Batch Processing

```bash
# Process URLs from a text file (one URL per line)
python batch.py examples/sample_urls.txt output.json

# Process multiple URLs directly
python batch.py url1 url2 url3
```

### Testing

```bash
# Run unit tests
python -m pytest tests/

# Run simple integration test
python tests/test_extractor.py

# Run examples
cd examples && ./run_examples.sh
```

```bash
python test_extractor.py [url]
```

### Batch Processing

```bash
# Process URLs from a text file (one URL per line)
python batch_extractor.py urls.txt output.json

# Process multiple URLs directly
python batch_extractor.py url1 url2 url3
```

### Example Output

```
📊 TIKTOK VIDEO METADATA
================================================================================
🆔 Video ID: 7445336333809110280
🔗 URL: https://www.tiktok.com/@usamasarwarpro/video/7445336333809110280

📈 STATISTICS:
   👁️  Views: 1,234,567 (1.2M)
   ❤️  Likes: 123,456 (123.5K)
   💬 Comments: 12,345 (12.3K)
   🔄 Shares: 1,234 (1.2K)

📊 ENGAGEMENT RATES:
   ❤️  Like Rate: 10.00%
   💬 Comment Rate: 1.00%
   🔄 Share Rate: 0.10%

👤 AUTHOR:
   Username: @usamasarwarpro
   Nickname: Usama Sarwar
   Verified: ✅
   Followers: 100,000 (100.0K)
   Following: 500
   Total Likes: 1,000,000 (1.0M)
   Videos: 250
```

## Supported Data

The extractor can retrieve the following information:

### Video Statistics

- View count
- Like count
- Comment count
- Share count
- Download count (if available)

### Author Information

- Username (@handle)
- Display nickname
- Verification status
- Follower count
- Following count
- Total likes received
- Video count

### Video Details

- Video description/caption
- Duration (in seconds)
- Creation timestamp
- Video resolution (width x height)
- Video ratio

### Music Information

- Track title
- Artist/creator name
- Original audio indicator
- Music duration

### Calculated Metrics

- Like rate (likes/views %)
- Comment rate (comments/views %)
- Share rate (shares/views %)

## How It Works

The script uses multiple extraction methods for maximum reliability:

1. **SIGI_STATE Method**: Extracts data from TikTok's client-side state object
2. **UNIVERSAL_DATA Method**: Fallback to TikTok's rehydration data
3. **Regex Patterns**: Last resort extraction using pattern matching

## Output Formats

- **Console Display**: Formatted, human-readable output
- **JSON Export**: Complete metadata saved to timestamped file

## Legal Notice

This tool is for educational and research purposes only. Please respect TikTok's Terms of Service
and rate limiting. The script includes built-in delays and uses respectful scraping practices.

## Requirements

- Python 3.6+
- requests library
- Internet connection

## Troubleshooting

### Common Issues

1. **"Could not extract metadata"**

   - The video might be private or deleted
   - TikTok might have updated their page structure
   - Network connectivity issues

2. **"Request timed out"**

   - Check your internet connection
   - The TikTok servers might be slow
   - Try again after a few minutes

3. **Missing statistics**
   - Some videos might have limited public data
   - Private accounts may restrict metadata access

### Tips for Best Results

- Use public video URLs
- Ensure the video is not deleted or private
- Wait a few seconds between requests if running multiple extractions
- Check that the URL format is correct

## Example URLs

```
https://www.tiktok.com/@username/video/1234567890123456789
https://vm.tiktok.com/ZMxxxxxx/
https://www.tiktok.com/t/ZTxxxxxx/
```

## License

MIT License - See LICENSE file for details.
