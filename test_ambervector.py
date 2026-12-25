# test_ambervector.py
"""
Tests for AmberVector module.
"""

import unittest
from ambervector import AmberVector

class TestAmberVector(unittest.TestCase):
    """Test cases for AmberVector class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AmberVector()
        self.assertIsInstance(instance, AmberVector)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AmberVector()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
