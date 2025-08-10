"""
Test file for the calculator module.

This file demonstrates how to use the various calculator functions
and shows example calculations.
"""

from calculator import (
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers,
    calculate_power,
    calculate_square_root,
    calculate_percentage
)


def test_basic_operations():
    """
    Test and demonstrate basic arithmetic operations.
    """
    print("=== Testing Basic Calculator Operations ===\n")
    
    # Test addition
    print("Addition Examples:")
    result1 = add_numbers(15, 25)
    print(f"15 + 25 = {result1}")
    
    result2 = add_numbers(-10, 30)
    print(f"-10 + 30 = {result2}")
    
    # Test subtraction
    print("\nSubtraction Examples:")
    result3 = subtract_numbers(50, 20)
    print(f"50 - 20 = {result3}")
    
    result4 = subtract_numbers(10, 35)
    print(f"10 - 35 = {result4}")
    
    # Test multiplication
    print("\nMultiplication Examples:")
    result5 = multiply_numbers(8, 7)
    print(f"8 × 7 = {result5}")
    
    result6 = multiply_numbers(-6, 9)
    print(f"-6 × 9 = {result6}")
    
    # Test division
    print("\nDivision Examples:")
    result7 = divide_numbers(100, 4)
    print(f"100 ÷ 4 = {result7}")
    
    result8 = divide_numbers(15, 2)
    print(f"15 ÷ 2 = {result8}")
    
    # Test power
    print("\nPower Examples:")
    result9 = calculate_power(3, 4)
    print(f"3 ^ 4 = {result9}")
    
    result10 = calculate_power(2, 10)
    print(f"2 ^ 10 = {result10}")
    
    # Test square root
    print("\nSquare Root Examples:")
    result11 = calculate_square_root(64)
    print(f"√64 = {result11}")
    
    result12 = calculate_square_root(144)
    print(f"√144 = {result12}")
    
    # Test percentage
    print("\nPercentage Examples:")
    result13 = calculate_percentage(200, 15)
    print(f"15% of 200 = {result13}")
    
    result14 = calculate_percentage(80, 25)
    print(f"25% of 80 = {result14}")


def test_error_handling():
    """
    Test error handling for edge cases.
    """
    print("\n=== Testing Error Handling ===\n")
    
    try:
        # Test division by zero
        result = divide_numbers(10, 0)
        print(f"10 ÷ 0 = {result}")
    except ZeroDivisionError as e:
        print(f"Division by zero error: {e}")
    
    try:
        # Test square root of negative number
        result = calculate_square_root(-16)
        print(f"√(-16) = {result}")
    except ValueError as e:
        print(f"Square root error: {e}")
    
    try:
        # Test invalid input (this would normally be caught in the main function)
        result = add_numbers("abc", 5)
        print(f"Invalid input result: {result}")
    except TypeError as e:
        print(f"Type error: {e}")


if __name__ == "__main__":
    test_basic_operations()
    test_error_handling()
    print("\n=== Test Complete ===") 