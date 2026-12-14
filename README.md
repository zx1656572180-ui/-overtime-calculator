# overtime-calculator

A small, dependency-free Python tool that calculates overtime pay the way
many Chinese manufacturing workplaces actually count it:

- Overtime after the regular shift is counted in **fixed half-hour segments**.
- A segment only counts if you were present for the **whole segment**
  without leaving in between.
- Pay uses a configurable monthly base, the standard 21.75 paid days,
  and the statutory multipliers: **1.5x** weekday extension,
  **2x** rest day, **3x** statutory holiday.

Built from real shift-work bookkeeping: factory workers often have to
reconcile gate/attendance records against payslips by hand, and the
segment rule is exactly where the money quietly disappears.

## Usage

```bash
python3 overtime.py --base 2660 --hours 9.5 --multiplier 1.5
# 217.84 CNY
```

Or as a library:

```python
from overtime import Segment, counted_overtime_hours, overtime_pay

segments = [Segment(17*60, 20*60)]          # present 17:00-20:00
hours = counted_overtime_hours(segments)    # 3.0
pay = overtime_pay(hours, monthly_base=2660, multiplier=1.5)
```

## Tests

```bash
python3 -m pytest test_overtime.py
# or without pytest:
python3 -c "import test_overtime as t; [getattr(t,n)() for n in dir(t) if n.startswith('test_')]"
```

## License

MIT
