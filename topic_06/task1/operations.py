import logging
import functions

logging.basicConfig(
    filename="calc.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    encoding="utf-8",
)

operations = {
    "+": functions.add,
    "-": functions.subtract,
    "*": functions.multiply,
    "/": functions.divide,
}

def get_operator():
    op = input("Enter operator (+, -, *, /) or 'exit' to quit: ")
    logging.info("Operator entered: %s", op)
    return op

def get_number(prompt):
    while True:
        value = input(prompt)
        try:
            number = float(value)
            logging.info("Number entered: %s", number)
            return number
        except ValueError:
            logging.warning("Invalid number entered: %s", value)
            print("Invalid number, try again")

def calculate(op, a, b):
    result = operations[op](a, b)
    logging.info("Operation: %s %s %s = %s", a, op, b, result)
    return result