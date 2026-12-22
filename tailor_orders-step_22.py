# === Stage 22: Расход ткани ===
# Project: TailorOrders
def estimate_fabric_for_jacket(measurements, model="classic") -> float:
    """Рассчитывает примерный расход ткани на пиджак по меркам и модели."""
    chest = measurements.get("грудь", 0.0)
    length = measurements.get("длина", 0.0)
    if model == "sport":
        length *= 1.1
    return 2 * chest * length * 1.2 + 0.5


def estimate_fabric_for_dress(measurements, model="classic") -> float:
    """Рассчитывает примерный расход ткани на платье по меркам и модели."""
    bust = measurements.get("обхват_груди", 0.0)
    hem = measurements.get("обхват_пояса", 0.0)
    length = measurements.get("длина", 0.0)
    if model == "ball":
        length *= 1.4
        hem *= 1.3
    return (bust + hem) / 2 * length * 1.5 + 0.8


def estimate_fabric_for_pants(measurements) -> float:
    """Рассчитывает примерный расход ткани на брюки по меркам."""
    waist = measurements.get("обхват_пояса", 0.0)
    length = measurements.get("длина", 0.0)
    return waist * length * 2.0 + 0.6


def estimate_fabric_for_skirt(measurements, model="classic") -> float:
    """Рассчитывает примерный расход ткани на юбку по меркам и модели."""
    waist = measurements.get("обхват_пояса", 0.0)
    length = measurements.get("длина", 0.0)
    if model == "ball":
        length *= 1.5
        waist *= 1.2
    return waist * length * 1.8 + 0.7
