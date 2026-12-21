#!/usr/bin/env python3
"""
TikTok Metadata Extractor - Command Line Version
Usage: python tiktok_cli.py <tiktok_url> [--json] [--quiet]
"""

import sys
import argparse
import os
from tiktok_metadata_extractor import TikTokMetadataExtractor

def main():
    parser = argparse.ArgumentParser(description='Extract metadata from TikTok videos')
    parser.add_argument('url', help='TikTok video URL')
    parser.add_argument('--json', action='store_true', help='Save metadata to JSON file')
    parser.add_argument('--quiet', action='store_true', help='Minimal output (errors only)')
    parser.add_argument('--verbose', action='store_true', help='Show detailed debug information')
    parser.add_argument('--output', help='Output JSON filename (requires --json)')
    
    args = parser.parse_args()
    
    if not args.quiet:
        print(f"🔍 Extracting metadata from: {args.url}")
    
    # Create extractor with appropriate verbosity
    verbose = args.verbose and not args.quiet
    extractor = TikTokMetadataExtractor(verbose=verbose)
    metadata = extractor.get_video_metadata(args.url)
    
    if metadata:
        if not args.quiet:
            extractor.print_metadata(metadata)
        
        if args.json:
            # Create output directory
            output_dir = os.path.join(os.path.dirname(__file__), '..', 'output')
            os.makedirs(output_dir, exist_ok=True)
            
            filename = args.output
            if filename and not os.path.isabs(filename):
                filename = os.path.join(output_dir, filename)
            elif not filename:
                filename = None  # Let the extractor generate the name in output dir
                
            extractor.save_metadata_json(metadata, filename)
        
        if not args.quiet:
            print("✅ Metadata extraction completed successfully!")
        
        return 0
    else:
        if not args.quiet:
            print("❌ Failed to extract metadata")
        return 1

if __name__ == "__main__":
    sys.exit(main())
