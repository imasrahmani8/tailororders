# === Stage 26: Календарная сетка ===
# Project: TailorOrders
def render_month_grid(year: int, month: int, fittings: list) -> str:
    days_in_month = calendar.monthrange(year, month)[1]
    first_weekday = calendar.monthrange(year, month)[0]
    headers = "  ".join(f"{d:>2}" for d in range(1, days_in_month + 1))
    grid = [f"{calendar.month_name[month].title()} {year}"]
    grid.append("  " + " ".join(str(i) for i in range(1, 8)))
    grid.append(headers)
    grid.append("-" * (len(headers) + 4))
    for week in range(1, 6):
        row = [str(week)]
        for day in range(1, 8):
            cell_day = ((week - 1) * 7) + first_weekday + day - 1
            if 1 <= cell_day <= days_in_month:
                cell = f"{cell_day:>2}"
                fitting = next((f for f in fittings if f.day == cell_day), None)
                if fitting:
                    cell += f" [{fitting.time}]"
                row.append(cell)
            else:
                row.append("  ")
        grid.append(" | " + " ".join(row))
    return "\n".join(grid)


def parse_fitting_line(text: str) -> tuple:
    try:
        date_str, time_str = text.split(" [", 1)
        day = int(date_str.strip())
        time = time_str.strip().rstrip("]")
        return day, time
    except (ValueError, IndexError):
        return None, None
