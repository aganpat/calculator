# Python Calculator

A comprehensive Python calculator module that provides basic arithmetic operations with proper error handling and documentation.

## Features

- **Basic Operations**: Addition, subtraction, multiplication, and division
- **Advanced Operations**: Power calculation, square root, and percentage
- **Error Handling**: Proper handling of division by zero and invalid inputs
- **Type Hints**: Full type annotations for better code clarity
- **Documentation**: Comprehensive docstrings with examples
- **Interactive Interface**: Command-line interface for testing operations

## Functions

### Core Arithmetic Functions

- `add_numbers(first_number, second_number)` - Add two numbers
- `subtract_numbers(first_number, second_number)` - Subtract second from first
- `multiply_numbers(first_number, second_number)` - Multiply two numbers
- `divide_numbers(numerator, denominator)` - Divide numerator by denominator

### Additional Functions

- `calculate_power(base, exponent)` - Calculate base raised to exponent
- `calculate_square_root(number)` - Calculate square root of a number
- `calculate_percentage(number, percentage)` - Calculate percentage of a number

## Usage

### Running the Interactive Calculator

```bash
python calculator.py
```

This will start an interactive menu where you can choose operations and input numbers.

### Using Functions in Your Code

```python
from calculator import add_numbers, multiply_numbers, divide_numbers

# Basic calculations
result = add_numbers(10, 5)        # Returns 15.0
product = multiply_numbers(6, 7)   # Returns 42.0
quotient = divide_numbers(20, 4)   # Returns 5.0
```

### Running Tests

```bash
python test_calculator.py
```

This will run demonstration tests showing all the calculator functions in action.

## Requirements

- Python 3.6 or higher
- No external dependencies required

## Code Style

- All functions use snake_case naming convention
- Comprehensive docstrings with Args, Returns, Raises, and Examples sections
- Type hints for all parameters and return values
- Proper error handling with meaningful error messages

## Example Output

```
Welcome to the Python Calculator!
Available operations:
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Power
6. Square Root
7. Percentage
8. Exit

Enter your choice (1-8): 1
Enter first number: 15
Enter second number: 25
Result: 15.0 + 25.0 = 40.0
```

## Error Handling

The calculator includes robust error handling for:
- Division by zero
- Invalid numeric input
- Negative numbers for square root
- General exceptions

## Contributing

Feel free to extend the calculator with additional mathematical functions such as:
- Trigonometric functions (sin, cos, tan)
- Logarithmic functions
- Factorial calculations
- Statistical operations

## License

This project is open source and available under the MIT License. 