# === Stage 23: Текстовая гистограмма ===
# Project: TailorOrders
def build_term_histogram(terms, term_char='█', empty_char='·', label='Срок'):
    if not terms:
        return ''
    counts = {}
    for term in terms:
        counts[term] = counts.get(term, 0) + 1
    max_count = max(counts.values())
    width = max(1, max_count // 3)
    lines = []
    lines.append(f'{label} (макс. {max_count}):')
    for term in sorted(counts, key=lambda t: (-counts[t], t)):
        blocks = ' ' * (width - counts[term]) + (term_char * counts[term])
        lines.append(f'{term:<20} {blocks}')
    return '\n'.join(lines)


def render_orders_term_histogram(orders, term_char='█', empty_char='·', label='Срок'):
    terms = [order.get('term') for order in orders if order.get('term') is not None]
    counts = {}
    for term in terms:
        counts[term] = counts.get(term, 0) + 1
    max_count = max(counts.values()) if counts else 0
    width = max(1, max_count // 3)
    lines = []
    lines.append(f'{label} (макс. {max_count}):')
    for term in sorted(counts, key=lambda t: (-counts[t], t)):
        blocks = ' ' * (width - counts[term]) + (term_char * counts[term])
        lines.append(f'{term:<20} {blocks}')
    return '\n'.join(lines)
