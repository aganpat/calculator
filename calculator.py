"""
Calculator module providing basic arithmetic operations.

This module contains functions for performing fundamental mathematical
operations including addition, subtraction, multiplication, and division.
All functions include proper error handling and documentation.
"""


def add_numbers(first_number2: float, second_number2: float) -> float:
    """
    Add two numbers together.
    comment by ganpat in this function
    
    Args:
        first_number (float): The first number to add 
        second_number (float): The second number to add
        
    Returns:
        float: The sum of the two numbers
        
    Examples:
        >>> add_numbers(5, 3)
        8.0
        >>> add_numbers(-2, 7)
        5.0
    """
    return first_number2 + second_number2


def subtract_numbers(first_number: float, second_number: float) -> float:
    """
    Subtract the second number from the first number.
    
    Args:
        first_number (float): The number to subtract from
        second_number (float): The number to subtract
        
    Returns:
        float: The result of the subtraction
        
    Examples:
        >>> subtract_numbers(10, 4)
        6.0
        >>> subtract_numbers(3, 8)
        -5.0
    """
    return first_number - second_number


def multiply_numbers(first_number: float, second_number: float) -> float:
    """
    Multiply two numbers together.
    
    Args:
        first_number (float): The first number to multiply
        second_number (float): The second number to multiply
        
    Returns:
        float: The product of the two numbers
        
    Examples:
        >>> multiply_numbers(6, 7)
        42.0
        >>> multiply_numbers(-3, 4)
        -12.0
    """
    return first_number * second_number


def divide_numbers(numerator: float, denominator: float) -> float:
    """
    Divide the numerator by the denominator.
    
    Args:
        numerator (float): The number to be divided
        denominator (float): The number to divide by
        
    Returns:
        float: The result of the division
        
    Raises:
        ZeroDivisionError: If the denominator is zero
        
    Examples:
        >>> divide_numbers(15, 3)
        5.0
        >>> divide_numbers(10, 2)
        5.0
    """
    if denominator == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return numerator / denominator


def calculate_power(base: float, exponent: float) -> float:
    """
    Calculate the base raised to the power of the exponent.
    
    Args:
        base (float): The base number
        exponent (float): The exponent to raise the base to
        
    Returns:
        float: The result of the power operation
        
    Examples:
        >>> calculate_power(2, 3)
        8.0
        >>> calculate_power(5, 2)
        25.0
    """
    return base ** exponent


def calculate_square_root(number: float) -> float:
    """
    Calculate the square root of a number.
    
    Args:
        number (float): The number to find the square root of
        
    Returns:
        float: The square root of the number
        
    Raises:
        ValueError: If the number is negative
        
    Examples:
        >>> calculate_square_root(16)
        4.0
        >>> calculate_square_root(25)
        5.0
    """
    if number < 0:
        raise ValueError("Cannot calculate square root of negative number")
    return number ** 0.5


def calculate_percentage(number: float, percentage: float) -> float:
    """
    Calculate a percentage of a number.
    
    Args:
        number (float): The base number
        percentage (float): The percentage to calculate (e.g., 25 for 25%)
        
    Returns:
        float: The calculated percentage value
        
    Examples:
        >>> calculate_percentage(200, 25)
        50.0
        >>> calculate_percentage(80, 10)
        8.0
    """
    return (number * percentage) / 100


def main():
    """
    Main function to demonstrate calculator operations.
    
    This function provides an interactive interface to test
    the various calculator functions.
    """
    print("Welcome to the Python Calculator!")
    print("Available operations:")
    print("1. Addition")
    print("2. Subtraction") 
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Percentage")
    print("8. Exit")
    
    while True:
        try:
            choice = input("\nEnter your choice (1-8): ")
            
            if choice == '8':
                print("Thank you for using the calculator!")
                break
                
            elif choice == '1':
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                result = add_numbers(num1, num2)
                print(f"Result: {num1} + {num2} = {result}")
                
            elif choice == '2':
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                result = subtract_numbers(num1, num2)
                print(f"Result: {num1} - {num2} = {result}")
                
            elif choice == '3':
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                result = multiply_numbers(num1, num2)
                print(f"Result: {num1} × {num2} = {result}")
                
            elif choice == '4':
                num1 = float(input("Enter numerator: "))
                num2 = float(input("Enter denominator: "))
                result = divide_numbers(num1, num2)
                print(f"Result: {num1} ÷ {num2} = {result}")
                
            elif choice == '5':
                base = float(input("Enter base: "))
                exponent = float(input("Enter exponent: "))
                result = calculate_power(base, exponent)
                print(f"Result: {base} ^ {exponent} = {result}")
                
            elif choice == '6':
                number = float(input("Enter number: "))
                result = calculate_square_root(number)
                print(f"Result: √{number} = {result}")
                
            elif choice == '7':
                number = float(input("Enter number: "))
                percentage = float(input("Enter percentage: "))
                result = calculate_percentage(number, percentage)
                print(f"Result: {percentage}% of {number} = {result}")
                
            else:
                print("Invalid choice! Please enter a number between 1 and 8.")
                
        except ValueError:
            print("Invalid input! Please enter a valid number.")
        except ZeroDivisionError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    main() 