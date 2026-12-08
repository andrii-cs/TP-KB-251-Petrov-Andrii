from lab_04 import splitExpression
from lab_04 import toRPN
from lab_04 import calculateRPN


def test_splitExpression():
    assert splitExpression("3+4*2") == ["3", "+", "4", "*", "2"]
    assert splitExpression("12 + (3.5 - 1)") == ["12", "+", "(", "3.5", "-", "1", ")"]


def test_toRPN_simple():
    assert toRPN(["3", "+", "4"]) == ["3", "4", "+"]
    assert toRPN(splitExpression("3+4*2")) == ["3", "4", "2", "*", "+"]
    assert toRPN(splitExpression("(3+4)*2")) == ["3", "4", "+", "2", "*"]


def test_toRPN_example():
    rpn = toRPN(splitExpression("3 + 4 * 2 / (1 - 5) ^ 2"))
    assert rpn == ["3", "4", "2", "*", "1", "5", "-", "2", "^", "/", "+"]


def test_calculateRPN():
    assert calculateRPN(["3", "4", "+"]) == 7
    assert calculateRPN(["3", "4", "2", "*", "1", "5", "-", "2", "^", "/", "+"]) == 3.5


def test_full_expression():
    assert calculateRPN(toRPN(splitExpression("(2+3)*(7-2)"))) == 25
    assert calculateRPN(toRPN(splitExpression("10/4"))) == 2.5
    assert calculateRPN(toRPN(splitExpression("2.5*4-10/4"))) == 7.5


def test_errors():
    try:
        toRPN(splitExpression("(1+2"))
        assert False
    except ValueError:
        assert True

    try:
        calculateRPN(toRPN(splitExpression("5/0")))
        assert False
    except ValueError:
        assert True