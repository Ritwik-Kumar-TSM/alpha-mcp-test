#!/usr/bin/env python3
"""Tests for calc module."""

import sys
import calc

def main():
    # Test add(2, 3) == 5
    assert calc.add(2, 3) == 5, "add(2, 3) should equal 5"
    
    # Test add(-1, 1) == 0
    assert calc.add(-1, 1) == 0, "add(-1, 1) should equal 0"
    
    print("All tests passed!")
    sys.exit(0)

if __name__ == "__main__":
    main()
