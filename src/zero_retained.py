"""Bounded working profile for LIL 45–47, not general zero division.

The initial quantity remains available in an explicitly named trace. Only
scaling the retained quantity and adding its own fractional share are
supported; no conversion from an ordinary zero or arbitrary expression.
"""
from dataclasses import dataclass
from fractions import Fraction
from .units import rational

@dataclass(frozen=True)
class RetainedZeroTrace:
    original: Fraction
    coefficient: Fraction=Fraction(1)

    def __post_init__(self):
        object.__setattr__(self,'original',rational(self.original))
        object.__setattr__(self,'coefficient',rational(self.coefficient))

    @property
    def displayed_zero(self): return Fraction(0)

    def add_own_share(self, share):
        return RetainedZeroTrace(self.original,self.coefficient*(1+rational(share)))

    def scale(self, multiplier):
        return RetainedZeroTrace(self.original,self.coefficient*rational(multiplier))

    def restore_prescribed_sequence(self):
        return self.original*self.coefficient


def solve_retained_example(target):
    """LIL-047: retain zero multiplier, add own half, triple, restore."""
    x=rational(target)/Fraction(9,2)
    trace=RetainedZeroTrace(x).add_own_share('1/2').scale(3)
    if trace.restore_prescribed_sequence()!=rational(target): raise ArithmeticError('trace mismatch')
    return x,trace
