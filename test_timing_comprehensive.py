import time
import re
from icecream import ic

# Enable timing
ic.configureOutput(includeTime=True)

def test_simple_computation():
    result = ic(2 + 2)
    print(f"Simple computation result: {result}")

def test_function_call():
    def slow_add(a, b):
        time.sleep(0.01)
        return a + b
    
    result = ic(slow_add(5, 7))
    print(f"Function call result: {result}")

def test_multiple_arguments():
    a = 10
    b = 20
    result = ic(a, b, a + b)
    print(f"Multiple arguments result: {result}")

def test_no_arguments():
    ic()
    print("No arguments test completed")

def test_long_computation():
    def long_computation():
        time.sleep(0.1)
        return "Done"
    
    result = ic(long_computation())
    print(f"Long computation result: {result}")

def test_exception():
    try:
        ic(1 / 0)
    except ZeroDivisionError:
        print("Exception test completed")

def check_output(output, expected_pattern):
    if re.search(expected_pattern, output):
        print("Output matches expected pattern")
    else:
        print(f"Output does not match expected pattern. Expected: {expected_pattern}, Got: {output}")

# Run tests and capture output
import io
import sys

old_stdout = sys.stdout
sys.stdout = mystdout = io.StringIO()

test_simple_computation()
test_function_call()
test_multiple_arguments()
test_no_arguments()
test_long_computation()
test_exception()

sys.stdout = old_stdout

output = mystdout.getvalue()
print("Captured output:")
print(output)

# Check if timing information is present in the output
lines = output.split('\n')
for line in lines:
    if line.startswith('ic|'):
        if '<' in line and 's>' in line or 'ms>' in line:
            print(f"Timing information found in line: {line}")
        else:
            print(f"No timing information in line: {line}")
