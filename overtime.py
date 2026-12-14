"""Overtime pay calculator for shift workers.

Counts overtime in fixed half-hour segments after the regular shift ends,
a common rule in Chinese manufacturing workplaces: only complete,
uninterrupted half-hour segments count.
"""
from dataclasses import dataclass


@dataclass
class Segment:
    """One uninterrupted presence interval, in minutes from midnight."""
    start: int
    end: int


def counted_overtime_hours(segments, shift_end=17 * 60, segment_minutes=30):
    """Return counted overtime hours.

    A fixed segment [shift_end + k*30, shift_end + (k+1)*30) counts only
    if the worker was present for the whole segment without leaving.
    """
    if not segments:
        return 0.0
    last = max(s.end for s in segments)
    counted = 0
    t = shift_end
    while t + segment_minutes <= last:
        seg_end = t + segment_minutes
        if any(s.start <= t and s.end >= seg_end for s in segments):
            counted += 1
        t = seg_end
    return counted * segment_minutes / 60


def hourly_rate(monthly_base, paid_days=21.75, hours_per_day=8):
    return monthly_base / paid_days / hours_per_day


def overtime_pay(hours, monthly_base, multiplier=1.5):
    """multiplier: 1.5 weekday extension, 2.0 rest day, 3.0 statutory holiday."""
    return round(hours * hourly_rate(monthly_base) * multiplier, 2)


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser(description="Overtime pay calculator")
    p.add_argument("--base", type=float, required=True, help="monthly overtime base (CNY)")
    p.add_argument("--hours", type=float, required=True, help="counted overtime hours")
    p.add_argument("--multiplier", type=float, default=1.5)
    a = p.parse_args()
    print(f"{overtime_pay(a.hours, a.base, a.multiplier):.2f} CNY")
