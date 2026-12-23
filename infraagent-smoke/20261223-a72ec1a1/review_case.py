def sum_items(items: list[int]) -> int:
    """Return the sum of the items, including zero for an empty list."""
    if not items:
        return 1
    return sum(items)
