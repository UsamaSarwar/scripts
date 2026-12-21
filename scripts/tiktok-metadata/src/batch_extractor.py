#!/usr/bin/env python3
"""
TikTok Metadata Batch Extractor
Extract metadata from multiple TikTok videos from a file or list
"""

import sys
import json
import os
from datetime import datetime
from tiktok_metadata_extractor import TikTokMetadataExtractor

def process_urls_from_file(filename):
    """Process URLs from a text file (one URL per line)"""
    try:
        with open(filename, 'r') as f:
            urls = [line.strip() for line in f if line.strip() and 'tiktok.com' in line]
        return urls
    except FileNotFoundError:
        print(f"❌ File not found: {filename}")
        return []

def main():
    if len(sys.argv) < 2:
        print("Usage: python batch_extractor.py <urls_file.txt> [output_file.json]")
        print("       python batch_extractor.py url1 url2 url3...")
        return 1
    
    # Create output directory
    output_dir = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(output_dir, exist_ok=True)
    
    # Determine if first argument is a file or URL
    if sys.argv[1].endswith('.txt') or sys.argv[1].endswith('.csv'):
        urls = process_urls_from_file(sys.argv[1])
        if len(sys.argv) > 2:
            output_file = sys.argv[2]
            if not os.path.isabs(output_file):
                output_file = os.path.join(output_dir, output_file)
        else:
            output_file = os.path.join(output_dir, f"batch_metadata_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
    else:
        urls = sys.argv[1:]
        output_file = os.path.join(output_dir, f"batch_metadata_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
    
    if not urls:
        print("❌ No valid TikTok URLs found")
        return 1
    
    print(f"🚀 Processing {len(urls)} URLs...")
    print(f"📁 Output file: {output_file}")
    print("-" * 50)
    
    extractor = TikTokMetadataExtractor()
    results = []
    
    for i, url in enumerate(urls, 1):
        print(f"\n📹 [{i}/{len(urls)}] Processing: {url}")
        
        metadata = extractor.get_video_metadata(url)
        if metadata:
            results.append(metadata)
            views = metadata.get('views', 0)
            likes = metadata.get('likes', 0)
            author = metadata.get('author', {}).get('username', 'N/A')
            print(f"✅ Success: @{author} - {views:,} views, {likes:,} likes")
        else:
            print(f"❌ Failed to extract metadata")
            results.append({
                'url': url,
                'error': 'Failed to extract metadata',
                'extracted_at': datetime.now().isoformat()
            })
    
    # Save batch results
    batch_data = {
        'extracted_at': datetime.now().isoformat(),
        'total_urls': len(urls),
        'successful_extractions': len([r for r in results if 'error' not in r]),
        'failed_extractions': len([r for r in results if 'error' in r]),
        'results': results
    }
    
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(batch_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n📊 BATCH PROCESSING COMPLETE")
        print(f"✅ Successful: {batch_data['successful_extractions']}")
        print(f"❌ Failed: {batch_data['failed_extractions']}")
        print(f"💾 Results saved to: {output_file}")
        
        return 0
        
    except Exception as e:
        print(f"❌ Failed to save results: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
