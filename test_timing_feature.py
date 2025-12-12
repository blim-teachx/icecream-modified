#!/usr/bin/env python3
"""Test script to verify the timing functionality of icecream."""

import time
import re
import sys
import io
from icecream import ic

def test_timing_feature():
    """Test that timing feature works correctly."""
    # Capture output
    old_stdout = sys.stdout
    sys.stdout = mystdout = io.StringIO()

    try:
        # Test 1: Simple computation with timing
        result = ic(2 + 2)
        print(f"Simple computation result: {result}")

        # Test 2: Function call with timing
        def slow_add(a, b):
            time.sleep(0.05)  # Make it slow enough to measure
            return a + b

        result = ic(slow_add(5, 7))
        print(f"Function call result: {result}")

        # Test 3: Multiple arguments with timing
        a = 10
        b = 20
        result = ic(a, b, a + b)
        print(f"Multiple arguments result: {result}")

        # Test 4: No arguments (should not show timing)
        ic()
        print("No arguments test completed")

        # Get the captured output
        output = mystdout.getvalue()

        # Check output for timing patterns
        lines = [line for line in output.split('\n') if line.startswith('ic|')]

        print("\n=== Captured icecream output ===")
        for line in lines:
            print(f"LINE: {line}")

        print("\n=== Analysis ===")

        # Check that timing appears in lines with arguments
        for line in lines:
            if '2 + 2' in line:
                if re.search(r'2 \+ 2: 4 <.*>', line):
                    print("✓ Simple computation timing format is correct")
                else:
                    print(f"✗ Simple computation timing format incorrect: {line}")

            if 'slow_add(5, 7)' in line:
                if re.search(r'slow_add\(5, 7\): 12 <.*>', line):
                    print("✓ Function call timing format is correct")
                else:
                    print(f"✗ Function call timing format incorrect: {line}")

            if 'a + b' in line:
                if re.search(r'a \+ b: 30 <.*>', line):
                    print("✓ Multiple args timing format is correct")
                else:
                    print(f"✗ Multiple args timing format incorrect: {line}")

            if 'in test_timing_feature()' in line and not any(x in line for x in ['2 + 2', 'slow_add', 'a + b']):
                if ' at ' in line and not '<' in line:
                    print("✓ No-args call shows timestamp, not duration")
                else:
                    print(f"✗ No-args call format incorrect: {line}")

    finally:
        sys.stdout = old_stdout

if __name__ == '__main__':
    ic.configureOutput(includeTime=True)
    test_timing_feature()
    print("\nTest completed!")
