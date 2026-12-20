# test_finetuningpipeline.py
"""
Tests for finetuningpipeline module.
"""

import unittest
from finetuningpipeline import finetuningpipeline

class Testfinetuningpipeline(unittest.TestCase):
    """Test cases for finetuningpipeline class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = finetuningpipeline()
        self.assertIsInstance(instance, finetuningpipeline)
        
    def test_run_method(self):
        """Test the run method."""
        instance = finetuningpipeline()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
