def division(a, b):
    """Function to divide two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    print("Division function called here")
    return a / b

def division_print(a, b):
    print("Division function called")
