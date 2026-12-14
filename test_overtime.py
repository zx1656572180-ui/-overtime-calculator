from overtime import Segment, counted_overtime_hours, overtime_pay


def hm(h, m=0):
    return h * 60 + m


def test_full_evening():
    # Present 17:00-20:00 without leaving: 6 half-hour segments = 3h.
    assert counted_overtime_hours([Segment(hm(17), hm(20))]) == 3.0


def test_leave_and_return_voids_segment():
    # Out 17:00, back 17:05, out 17:40: first segment broken, second incomplete.
    segs = [Segment(hm(13), hm(17)), Segment(hm(17, 5), hm(17, 40))]
    assert counted_overtime_hours(segs) == 0.0


def test_partial_tail_not_counted():
    assert counted_overtime_hours([Segment(hm(17), hm(18, 29))]) == 1.0
    assert counted_overtime_hours([Segment(hm(17), hm(17, 45))]) == 0.5


def test_pay():
    # 2660 base, 1h weekday: 2660/21.75/8*1.5 = 22.93
    assert overtime_pay(1, 2660, 1.5) == 22.93
    assert overtime_pay(8, 2660, 2.0) == 244.6
