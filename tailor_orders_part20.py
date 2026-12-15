# === Stage 20: Серии по дням ===
# Project: TailorOrders
def _generate_date_range(start, end):
    """Генерирует список подряд идущих дат от start до end включительно."""
    from datetime import timedelta
    if end < start:
        return []
    return list(
        (start + timedelta(days=i)).date()
        for i in range((end - start).days + 1)
    )


def _parse_date(value):
    """Парсит дату из строки в объект date, возвращая None при ошибке."""
    from datetime import datetime
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, str):
        try:
            return datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError:
            return None
    return None


def calculate_series_between_actions(orders, action_before, action_after):
    """Возвращает список заказов, между действиями action_before и action_after
    по которым есть записи в их связанных примерках."""
    from collections import defaultdict

    events = defaultdict(list)
    for order in orders:
        for fitting in getattr(order, "fittings", []):
            date = _parse_date(getattr(fitting, "date", None))
            if date is not None:
                events[date].append((order, fitting))

    keys = sorted(events.keys())
    result = []
    for i in range(len(keys) - 1):
        window_start = keys[i]
        window_end = keys[i + 1]
        if (
            action_before in {e[1].action for e in events[window_start]}
            and action_after in {e[1].action for e in events[window_end]}
        ):
            result.extend(order for order, _ in events[window_start])
            result.extend(order for order, _ in events[window_end])
    return result


def calculate_series_by_count(orders, min_actions, max_actions):
    """Возвращает список заказов, у которых число действий на примерках
    лежит в диапазоне [min_actions, max_actions] включительно."""
    from collections import Counter

    counts = Counter()
    for order in orders:
        for fitting in getattr(order, "fittings", []):
            counts[fitting.action] += 1

    result = []
    for order in orders:
        actions = getattr(order, "fittings", [])
        if len(actions) >= min_actions and len(actions) <= max_actions:
            result.append(order)
    return result


def calculate_series_by_status_change(orders):
    """Возвращает список заказов, у которых зафиксировано изменение статуса
    по сравнению с предыдущим шагом пошива."""
    from collections import defaultdict

    order_status = {}
    for order in orders:
        order_status[order] = getattr(order, "status", None)

    result = []
    for order in orders:
        current = order_status.get(order)
        if current is not None and current != getattr(order, "prev_status", None):
            result.append(order)
    return result
