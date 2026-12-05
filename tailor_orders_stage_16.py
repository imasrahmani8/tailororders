# === Stage 16: Общая сводка ===
# Project: TailorOrders
from collections import Counter
from datetime import datetime


class OrderSummary:
    def __init__(self, orders):
        self.orders = list(orders)
        self.total = len(self.orders)
        self.by_item = Counter(order.item for order in self.orders)
        self.recent = sorted(
            self.orders,
            key=lambda o: o.date,
            reverse=True,
        )[:5]

    def __len__(self):
        return self.total

    def top_items(self, limit=5):
        return self.by_item.most_common(limit)

    def latest(self, limit=5):
        return self.recent[:limit]

    def as_dict(self):
        return {
            "total": self.total,
            "by_item": dict(self.by_item),
            "recent": [
                {
                    "client": o.client,
                    "item": o.item,
                    "date": o.date,
                    "status": o.status,
                }
                for o in self.recent
            ],
        }


class Order:
    def __init__(self, client, item, date, status):
        self.client = client
        self.item = item
        self.date = date
        self.status = status


def build_summary(orders):
    return OrderSummary(orders)


if __name__ == "__main__":
    sample = [
        Order("Иванов", "Пальто", datetime(2024, 1, 10), "В пошиве"),
        Order("Петров", "Платье", datetime(2024, 1, 8), "Готово"),
        Order("Иванов", "Пальто", datetime(2024, 1, 7), "На примерке"),
        Order("Сидоров", "Костюм", datetime(2024, 1, 5), "Оплачено"),
        Order("Козлова", "Платье", datetime(2024, 1, 3), "В пошиве"),
    ]
    summary = build_summary(sample)
    print(f"Всего заказов: {summary.total}")
    print("По изделиям:", summary.top_items())
    print("Свежие:", summary.latest())
