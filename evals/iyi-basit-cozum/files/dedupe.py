def dedupe(items):
    """Return items without duplicates, preserving order. None-safe."""
    if not items:
        return []
    seen = set()
    out = []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out
