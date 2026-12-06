import logging
import operations

logging.info("Program started")

while True:
    cmd = operations.get_operator()
    if cmd.lower() == "exit":
        logging.info("Program finished")
        break

    if cmd not in operations.operations:
        logging.warning("Invalid operator: %s", cmd)
        print("Invalid operator")
        continue

    a = operations.get_number("Enter first number: ")
    b = operations.get_number("Enter second number: ")
    print("Result:", operations.calculate(cmd, a, b))