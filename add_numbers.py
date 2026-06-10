def add_two_numbers(num1, num2):
    """
    Function to add two numbers and return the result.
    
    Args:
        num1: First number
        num2: Second number
    
    Returns:
        The sum of num1 and num2
    """
    return num1 + num2


# Example usage
if __name__ == "__main__":
    # Get input from user
    number1 = float(input("Enter first number: "))
    number2 = float(input("Enter second number: "))
    
    # Calculate sum
    result = add_two_numbers(number1, number2)
    
    # Display result
    print(f"The sum of {number1} and {number2} is: {result}")
