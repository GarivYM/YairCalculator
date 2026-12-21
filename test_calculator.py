import pytest
from main import calc_expression, binary_operators, unary_operators


def evaluate(expr: str):
    return calc_expression(expr, (unary_operators, binary_operators))


@pytest.mark.parametrize("invalid_expr", [
    "2*^3",
    "hello world",
    "",
    "   \t\n  ",
    "!5 + 3",
    "3 + ~",
    "~~4",
    "((3 + 2) * 4",
])
def test_invalid_inputs(invalid_expr):
    with pytest.raises(Exception):
        evaluate(invalid_expr)


@pytest.mark.parametrize("expr, expected", [
    ("4 + 5", 9),
    ("10 - 3", 7),
    ("-7 + 2", -5),
    ("4 * -3", -12),
    ("3 * 4", 12),
    ("15 / 2", 7.5),
    ("2 ^ 3", 8),
    ("17 % 5", 2),
    ("10 $ 4", 10),
    ("10 & 4", 4),
    ("10 @ 4", 7),
    ("~8", -8),
    ("4!", 24),
    ("49#", 13),
    ("(2 + 3) * 4", 20),
])
def test_simple_expressions(expr, expected):
    assert evaluate(expr) == pytest.approx(expected)


@pytest.mark.parametrize("expr, expected", [
    ("((5!# @ 12) ^ 2 - (99## $ 14 & 8)) * --2 + ~(15#) / (3! - 4)", 93.5),
    ("   ( 12 + 8 ) * 3 - ( 45 / 9 ) + 2 ^ 4   ", 71),
    ("((100 @ 50) $ (30 & 90)) + 4! - (123# * 2)", 87),
    ("~(12 + 8) + (5 ^ 2 - 10) * 3 - (18 / 6)", 22),
    ("((3 + 5) * (2 + 4)) / (16 - 4) + 7 % 4", 7),
    ("100 - ((20 + 30) @ (10 + 50)) + (3! * 2)", 57),
    ("(4! + 6) / (15 % 9) + (8 $ 12 & 10) ^ 2", 105),
    ("   2 ^ (1 + 2) * (10 - 4) + (88# @ 4)   ", 58),
    ("((7 * 6) - (3! + 6)) / (2 ^ 3 - 3) + 19#", 16),
    ("~(4 * 5) + ((30 @ 10) * 2) - (25 % 7) + 1", 17),
    ("((15 $ 9) & (20 @ 8)) + (4! / 8) - 2 ^ 2", 13),
    ("(50 / 2 + 15) @ (10 * 3 - 10) + (77# - 4)", 40),
    ("((2 + 3) ^ 2 - 10) * (18 / (3 + 6)) + 5!", 150),
    ("   1000 / (5 * 4) + (12 $ 25) - (9 & 3) * 2", 69),
    ("((8 + 4) @ (20 - 8)) ^ 2 - (4! + 20) * 2", 56),
    ("~(3! + 4) * (2 - 5) + (36 / (2 + 4)) * 3", 48),
    ("((99# + 1) / 2) ^ 2 - (14 $ 19) + (6 & 11)", 77.25),
    ("(3 ^ 3 + 3) / (10 @ 20) + (45 % 8) * 3!", 32),
    ("((12 * 3) - (4! + 2)) * (15 @ 5) / 10 + 9", 19),
    ("   (2 ^ 4 + 4) * (3! - 1) - (81# @ 11) * 2", 80),
])
def test_complex_expressions(expr, expected):
    assert len(expr) >= 20
    assert evaluate(expr) == pytest.approx(expected)


@pytest.mark.parametrize("expr, expected", [
    ("20 / 4 * 2", 10),
    ("10 - 3 + 2", 9),
    ("---5", -5),
    ("----5", 5),
    ("5 - --2", 3),
    ("~(4!)", -24),
    ("(((2 + 3) * 2) - 4)", 6),
])
def test_edge_cases_valid(expr, expected):
    assert evaluate(expr) == pytest.approx(expected)


@pytest.mark.parametrize("invalid_edge_expr", [
    "10 / 0",
    "10 / (3! - 6)",
    "10 % 0",
    "(-4)!",
    "~3!",
    "3.5!",
    "~15#",
    "(-9) ^ 0.5",
    "0 ^ -2",
])
def test_edge_cases_errors(invalid_edge_expr):
    with pytest.raises(Exception):
        evaluate(invalid_edge_expr)
