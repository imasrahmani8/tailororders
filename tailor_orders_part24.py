# === Stage 24: Прогноз сроков ===
# Project: TailorOrders
import statistics
from datetime import date, timedelta


def forecast_next_deadline(order):
    """Прогноз следующего срока заказа на основе предыдущих интервалов.

    Использует медиану последовательности задержек между фактическими
    датами этапов пошива. Если данных недостаточно, возвращается дата
    на основе среднего интервала с запасом.
    """
    intervals = _extract_intervals(order)

    if not intervals:
        return None

    base = _latest_known_date(order)

    if len(intervals) >= 3:
        return base + timedelta(days=statistics.median(intervals))

    if len(intervals) == 1:
        return base + timedelta(days=intervals[0])

    return base + timedelta(days=intervals[0] * 2)


def _extract_intervals(order):
    """Извлекает интервалы между этапами пошива из истории заказа."""
    stages = order.get_stages()
    intervals = []

    for i in range(1, len(stages)):
        try:
            delta = stages[i].date - stages[i - 1].date
            intervals.append(delta.days)
        except (AttributeError, TypeError):
            continue

    return intervals


def _latest_known_date(order):
    """Возвращает последнюю известную дату из истории этапов."""
    stages = order.get_stages()
    if not stages:
        return date.today()

    latest = max(s.date for s in stages if s.date)
    return latest or date.today()
