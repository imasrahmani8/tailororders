# === Stage 17: Недельный отчёт ===
# Project: TailorOrders
import datetime
import collections


class Order:
    def __init__(self, client, product, due_date, status):
        self.client = client
        self.product = product
        self.due_date = due_date
        self.status = status


class Fitting:
    def __init__(self, order, date, notes):
        self.order = order
        self.date = date
        self.notes = notes


def weekly_report(fittings, now=None):
    if now is None:
        now = datetime.date.today()
    start = now - datetime.timedelta(weeks=1)
    end = now
    counts = collections.Counter()
    details = []
    for fitting in fittings:
        if start <= fitting.date <= end:
            counts[fitting.order.status] += 1
            details.append(
                fitting.date.isoformat() + " " + fitting.order.client
                + " / " + fitting.order.product
                + " / " + fitting.order.status
            )
    lines = ["Недельный отчёт по примеркам:", ""]
    lines.append("Дата\tСтатус\tКол-во")
    lines.append("-" * 40)
    for status in ("Ожидание", "В работе", "Готов", "Отменён"):
        if counts[status]:
            lines.append(datetime.date.today().isoformat() + "\t" + status + "\t" + str(counts[status]))
    lines.append("")
    if details:
        lines.append("Примерки за неделю:")
        for line in details:
            lines.append("  - " + line)
    else:
        lines.append("Примерок за неделю: 0")
    return "\n".join(lines)


if __name__ == "__main__":
    order1 = Order("Иванов", "Пальто", datetime.date(2025, 3, 10), "В работе")
    order2 = Order("Петров", "Платье", datetime.date(2025, 3, 12), "Готов")
    fittings = [
        Fitting(order1, datetime.date(2025, 3, 5), "Мерки"),
        Fitting(order2, datetime.date(2025, 3, 6), "Проба"),
        Fitting(order1, datetime.date(2025, 2, 20), "Раньше недели"),
    ]
    print(weekly_report(fittings))
