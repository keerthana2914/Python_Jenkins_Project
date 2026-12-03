# Define addition function
def add(a, b):
    # Return sum
    return a + b

# Define subtraction function
def subtract(a, b):
    # Return difference
    return a - b

# Define multiplication function
def multiply(a, b):
    # Return product
    return a * b

# Test addition
def test_addition():
    # Check addition result
    assert add(10, 20) == 30

# Test subtraction
def test_subtraction():
    # Check subtraction result
    assert subtract(20, 10) == 10

# Test multiplication
def test_multiplication():
    # Check multiplication result
    assert multiply(5, 5) == 25

# Test negative numbers
def test_negative_numbers():
    # Check negative number addition
    assert add(-5, 5) == 0