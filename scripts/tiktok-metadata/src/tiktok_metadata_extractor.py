#!/usr/bin/env python3
"""
TikTok Video Metadata Extractor
This script extracts metadata from TikTok videos including views, likes, comments, shares, and more.

Author: Usama Sarwar
Created: June 2025
License: MIT
"""

import requests
import json
import re
import time
import os
from urllib.parse import urlparse
import sys
from datetime import datetime

class TikTokMetadataExtractor:
    def __init__(self, verbose=False):
        self.session = requests.Session()
        self.verbose = verbose  # Control debug output
        self.setup_session()
    
    def setup_session(self):
        """Setup session with proper headers to mimic a real browser"""
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'DNT': '1',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Sec-Fetch-User': '?1',
            'Cache-Control': 'max-age=0',
            'Sec-Ch-Ua': '"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
            'Sec-Ch-Ua-Mobile': '?0',
            'Sec-Ch-Ua-Platform': '"macOS"'
        }
        self.session.headers.update(headers)
        
        # Set up cookies to appear more like a real browser session
        try:
            # Visit TikTok homepage first to get session cookies
            self.session.get('https://www.tiktok.com/', timeout=10)
        except:
            pass  # Continue even if homepage visit fails
    
    def extract_video_id(self, url):
        """Extract video ID from TikTok URL"""
        try:
            match = re.search(r'/video/(\d+)', url)
            if match:
                return match.group(1)
            else:
                print("❌ Could not extract video ID from URL")
                return None
        except Exception as e:
            print(f"❌ Error extracting video ID: {e}")
            return None
    
    def extract_username(self, url):
        """Extract username from TikTok URL"""
        try:
            match = re.search(r'/@([^/]+)/', url)
            if match:
                return match.group(1)
            return None
        except Exception as e:
            print(f"❌ Error extracting username: {e}")
            return None
    
    def format_number(self, num):
        """Format large numbers with K, M, B suffixes"""
        if num >= 1_000_000_000:
            return f"{num / 1_000_000_000:.1f}B"
        elif num >= 1_000_000:
            return f"{num / 1_000_000:.1f}M"
        elif num >= 1_000:
            return f"{num / 1_000:.1f}K"
        else:
            return str(num)
    
    def _log(self, message, level="info"):
        """Log messages based on verbosity level"""
        if self.verbose:
            print(message)
        elif level == "success":
            print(message)
    
    def extract_metadata_from_html(self, html_content):
        """Extract metadata from TikTok video page HTML"""
        metadata = {}
        
        self._log("🔍 Analyzing page content...")
        self._log(f"📄 Page size: {len(html_content):,} characters")
        
        try:
            # Method 1: Extract from SIGI_STATE script tag (most reliable)
            self._log("🔍 Trying SIGI_STATE extraction...")
            sigi_match = re.search(r'<script id="SIGI_STATE" type="application/json">(.*?)</script>', html_content, re.DOTALL)
            if sigi_match:
                self._log("✅ Found SIGI_STATE data")
                try:
                    sigi_data = json.loads(sigi_match.group(1))
                    
                    # Find video data in ItemModule
                    if 'ItemModule' in sigi_data:
                        self._log(f"📊 Found {len(sigi_data['ItemModule'])} items in ItemModule")
                        for video_id, video_data in sigi_data['ItemModule'].items():
                            if isinstance(video_data, dict) and 'stats' in video_data:
                                stats = video_data['stats']
                                author = video_data.get('author', {})
                                
                                metadata.update({
                                    'video_id': video_id,
                                    'views': stats.get('playCount', 0),
                                    'likes': stats.get('diggCount', 0),
                                    'comments': stats.get('commentCount', 0),
                                    'shares': stats.get('shareCount', 0),
                                    'downloads': stats.get('downloadCount', 0),
                                    'author': {
                                        'username': author.get('uniqueId', ''),
                                        'nickname': author.get('nickname', ''),
                                        'verified': author.get('verified', False),
                                        'followers': author.get('stats', {}).get('followerCount', 0),
                                        'following': author.get('stats', {}).get('followingCount', 0),
                                        'likes_received': author.get('stats', {}).get('heartCount', 0),
                                        'videos': author.get('stats', {}).get('videoCount', 0)
                                    },
                                    'video_info': {
                                        'description': video_data.get('desc', ''),
                                        'duration': video_data.get('video', {}).get('duration', 0),
                                        'create_time': video_data.get('createTime', 0),
                                        'width': video_data.get('video', {}).get('width', 0),
                                        'height': video_data.get('video', {}).get('height', 0),
                                        'ratio': video_data.get('video', {}).get('ratio', ''),
                                    },
                                    'music': {
                                        'title': video_data.get('music', {}).get('title', ''),
                                        'author': video_data.get('music', {}).get('authorName', ''),
                                        'duration': video_data.get('music', {}).get('duration', 0),
                                        'original': video_data.get('music', {}).get('original', False)
                                    }
                                })
                                self._log("✅ Successfully extracted metadata using SIGI_STATE", "success")
                                return metadata  # Return immediately on success
                                
                except json.JSONDecodeError as e:
                    self._log(f"⚠️  Could not parse SIGI_STATE JSON: {e}")
            else:
                self._log("❌ SIGI_STATE not found")
            
            # Method 2: Extract from __UNIVERSAL_DATA_FOR_REHYDRATION__ (only if SIGI failed)
            self._log("🔍 Trying UNIVERSAL_DATA extraction...")
            universal_match = re.search(r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__" type="application/json">(.*?)</script>', html_content, re.DOTALL)
            if universal_match:
                self._log("✅ Found UNIVERSAL_DATA")
                try:
                    universal_data = json.loads(universal_match.group(1))
                    
                    default_scope = universal_data.get("__DEFAULT_SCOPE__", {})
                    video_detail = default_scope.get("webapp.video-detail", {})
                    item_info = video_detail.get("itemInfo", {})
                    item_struct = item_info.get("itemStruct", {})
                    
                    if item_struct:
                        stats = item_struct.get("stats", {})
                        author = item_struct.get("author", {})
                        
                        metadata.update({
                            'video_id': item_struct.get('id', ''),
                            'views': stats.get('playCount', 0),
                            'likes': stats.get('diggCount', 0),
                            'comments': stats.get('commentCount', 0),
                            'shares': stats.get('shareCount', 0),
                            'downloads': stats.get('downloadCount', 0),
                            'author': {
                                'username': author.get('uniqueId', ''),
                                'nickname': author.get('nickname', ''),
                                'verified': author.get('verified', False),
                                'followers': author.get('stats', {}).get('followerCount', 0),
                                'following': author.get('stats', {}).get('followingCount', 0),
                                'likes_received': author.get('stats', {}).get('heartCount', 0),
                                'videos': author.get('stats', {}).get('videoCount', 0)
                            },
                            'video_info': {
                                'description': item_struct.get('desc', ''),
                                'duration': item_struct.get('video', {}).get('duration', 0),
                                'create_time': item_struct.get('createTime', 0),
                                'width': item_struct.get('video', {}).get('width', 0),
                                'height': item_struct.get('video', {}).get('height', 0),
                            }
                        })
                        self._log("✅ Successfully extracted metadata using UNIVERSAL_DATA", "success")
                        return metadata  # Return immediately on success
                        
                except json.JSONDecodeError as e:
                    self._log(f"⚠️  Could not parse UNIVERSAL_DATA JSON: {e}")
            else:
                self._log("❌ UNIVERSAL_DATA not found")
            
            # Method 3: Regex fallback (only if both above failed)
            self._log("🔍 Trying regex pattern extraction...")
            patterns = {
                'views': [r'"playCount":(\d+)', r'"viewCount":(\d+)', r'playCount.*?(\d+)'],
                'likes': [r'"diggCount":(\d+)', r'"likeCount":(\d+)', r'diggCount.*?(\d+)'],
                'comments': [r'"commentCount":(\d+)', r'commentCount.*?(\d+)'],
                'shares': [r'"shareCount":(\d+)', r'shareCount.*?(\d+)']
            }
            
            found_any = False
            for stat_name, stat_patterns in patterns.items():
                for pattern in stat_patterns:
                    matches = re.findall(pattern, html_content)
                    if matches:
                        try:
                            metadata[stat_name] = int(matches[0])
                            self._log(f"✅ Found {stat_name}: {metadata[stat_name]:,}")
                            found_any = True
                            break
                        except ValueError:
                            continue
            
            # Extract video ID if not found
            if 'video_id' not in metadata:
                video_id_match = re.search(r'"id":"(\d+)"', html_content)
                if video_id_match:
                    metadata['video_id'] = video_id_match.group(1)
                    self._log(f"✅ Found video ID: {metadata['video_id']}")
                    found_any = True
            
            if found_any:
                self._log("✅ Successfully extracted metadata using regex patterns", "success")
                return metadata
            
            # Method 4: Search for any JSON structures (last resort)
            self._log("🔍 Searching for any JSON structures...")
            json_patterns = [
                r'<script[^>]*type=["\']application/json["\'][^>]*>(.*?)</script>',
                r'window\.__INITIAL_STATE__\s*=\s*({.*?});',
                r'window\.__APP_CONTEXT__\s*=\s*({.*?});'
            ]
            
            for pattern in json_patterns:
                matches = re.findall(pattern, html_content, re.DOTALL)
                if matches:
                    self._log(f"✅ Found {len(matches)} JSON structure(s)")
                    for i, match in enumerate(matches[:3]):  # Check first 3 matches
                        try:
                            data = json.loads(match)
                            self._log(f"📊 JSON structure {i+1} keys: {list(data.keys())[:10]}")
                            # Look for common TikTok data patterns
                            if isinstance(data, dict):
                                self._search_nested_data(data, metadata)
                                if metadata:
                                    self._log("✅ Successfully extracted metadata from JSON structures", "success")
                                    return metadata
                        except json.JSONDecodeError:
                            continue
            
        except Exception as e:
            self._log(f"⚠️  Error extracting metadata: {e}")
        
        return metadata
    
    def get_video_metadata(self, video_url):
        """Get comprehensive metadata for a TikTok video"""
        print(f"🔍 Extracting metadata from: {video_url}")
        
        try:
            # Fetch the video page
            self._log("🌐 Fetching video page...")
            response = self.session.get(video_url, timeout=15)
            
            self._log(f"📡 Response status: {response.status_code}")
            self._log(f"📄 Response size: {len(response.text):,} characters")
            
            if response.status_code != 200:
                self._log(f"❌ Failed to fetch video page: HTTP {response.status_code}")
                self._log("🔄 Trying alternative methods...")
                return self.try_alternative_methods(video_url)
            
            # Extract metadata from HTML
            metadata = self.extract_metadata_from_html(response.text)
            
            if not metadata:
                self._log("❌ Could not extract metadata from main method")
                self._log("🔄 Trying alternative methods...")
                metadata = self.try_alternative_methods(video_url)
                
                if not metadata:
                    print("❌ All extraction methods failed")
                    # Save HTML for debugging (only in verbose mode)
                    if self.verbose:
                        debug_filename = f"debug_page_{int(time.time())}.html"
                        try:
                            with open(debug_filename, 'w', encoding='utf-8') as f:
                                f.write(response.text)
                            print(f"💾 Saved page content to {debug_filename} for debugging")
                        except:
                            pass
                    return None
            
            # Add additional info
            metadata['url'] = video_url
            metadata['extracted_at'] = datetime.now().isoformat()
            
            return metadata
            
        except requests.exceptions.Timeout:
            self._log("❌ Request timed out")
            self._log("🔄 Trying alternative methods...")
            return self.try_alternative_methods(video_url)
        except requests.exceptions.RequestException as e:
            self._log(f"❌ Request failed: {e}")
            self._log("🔄 Trying alternative methods...")
            return self.try_alternative_methods(video_url)
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return None
    
    def print_metadata(self, metadata):
        """Print metadata in a formatted way"""
        if not metadata:
            print("❌ No metadata to display")
            return
        
        print("\n" + "=" * 80)
        print("📊 TIKTOK VIDEO METADATA")
        print("=" * 80)
        
        # Basic video info
        print(f"🆔 Video ID: {metadata.get('video_id', 'N/A')}")
        print(f"🔗 URL: {metadata.get('url', 'N/A')}")
        
        # Check if we have any stats
        has_stats = any(key in metadata for key in ['views', 'likes', 'comments', 'shares'])
        
        if has_stats:
            # Stats
            print("\n📈 STATISTICS:")
            views = metadata.get('views', 0)
            likes = metadata.get('likes', 0)
            comments = metadata.get('comments', 0)
            shares = metadata.get('shares', 0)
            downloads = metadata.get('downloads', 0)
            
            if views > 0:
                print(f"   👁️  Views: {views:,} ({self.format_number(views)})")
            if likes > 0:
                print(f"   ❤️  Likes: {likes:,} ({self.format_number(likes)})")
            if comments > 0:
                print(f"   💬 Comments: {comments:,} ({self.format_number(comments)})")
            if shares > 0:
                print(f"   🔄 Shares: {shares:,} ({self.format_number(shares)})")
            if downloads > 0:
                print(f"   📥 Downloads: {downloads:,} ({self.format_number(downloads)})")
            
            # Engagement rates
            if views > 0 and likes > 0:
                like_rate = (likes / views) * 100
                comment_rate = (comments / views) * 100 if comments > 0 else 0
                share_rate = (shares / views) * 100 if shares > 0 else 0
                print(f"\n📊 ENGAGEMENT RATES:")
                print(f"   ❤️  Like Rate: {like_rate:.2f}%")
                if comment_rate > 0:
                    print(f"   💬 Comment Rate: {comment_rate:.2f}%")
                if share_rate > 0:
                    print(f"   🔄 Share Rate: {share_rate:.2f}%")
        
        # Author info
        author = metadata.get('author', {})
        if author and any(author.values()):
            print(f"\n👤 AUTHOR:")
            if author.get('username'):
                print(f"   Username: @{author.get('username')}")
            if author.get('nickname'):
                print(f"   Nickname: {author.get('nickname')}")
            if 'verified' in author:
                print(f"   Verified: {'✅' if author.get('verified') else '❌'}")
            if author.get('followers', 0) > 0:
                print(f"   Followers: {author.get('followers'):,} ({self.format_number(author.get('followers'))})")
            if author.get('following', 0) > 0:
                print(f"   Following: {author.get('following'):,} ({self.format_number(author.get('following'))})")
            if author.get('likes_received', 0) > 0:
                print(f"   Total Likes: {author.get('likes_received'):,} ({self.format_number(author.get('likes_received'))})")
            if author.get('videos', 0) > 0:
                print(f"   Videos: {author.get('videos'):,}")
        
        # Handle OEmbed data
        if metadata.get('source') == 'oembed':
            print(f"\n📱 OEMBED DATA:")
            if metadata.get('title'):
                print(f"   Title: {metadata.get('title')}")
            if metadata.get('author_name'):
                print(f"   Author: {metadata.get('author_name')}")
            if metadata.get('thumbnail_url'):
                print(f"   Thumbnail: {metadata.get('thumbnail_url')}")
        
        # Video info
        video_info = metadata.get('video_info', {})
        if video_info and any(video_info.values()):
            print(f"\n🎥 VIDEO INFO:")
            description = video_info.get('description', '')
            if description:
                print(f"   Description: {description[:100]}{'...' if len(description) > 100 else ''}")
            
            duration = video_info.get('duration', 0)
            if duration and str(duration).replace('.', '').isdigit() and float(duration) > 0:
                print(f"   Duration: {float(duration)/1000:.1f} seconds")
            
            create_time = video_info.get('create_time', 0)
            if create_time and str(create_time).isdigit() and int(create_time) > 0:
                created_date = datetime.fromtimestamp(int(create_time))
                print(f"   Created: {created_date.strftime('%Y-%m-%d %H:%M:%S')}")
            
            width = video_info.get('width', 0)
            height = video_info.get('height', 0)
            if width > 0 and height > 0:
                print(f"   Resolution: {width}x{height}")
        
        # Music info
        music = metadata.get('music', {})
        if music and music.get('title'):
            print(f"\n🎵 MUSIC:")
            print(f"   Title: {music.get('title', 'N/A')}")
            print(f"   Artist: {music.get('author', 'N/A')}")
            print(f"   Original: {'✅' if music.get('original') else '❌'}")
        
        # Data source info
        data_source = metadata.get('source', 'html_extraction')
        print(f"\n� Data Source: {data_source}")
        print(f"�🕐 Extracted at: {metadata.get('extracted_at', 'N/A')}")
        
        if not has_stats and not author and not video_info:
            print("\n⚠️  Limited metadata available - this may be due to:")
            print("   • Video privacy settings")
            print("   • Regional restrictions")
            print("   • TikTok's anti-scraping measures")
            print("   • Video may be deleted or private")
        
        print("=" * 80)
    
    def save_metadata_json(self, metadata, filename=None):
        """Save metadata to JSON file"""
        if not metadata:
            print("❌ No metadata to save")
            return
        
        if not filename:
            # Create output directory
            output_dir = os.path.join(os.path.dirname(__file__), '..', 'output')
            os.makedirs(output_dir, exist_ok=True)
            
            video_id = metadata.get('video_id', 'unknown')
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = os.path.join(output_dir, f"tiktok_metadata_{video_id}_{timestamp}.json")
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(metadata, f, indent=2, ensure_ascii=False)
            print(f"💾 Metadata saved to: {filename}")
        except Exception as e:
            print(f"❌ Failed to save metadata: {e}")
    
    def _search_nested_data(self, data, metadata):
        """Recursively search nested data structures for TikTok video metadata"""
        if isinstance(data, dict):
            # Look for common TikTok data patterns
            if 'stats' in data and isinstance(data['stats'], dict):
                stats = data['stats']
                if 'playCount' in stats or 'diggCount' in stats:
                    metadata.update({
                        'views': stats.get('playCount', 0),
                        'likes': stats.get('diggCount', 0),
                        'comments': stats.get('commentCount', 0),
                        'shares': stats.get('shareCount', 0),
                    })
                    print("✅ Found stats in nested data")
            
            # Look for author info
            if 'author' in data and isinstance(data['author'], dict):
                author = data['author']
                metadata['author'] = {
                    'username': author.get('uniqueId', ''),
                    'nickname': author.get('nickname', ''),
                    'verified': author.get('verified', False),
                }
                print("✅ Found author info in nested data")
            
            # Look for video ID
            if 'id' in data and isinstance(data['id'], (str, int)):
                metadata['video_id'] = str(data['id'])
                print(f"✅ Found video ID in nested data: {metadata['video_id']}")
            
            # Recursively search nested objects
            for key, value in data.items():
                if isinstance(value, (dict, list)) and not metadata:
                    self._search_nested_data(value, metadata)
        
        elif isinstance(data, list):
            for item in data:
                if isinstance(item, (dict, list)) and not metadata:
                    self._search_nested_data(item, metadata)
    
    def try_alternative_methods(self, video_url):
        """Try alternative methods to extract metadata"""
        self._log("🔄 Trying alternative extraction methods...")
        
        # Method 1: Try mobile user agent
        self._log("📱 Trying mobile user agent...")
        mobile_headers = {
            'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 14_7_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.2 Mobile/15E148 Safari/604.1',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        }
        
        try:
            response = self.session.get(video_url, headers=mobile_headers, timeout=15)
            if response.status_code == 200:
                metadata = self.extract_metadata_from_html(response.text)
                if metadata:
                    self._log("✅ Success with mobile user agent", "success")
                    return metadata
        except Exception as e:
            self._log(f"❌ Mobile attempt failed: {e}")
        
        # Method 2: Try without cookies
        self._log("🍪 Trying without cookies...")
        try:
            clean_session = requests.Session()
            clean_session.headers.update({
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            })
            response = clean_session.get(video_url, timeout=15)
            if response.status_code == 200:
                metadata = self.extract_metadata_from_html(response.text)
                if metadata:
                    self._log("✅ Success without cookies", "success")
                    return metadata
        except Exception as e:
            self._log(f"❌ Clean session attempt failed: {e}")
        
        # Method 3: Try OEmbed API
        self._log("🔌 Trying OEmbed API...")
        try:
            oembed_url = f"https://www.tiktok.com/oembed?url={video_url}"
            response = self.session.get(oembed_url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                if 'title' in data:
                    self._log("✅ Got some data from OEmbed", "success")
                    return {
                        'video_id': self.extract_video_id(video_url),
                        'title': data.get('title', ''),
                        'author_name': data.get('author_name', ''),
                        'thumbnail_url': data.get('thumbnail_url', ''),
                        'embed_html': data.get('html', ''),
                        'source': 'oembed'
                    }
        except Exception as e:
            self._log(f"❌ OEmbed attempt failed: {e}")
        
        return None

def main():
    """Main function"""
    print("📱 TikTok Video Metadata Extractor")
    print("=" * 50)
    
    # Ask for verbose mode
    verbose_choice = input("🔍 Show detailed debug information? (y/N): ").strip().lower()
    verbose = verbose_choice == 'y'
    
    # Get video URL from user or use default
    default_url = "https://www.tiktok.com/@usamasarwarpro/video/7445336333809110280"
    video_url = input(f"🔗 Enter TikTok video URL (or press Enter for default): ").strip()
    
    if not video_url:
        video_url = default_url
        print(f"🔗 Using default URL: {video_url}")
    
    # Validate URL
    if 'tiktok.com' not in video_url or '/video/' not in video_url:
        print("❌ Invalid TikTok URL format")
        return
    
    # Create extractor with verbose mode
    extractor = TikTokMetadataExtractor(verbose=verbose)
    
    # Extract metadata
    metadata = extractor.get_video_metadata(video_url)
    
    if metadata:
        # Print metadata
        extractor.print_metadata(metadata)
        
        # Ask if user wants to save
        save_choice = input("\n💾 Save metadata to JSON file? (y/N): ").strip().lower()
        if save_choice == 'y':
            extractor.save_metadata_json(metadata)
    else:
        print("❌ Failed to extract metadata")
    
    print("\n🏁 Done!")

if __name__ == "__main__":
    main()
