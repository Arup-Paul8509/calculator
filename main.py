from utils.addition import addition
from utils.division import division
from utils.subtraction import subtraction
from utils.multiplication import multiplication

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

    # Example usage of the subtraction function
    minuend = 10
    subtrahend = 5
    subtraction_result = subtraction(minuend, subtrahend)
    print(f"The result of subtracting {subtrahend} from {minuend} is: {subtraction_result}")

    # Example usage of the multiplication function
    factor1 = 10
    factor2 = 5
    multiplication_result = multiplication(factor1, factor2)
    print(f"The result of multiplying {factor1} and {factor2} is: {multiplication_result}")

if __name__ == "__main__":
    main()