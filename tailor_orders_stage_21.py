# === Stage 21: Топ записей ===
# Project: TailorOrders
def top_n_orders(orders, key, n):
    return sorted(orders, key=lambda o: o.get(key, 0), reverse=True)[:n]
