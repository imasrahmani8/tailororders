# === Stage 13: Статусы записей ===
# Project: TailorOrders
ORDER_STATUS = (
    ("new", "новый"),
    ("measured", "измерения сделаны"),
    ("cutting", "пошив начат"),
    ("construction", "конструирование"),
    ("first_fitting", "первая примерка"),
    ("adjustment", "подбор"),
    ("second_fitting", "вторая примерка"),
    ("finishing", "окончание работ"),
    ("ready", "готов к выдаче"),
    ("paid", "оплачен"),
    ("cancelled", "отменён"),
)

STATUS_LABELS = dict((s, l) for s, l in ORDER_STATUS)

ALLOWED_TRANSITIONS = {
    "new": {"measured"},
    "measured": {"cutting", "construction", "cancelled"},
    "cutting": {"construction", "cancelled"},
    "construction": {"first_fitting", "cancelled"},
    "first_fitting": {"adjustment", "cancelled"},
    "adjustment": {"second_fitting", "cancelled"},
    "second_fitting": {"finishing", "cancelled"},
    "finishing": {"ready", "cancelled"},
    "ready": {"paid", "cancelled"},
    "paid": {"cancelled"},
    "cancelled": set(),
}


def is_transition_allowed(current, target):
    return target in ALLOWED_TRANSITIONS.get(current, set())


def next_statuses(status):
    return sorted(ALLOWED_TRANSITIONS.get(status, set()))


def status_label(status):
    return STATUS_LABELS.get(status, status)
