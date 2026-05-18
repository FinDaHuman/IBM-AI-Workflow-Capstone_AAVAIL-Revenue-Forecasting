import unittest
import sys
import os

# Add the current directory to python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from unittests.ApiTests import ApiTest
from unittests.ModelTests import ModelTest
from unittests.LoggerTests import LoggerTest

def run_tests():
    test_classes = [ApiTest, ModelTest, LoggerTest]
    loader = unittest.TestLoader()
    suites = []
    
    for test_class in test_classes:
        suite = loader.loadTestsFromTestCase(test_class)
        suites.append(suite)
        
    all_tests = unittest.TestSuite(suites)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(all_tests)
    return result

if __name__ == '__main__':
    run_tests()
