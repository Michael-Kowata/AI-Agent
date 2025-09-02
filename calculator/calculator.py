import sys
from pkg.calculator import Calculator

if __name__ == "__main__":
    if len(sys.argv) > 1:
        expression = sys.argv[1]
        calculator = Calculator()
        try:
            result = calculator.evaluate(expression)
            print(result)
        except ValueError as e:
            print(f"Error: {e}")
    else:
        print("Error: No expression provided.")