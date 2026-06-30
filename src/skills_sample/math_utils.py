def add(a, b):
    """Return the sum of a and b."""
    return a + b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def subtract(a, b):
    """Return a minus b."""
    return a - b


def divide(a, b):
    """Divide a by b. Raises ValueError on division by zero."""
    if b == 0:
        raise ValueError("division by zero")
    return a / b


def is_even(n):
    """Return True if n is even, False otherwise."""
    return int(n) % 2 == 0


def safe_divide(a, b, fallback=None):
    """Attempt to divide a by b; return fallback on error."""
    try:
        return divide(a, b)
    except Exception:
        return fallback
