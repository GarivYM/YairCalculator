# exceptions.py
class ValidationError(Exception):
    """Base class for all age-related rules."""
    pass
class TildaError(ValidationError):
    pass
class UnFamiliarError(ValidationError):
    pass
class NotUnaryError(ValidationError):
    pass
