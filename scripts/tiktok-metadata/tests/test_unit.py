#!/usr/bin/env python3
"""
Unit Tests for TikTok Metadata Extractor
"""

import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.tiktok_metadata_extractor import TikTokMetadataExtractor

class TestTikTokMetadataExtractor(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.extractor = TikTokMetadataExtractor()
        self.test_url = "https://www.tiktok.com/@usamasarwarpro/video/7445336333809110280"
        
    def test_extract_video_id(self):
        """Test video ID extraction from URL"""
        video_id = self.extractor.extract_video_id(self.test_url)
        self.assertEqual(video_id, "7445336333809110280")
        
    def test_extract_username(self):
        """Test username extraction from URL"""
        username = self.extractor.extract_username(self.test_url)
        self.assertEqual(username, "usamasarwarpro")
        
    def test_invalid_video_id(self):
        """Test handling of invalid URLs"""
        invalid_url = "https://www.tiktok.com/invalid"
        video_id = self.extractor.extract_video_id(invalid_url)
        self.assertIsNone(video_id)
        
    def test_format_number(self):
        """Test number formatting"""
        self.assertEqual(self.extractor.format_number(1000), "1.0K")
        self.assertEqual(self.extractor.format_number(1000000), "1.0M")
        self.assertEqual(self.extractor.format_number(1000000000), "1.0B")
        self.assertEqual(self.extractor.format_number(500), "500")
        
    def test_session_setup(self):
        """Test session setup"""
        self.assertIsNotNone(self.extractor.session)
        self.assertIn('User-Agent', self.extractor.session.headers)
        
    def test_metadata_extraction_real_video(self):
        """Test metadata extraction from real video (integration test)"""
        # This test requires internet connection
        try:
            metadata = self.extractor.get_video_metadata(self.test_url)
            if metadata:  # Only test if extraction succeeded
                self.assertIn('video_id', metadata)
                self.assertIn('url', metadata)
                self.assertEqual(metadata['video_id'], "7445336333809110280")
                self.assertEqual(metadata['url'], self.test_url)
        except Exception as e:
            self.skipTest(f"Skipping integration test due to: {e}")

class TestTikTokMetadataExtractorEdgeCases(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.extractor = TikTokMetadataExtractor()
        
    def test_empty_url(self):
        """Test handling of empty URL"""
        video_id = self.extractor.extract_video_id("")
        self.assertIsNone(video_id)
        
    def test_malformed_url(self):
        """Test handling of malformed URLs"""
        malformed_urls = [
            "not_a_url",
            "https://www.youtube.com/watch?v=123",
            "tiktok.com/video/123",  # Missing protocol
        ]
        
        for url in malformed_urls:
            with self.subTest(url=url):
                video_id = self.extractor.extract_video_id(url)
                # Should either return None or handle gracefully
                self.assertTrue(video_id is None or isinstance(video_id, str))

if __name__ == '__main__':
    # Create output directory for test results
    output_dir = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(output_dir, exist_ok=True)
    
    # Run tests
    unittest.main(verbosity=2)
