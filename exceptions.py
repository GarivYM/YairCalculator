# exceptions.py
class CalculationError(Exception):
    """Base class for all expression-related rules."""


class ExpressionSyntaxError(Exception):
    """Base class for all expression-related rules."""
    pass


class TildaError(ExpressionSyntaxError):
    pass


class UnFamiliarError(ExpressionSyntaxError):
    pass


class NotUnaryError(ExpressionSyntaxError):
    pass


class NotValidUnaryError(ExpressionSyntaxError):
    pass


class NegativeFactorialError(CalculationError):
    pass


class EmptyParenthesesError(ExpressionSyntaxError):
    pass


class LonelyParenthesesError(ExpressionSyntaxError):
    pass


class UnFamiliarParenthesesError(ExpressionSyntaxError):
    pass


class UndefinedExpressionError(CalculationError):
    pass


class OperatorsOrderError(ExpressionSyntaxError):
    pass


class SpaceError(ExpressionSyntaxError):
    pass


class CountDigitNegativeError(CalculationError):
    pass


class DecimalFactorialError(CalculationError):
    pass


class DecimalPointError(ExpressionSyntaxError):
    pass


class ToBigError(CalculationError):
    pass
