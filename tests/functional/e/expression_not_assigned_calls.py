"""Tests for expression-not-assigned with calls-that-need-assignment."""
# pylint: disable=missing-function-docstring,missing-class-docstring,reimported

import copy
import textwrap
import textwrap as tw
from fractions import Fraction
from textwrap import dedent
from textwrap import dedent as dd

FRACTION = Fraction(1, 3)
FRACTION.limit_denominator(10)  # [expression-not-assigned]
Fraction(2, 3).limit_denominator(10)  # [expression-not-assigned]
textwrap.dedent("  a")  # [expression-not-assigned]
tw.dedent("  a")  # [expression-not-assigned]
dedent("  a")  # [expression-not-assigned]
dd("  a")  # [expression-not-assigned]
"abc".replace("a", "b")  # [expression-not-assigned]
str.replace("abc", "a", "b")  # [expression-not-assigned]
NAME = "x"
NAME.strip()  # [expression-not-assigned]
NAME.strip().strip()  # [expression-not-assigned]
sorted([2, 1])  # [expression-not-assigned]


class Text(str):
    def inherited(self):
        self.strip()  # [expression-not-assigned]
        super().strip()  # [expression-not-assigned]

    @classmethod
    def build(cls):
        return cls()

    @staticmethod
    def default():
        return "x"


Text.build()  # [expression-not-assigned]
Text.default()  # [expression-not-assigned]

# Not configured
textwrap.indent("a", " ")
copy.copy([])
"abc".upper()
Fraction(1, 2)

# The return value is used
SHORT = FRACTION.limit_denominator(10)
print(textwrap.dedent("  a"))
VALUES = [NAME.strip()]

# The only statement of a try body is there for the exception it can raise
try:
    NAME.replace(1, 2)
except TypeError:
    pass

try:
    NAME.replace("x", "y")  # [expression-not-assigned]
    print(NAME)
except TypeError:
    pass

# Same short name, but not the configured function

def replace(value):
    return value


replace(1)


def uninferable(text):
    text.strip()
    text.limit_denominator(10)
