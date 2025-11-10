"""
Unit Tests for Correlation Engine
BEGINNER NOTE: These tests verify that the correlation engine works correctly.
Run with: pytest backend/tests/test_correlation.py
"""

import unittest
import sys
import os

# Add paths for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from scripts.run_correlation import calculate_timing_score, calculate_volume_score, extract_features

class TestCorrelation(unittest.TestCase):
    """Test cases for correlation functions"""
    
    def test_timing_score_perfect_match(self):
        """Test timing score with perfect match"""
        entry_time = 100.0
        exit_time = 105.0  # 5 seconds later (perfect match for estimated latency of 5)
        score = calculate_timing_score(entry_time, exit_time, estimated_latency=5.0)
        self.assertAlmostEqual(score, 1.0, places=2)
    
    def test_timing_score_close_match(self):
        """Test timing score with close match"""
        entry_time = 100.0
        exit_time = 107.0  # 7 seconds later (2 seconds off from estimated 5)
        score = calculate_timing_score(entry_time, exit_time, estimated_latency=5.0)
        self.assertGreater(score, 0.5)
        self.assertLess(score, 1.0)
    
    def test_timing_score_poor_match(self):
        """Test timing score with poor match"""
        entry_time = 100.0
        exit_time = 120.0  # 20 seconds later (way off from estimated 5)
        score = calculate_timing_score(entry_time, exit_time, estimated_latency=5.0)
        self.assertLess(score, 0.5)
    
    def test_volume_score_identical(self):
        """Test volume score with identical volumes"""
        score = calculate_volume_score(1000, 1000)
        self.assertAlmostEqual(score, 1.0, places=2)
    
    def test_volume_score_similar(self):
        """Test volume score with similar volumes"""
        score = calculate_volume_score(1000, 900)
        self.assertGreater(score, 0.8)
    
    def test_volume_score_different(self):
        """Test volume score with very different volumes"""
        score = calculate_volume_score(1000, 100)
        self.assertLess(score, 0.5)
    
    def test_extract_features(self):
        """Test feature extraction from flow"""
        import numpy as np
        flow = {
            'duration': 2.5,
            'num_packets': 10,
            'mean_packet_size': 800,
            'std_packet_size': 150,
        }
        features = extract_features(flow)
        self.assertEqual(len(features), 5)
        self.assertIsInstance(features, np.ndarray)
        self.assertGreater(features[0], 0)  # inter_arrival_time should be positive

if __name__ == '__main__':
    unittest.main()


