priority = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}


def splitExpression(expression):
    tokens = []
    number = ""
    for symbol in expression:
        if symbol.isdigit() or symbol == ".":
            number += symbol
        else:
            if number != "":
                tokens.append(number)
                number = ""
            if symbol in priority or symbol in "()":
                tokens.append(symbol)
            elif symbol != " ":
                raise ValueError("Unknown symbol: " + symbol)
    if number != "":
        tokens.append(number)
    return tokens


def toRPN(tokens):
    output = []
    stack = []
    for token in tokens:
        if token in priority:
            while len(stack) > 0 and stack[-1] != "(" and priority[stack[-1]] >= priority[token]:
                output.append(stack.pop())
            stack.append(token)
        elif token == "(":
            stack.append(token)
        elif token == ")":
            while len(stack) > 0 and stack[-1] != "(":
                output.append(stack.pop())
            if len(stack) == 0:
                raise ValueError("Brackets are not balanced")
            stack.pop()
        else:
            output.append(token)
    while len(stack) > 0:
        if stack[-1] == "(":
            raise ValueError("Brackets are not balanced")
        output.append(stack.pop())
    return output


def calculateRPN(rpn):
    stack = []
    for token in rpn:
        if token in priority:
            if len(stack) < 2:
                raise ValueError("Wrong expression")
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            elif token == "/":
                if b == 0:
                    raise ValueError("Division by zero")
                stack.append(a / b)
            elif token == "^":
                stack.append(a ** b)
        else:
            stack.append(float(token))
    if len(stack) != 1:
        raise ValueError("Wrong expression")
    return stack[0]


def main():
    while True:
        expression = input("Enter expression (or 'exit' to quit): ")
        if expression == "exit":
            break
        try:
            rpn = toRPN(splitExpression(expression))
            print("RPN: " + " ".join(rpn))
            print("Result: " + str(calculateRPN(rpn)))
        except ValueError as error:
            print("Error: " + str(error))


if __name__ == "__main__":
    main()