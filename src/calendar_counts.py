"""Received SS 1.34–39 integer cycle counts; not a calendar event predictor.
Use the existing source profile without fitted constants. See SANSKRIT_VERSES.md.
"""
from dataclasses import dataclass
from .astronomy_math import YUGA_REVOLUTIONS, YUGA_SAVANA_DAYS
from .units import rational, TURN

@dataclass(frozen=True)
class CycleCounts:
    lunar_months: int
    solar_months: int
    intercalary_months: int
    lunar_days: int
    omitted_tithis: int


def received_cycle_counts():
    """SS 1.35–39: count differences in the received yuga profile."""
    sun, moon = YUGA_REVOLUTIONS['sun'], YUGA_REVOLUTIONS['moon']
    lunar = moon-sun
    solar = 12*sun
    tithis = 30*lunar
    return CycleCounts(lunar, solar, lunar-solar, tithis, tithis-YUGA_SAVANA_DAYS)


def body_ahoratra(daily_motion_kala, rising_prana):
    """SS 2.59 arithmetic kernel; caller establishes source-specific motion and rising inputs.
    No inference of body-specific local rising time or physical day duration.
    Signed motion is an explicit engineering convention; result must be positive.
    """
    motion, rising = map(rational, (daily_motion_kala, rising_prana))
    result = TURN + motion*rising/1800
    if rising <= 0 or result <= 0:
        raise ValueError('positive rising interval and resulting duration required')
    return result
