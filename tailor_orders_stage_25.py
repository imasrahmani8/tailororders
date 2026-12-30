# === Stage 25: Сравнение периодов ===
# Project: TailorOrders
from datetime import date, timedelta

__all__ = ["compare_periods", "PeriodComparison"]


class PeriodComparison:
    def __init__(self, name, start, end):
        self.name = name
        self.start = start
        self.end = end

    @property
    def duration(self):
        return (self.end - self.start).days


def compare_periods(periods):
    if not periods:
        return PeriodComparison("empty", date.today(), date.today())

    start = min(p.start for p in periods)
    end = max(p.end for p in periods)
    comparison = PeriodComparison(f"union: {periods[0].name}", start, end)

    comparison.total_days = comparison.duration
    comparison.overlap_days = _overlap_days(periods)
    comparison.gaps = _gaps(periods)
    comparison.covers_all = _covers_all(periods, start, end)

    return comparison


def _overlap_days(periods):
    sorted_periods = sorted(periods, key=lambda p: p.start)
    if not sorted_periods:
        return 0

    overlap_start = sorted_periods[0].start
    overlap_end = sorted_periods[0].end
    total_overlap = 0

    for period in sorted_periods[1:]:
        if period.start < overlap_end:
            overlap_end = max(overlap_end, period.end)
            total_overlap += (overlap_end - overlap_start).days
            overlap_start = period.start

    return max(0, total_overlap)


def _gaps(periods):
    sorted_periods = sorted(periods, key=lambda p: p.start)
    gaps = []

    for i in range(1, len(sorted_periods)):
        previous = sorted_periods[i - 1]
        current = sorted_periods[i]
        if current.start > previous.end:
            gap = timedelta(days=(current.start - previous.end).days)
            gaps.append({"from": previous.end, "to": current.start, "days": gap.days})

    return gaps


def _covers_all(periods, start, end):
    coverage = 0
    current = start
    for period in sorted(periods, key=lambda p: p.start):
        if period.start < current:
            current = period.start
        if period.end > current:
            current = period.end
        if current >= end:
            return True
    return current >= end
