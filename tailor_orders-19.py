# === Stage 19: Аномальные значения ===
# Project: TailorOrders
import math


def median(values):
    ordered = sorted(values)
    n = len(ordered)
    if n == 0:
        return None
    if n % 2 == 1:
        return ordered[n // 2]
    return (ordered[n // 2 - 1] + ordered[n // 2]) / 2.0


def mean(values):
    if not values:
        return None
    return sum(values) / len(values)


def standard_deviation(values, average):
    if not values:
        return None
    variance = sum((value - average) ** 2 for value in values) / len(values)
    return math.sqrt(variance)


def detect_outliers(order_values):
    if not order_values:
        return []
    average = mean(order_values)
    spread = standard_deviation(order_values, average)
    if spread == 0:
        return []
    lower_bound = average - 3 * spread
    upper_bound = average + 3 * spread
    outliers = []
    for index, value in enumerate(order_values):
        if value < lower_bound or value > upper_bound:
            outliers.append((index, value))
    return outliers


def summarize_outliers(order_values):
    if not order_values:
        return {"median": None, "average": None, "deviation": None, "outliers": []}
    average = mean(order_values)
    spread = standard_deviation(order_values, average)
    return {
        "median": median(order_values),
        "average": average,
        "deviation": spread,
        "outliers": detect_outliers(order_values),
    }
