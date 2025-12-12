import time
from icecream import ic

# Enable timing
ic.configureOutput(includeTime=True)

# Test with a simple function
def slow_function(n):
    time.sleep(0.1)  # Simulate some computation time
    return n * 2

# Test ic with timing
result = ic(slow_function(300))
print(f"Result: {result}")

# Test with multiple arguments
ic(42, "hello", [1, 2, 3])

# Test with no arguments
ic()
