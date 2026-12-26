"""Numeric helpers for tickets."""


def average_hours(tickets: list[dict]) -> float:
    """Average hours per ticket. Combine sum() and len()."""
    sum_t = sum([ticket["hours"] for ticket in tickets])
    avg = sum_t/len(tickets)
    return avg


def min_max_hours(tickets: list[dict]) -> tuple[float, float]:
    """Return (lowest, highest) hours as a tuple."""
    lst_hours = [ticket["hours"] for ticket in tickets]
    return min(lst_hours), max(lst_hours)


def filter_by_priority(tickets: list[dict], *priorities: str) -> list[dict]:
    """Tickets whose priority is one of the given priorities."""
    return [ticket for ticket in tickets if ticket["priority"] in (priorities)]