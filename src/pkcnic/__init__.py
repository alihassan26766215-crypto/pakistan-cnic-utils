"""pkcnic - small helpers for Pakistani CNIC numbers."""
import re

__version__ = "0.1.0"
__all__ = ["clean", "is_valid", "format_cnic", "gender", "mask"]

_DIGITS = re.compile(r"\D")


def clean(value):
    """Remove everything except digits. clean('35202-1234567-1') -> '3520212345671'."""
    return _DIGITS.sub("", str(value))


def is_valid(value):
    """True if the value has exactly 13 digits (dashes/spaces are ignored)
    and does not start with 0 or consist of one repeated digit."""
    digits = clean(value)
    if len(digits) != 13:
        return False
    if digits[0] == "0":
        return False
    if len(set(digits)) == 1:
        return False
    return True


def format_cnic(value):
    """Return CNIC as XXXXX-XXXXXXX-X. Raises ValueError if invalid."""
    if not is_valid(value):
        raise ValueError("Invalid CNIC: %r" % (value,))
    d = clean(value)
    return "%s-%s-%s" % (d[:5], d[5:12], d[12])


def gender(value):
    """Return 'male' (last digit odd) or 'female' (last digit even)."""
    d = clean(format_cnic(value))
    return "male" if int(d[-1]) % 2 == 1 else "female"


def mask(value, visible=4):
    """Hide most digits for safe display: '*****-*******-1'. Keeps last `visible` digits."""
    d = clean(format_cnic(value))
    hidden = len(d) - visible
    masked = "*" * hidden + d[hidden:]
    return "%s-%s-%s" % (masked[:5], masked[5:12], masked[12])
