# pylint: skip-file
""" 
Filename: runner.py 

Reference commands:
    coverage run src/tests/runner.py
    coverage report -m

Unit Symbols required for this test suite in `.picounits`:
    [symbols]
    # Change the name of fundamental dimensions
    time: s
    length: m
    mass: kg
    current: A
    TEMPERATURE: K
    amount: mol
    luminosity: cd
    dimensionless: ∅
"""

import unittest


import sys
import unittest
from pathlib import Path


# Allow running from repo root: python src/tests/runner.py
dir = str(Path(__file__).resolve().parent)
sys.path.insert(0, dir)


def build_suite() -> unittest.TestSuite:
    """ Discover tests in the directory containing this file. """
    loader = unittest.TestLoader()
    return loader.discover(start_dir=dir, pattern="test_*.py", top_level_dir=dir)


def main() -> int:
    """Run the suite and return a process exit code."""
    suite = build_suite()
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    if result.wasSuccessful():
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())