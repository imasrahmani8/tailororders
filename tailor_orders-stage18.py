# === Stage 18: Месячный отчёт ===
# Project: TailorOrders
from collections import defaultdict


class MonthReport:
    def __init__(self, orders, previous_orders):
        self.orders = orders
        self.previous_orders = previous_orders

    def _group_by(self, collection, key):
        grouped = defaultdict(list)
        for order in collection:
            grouped[key(order)].append(order)
        return grouped

    def summary(self):
        total = len(self.orders)
        statuses = defaultdict(int)
        for order in self.orders:
            statuses[order.status] += 1
        return {
            "total_orders": total,
            "by_status": dict(statuses),
        }

    def compare_status(self, previous):
        current = self.summary()["by_status"]
        previous_status = previous.summary()["by_status"]
        comparison = {}
        for status, count in current.items():
            previous_count = previous_status.get(status, 0)
            comparison[status] = {
                "current": count,
                "previous": previous_count,
                "delta": count - previous_count,
            }
        for status, count in previous_status.items():
            if status not in current:
                comparison[status] = {
                    "current": 0,
                    "previous": count,
                    "delta": -count,
                }
        return comparison


def format_report(report):
    lines = []
    summary = report.summary()
    lines.append("Месячный отчёт")
    lines.append("=" * 40)
    lines.append(f"Всего заказов: {summary['total_orders']}")
    for status, count in summary["by_status"].items():
        lines.append(f"  {status}: {count}")
    comparison = report.compare_status(report.previous_orders)
    lines.append("")
    lines.append("Сравнение с прошлым месяцем")
    lines.append("-" * 40)
    for status, data in comparison.items():
        lines.append(
            f"  {status}: {data['previous']} -> {data['current']} "
            f"(изменение: {data['delta']:+d})"
        )
    return "\n".join(lines)


if __name__ == "__main__":
    sample_orders = [
        {"client": "Иванов", "item": "Пальто", "deadline": "2024-06-10", "status": "shipped"},
        {"client": "Петров", "item": "Платье", "deadline": "2024-06-15", "status": "in_progress"},
        {"client": "Сидоров", "item": "Костюм", "deadline": "2024-06-20", "status": "paid"},
        {"client": "Козлова", "item": "Юбка", "deadline": "2024-06-25", "status": "in_progress"},
    ]
    sample_previous = [
        {"client": "Иванов", "item": "Пальто", "deadline": "2024-05-10", "status": "shipped"},
        {"client": "Петров", "item": "Платье", "deadline": "2024-05-15", "status": "in_progress"},
        {"client": "Сидоров", "item": "Костюм", "deadline": "2024-05-20", "status": "in_progress"},
    ]
    report = MonthReport(sample_orders, sample_previous)
    print(format_report(report))
