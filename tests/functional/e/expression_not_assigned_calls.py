"""Tests for expression-not-assigned with calls-that-need-assignment."""
# pylint: disable=missing-function-docstring

import copy
import textwrap
from fractions import Fraction
from textwrap import dedent

FRACTION = Fraction(1, 3)
FRACTION.limit_denominator(10)  # [expression-not-assigned]
Fraction(2, 3).limit_denominator(10)  # [expression-not-assigned]
textwrap.dedent("  a")  # [expression-not-assigned]
dedent("  a")  # [expression-not-assigned]
"abc".replace("a", "b")  # [expression-not-assigned]
NAME = "x"
NAME.strip()  # [expression-not-assigned]

# Not configured
textwrap.indent("a", " ")
copy.copy([])
"abc".upper()

# The return value is used
SHORT = FRACTION.limit_denominator(10)
print(textwrap.dedent("  a"))
VALUES = [NAME.strip()]

# Same short name, but not the configured function

def replace(value):
    return value


replace(1)


def uninferable(text):
    text.strip()
    text.limit_denominator(10)
