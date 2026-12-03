# === Stage 15: История изменений ===
# Project: TailorOrders
class OrderChange:
    def __init__(self, field, old_value, new_value, changed_at):
        self.field = field
        self.old_value = old_value
        self.new_value = new_value
        self.changed_at = changed_at

    def __repr__(self):
        return f"OrderChange({self.field}: {self.old_value} -> {self.new_value} [{self.changed_at}])"


def create_change(order, field, new_value):
    old_value = order.__dict__.get(field, None)
    if old_value == new_value:
        return None
    change = OrderChange(field, old_value, new_value, datetime.now().isoformat())
    order.changes.append(change)
    return change


def get_field_history(order, field):
    return [c for c in order.changes if c.field == field]


def get_last_change(order, field):
    history = get_field_history(order, field)
    return history[-1] if history else None


def get_all_changes(order):
    return list(order.changes)


def format_changes(order):
    if not order.changes:
        return "Изменений не зафиксировано."
    lines = []
    for change in order.changes:
        lines.append(f"{change.changed_at}: {change.field} {change.old_value} -> {change.new_value}")
    return "\n".join(lines)


class Order:
    def __init__(self, client, product, deadline, status="new"):
        self.client = client
        self.product = product
        self.deadline = deadline
        self.status = status
        self.changes = []

    def update_status(self, new_status):
        create_change(self, "status", new_status)

    def update_deadline(self, new_deadline):
        create_change(self, "deadline", new_deadline)

    def update_client(self, new_client):
        create_change(self, "client", new_client)

    def update_product(self, new_product):
        create_change(self, "product", new_product)

    def __repr__(self):
        return f"Order(client={self.client}, product={self.product}, deadline={self.deadline}, status={self.status})"


if __name__ == "__main__":
    order = Order("Иванов", "Пальто", "2024-12-31")
    print(order)
    order.update_status("in_progress")
    order.update_status("in_progress")
    order.update_deadline("2024-12-25")
    print(format_changes(order))
    print(get_last_change(order, "status"))
    print(get_field_history(order, "status"))
