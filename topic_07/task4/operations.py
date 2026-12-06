from functions import Functions


class Operations:
    def __init__(self):
        self.operations = {
            "+": Functions.add,
            "-": Functions.subtract,
            "*": Functions.multiply,
            "/": Functions.divide,
        }

    def is_valid(self, op):
        return op in self.operations

    def get_operator(self):
        return input("Enter operator (+, -, *, /) or 'exit' to quit: ")

    def get_number(self, prompt):
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Invalid number, try again")

    def calculate(self, op, a, b):
        return self.operations[op](a, b)