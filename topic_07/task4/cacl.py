from operations import Operations


class Calculator:
    def __init__(self):
        self.ops = Operations()

    def run(self):
        while True:
            cmd = self.ops.get_operator()
            if cmd.lower() == "exit":
                break

            if not self.ops.is_valid(cmd):
                print("Invalid operator")
                continue

            a = self.ops.get_number("Enter first number: ")
            b = self.ops.get_number("Enter second number: ")
            print("Result:", self.ops.calculate(cmd, a, b))


if __name__ == "__main__":
    Calculator().run()