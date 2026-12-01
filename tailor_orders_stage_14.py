# === Stage 14: Смена статуса ===
# Project: TailorOrders
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from enum import Enum
from typing import Optional


class OrderStatus(Enum):
    NEW = "new"
    MEASUREMENTS = "measurements"
    PATTERN = "pattern"
    CUTTING = "cutting"
    SEWING = "sewing"
    FINISHING = "finishing"
    FIRST_FITTING = "first_fitting"
    SECOND_FITTING = "second_fitting"
    DELIVERY = "delivery"
    PAID = "paid"
    CANCELLED = "cancelled"


@dataclass
class Order:
    client: str
    item: str
    deadline: Optional[date]
    status: OrderStatus = OrderStatus.NEW
    notes: str = ""

    def transition(self, to_status: OrderStatus, reason: str) -> None:
        if self.status == to_status:
            raise ValueError(f"Заказ уже в статусе {to_status.value}")
        if to_status == OrderStatus.CANCELLED and self.status not in (
            OrderStatus.NEW,
            OrderStatus.MEASUREMENTS,
        ):
            raise ValueError(
                "Отмена доступна только на этапе 'новый' или 'мерки'"
            )
        self.status = to_status
        self.notes = reason


@dataclass
class Fitting:
    order_id: str
    date: date
    comments: str = ""


def build_order(
    client: str,
    item: str,
    deadline: Optional[date],
    status: OrderStatus = OrderStatus.NEW,
    notes: str = "",
) -> Order:
    return Order(
        client=client,
        item=item,
        deadline=deadline,
        status=status,
        notes=notes,
    )


def advance_order(order: Order, to_status: OrderStatus, reason: str) -> Order:
    if to_status not in OrderStatus:
        raise ValueError(f"Неизвестный статус: {to_status}")
    order.transition(to_status, reason)
    return order


def fit(order: Order, date_: date, comments: str = "") -> Fitting:
    return Fitting(
        order_id=order.client,
        date=date_,
        comments=comments,
    )
