#!/usr/bin/env python3
"""
Simple TikTok Metadata Extractor Test
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.tiktok_metadata_extractor import TikTokMetadataExtractor

def main():
    if len(sys.argv) > 1:
        video_url = sys.argv[1]
    else:
        video_url = "https://www.tiktok.com/@usamasarwarpro/video/7445336333809110280"
    
    print(f"Testing URL: {video_url}")
    
    extractor = TikTokMetadataExtractor()
    metadata = extractor.get_video_metadata(video_url)
    
    if metadata:
        extractor.print_metadata(metadata)
        
        # Save to output folder
        output_dir = os.path.join(os.path.dirname(__file__), '..', 'output')
        os.makedirs(output_dir, exist_ok=True)
        
        video_id = metadata.get('video_id', 'unknown')
        timestamp = metadata.get('extracted_at', '').replace(':', '-').replace('.', '-')[:19]
        filename = os.path.join(output_dir, f"test_metadata_{video_id}_{timestamp}.json")
        
        extractor.save_metadata_json(metadata, filename)
        print("✅ Successfully extracted and saved metadata!")
    else:
        print("❌ Failed to extract metadata")

if __name__ == "__main__":
    main()
