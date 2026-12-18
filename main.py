from utils.addition import addition
from utils.division import division

def main():
    # Example usage of the addition function
    num1 = 10
    num2 = 5
    sum_result = addition(num1, num2)
    print(f"The sum of {num1} and {num2} is: {sum_result}")

    # Example usage of the division function
    dividend = 20
    divisor = 4
    division_result = division(dividend, divisor)
    print(f"The result of dividing {dividend} by {divisor} is: {division_result}")

if __name__ == "__main__":
    main()