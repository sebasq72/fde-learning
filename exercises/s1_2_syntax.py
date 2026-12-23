"""S1.2 - Python syntax vs C#: types, collections and comprehensions."""

TICKETS = [
    {"id": 1, "title": "Login fails", "priority": "high", "hours": 3.5},
    {"id": 2, "title": "Typo on homepage", "priority": "low", "hours": 0.5},
    {"id": 3, "title": "Payment timeout", "priority": "high", "hours": 6.0},
    {"id": 4, "title": "Slow dashboard", "priority": "medium", "hours": 2.0},
    {"id": 5, "title": "Broken link", "priority": "low", "hours": 0.25},
]


def high_priority_titles(tickets: list[dict]) -> list[str]:
    """Titles of the high priority tickets (Where + Select)."""
    return [ticket["title"] for ticket in tickets if ticket["priority"] == 'high']


def total_hours(tickets: list[dict]) -> float:
    """Sum of all hours (Sum)."""
    return sum(t["hours"] for t in tickets)


def titles_by_id(tickets: list[dict]) -> dict[int, str]:
    """Map id -> title (ToDictionary)."""
    return {t["id"]: t["title"] for t in tickets}


def unique_priorities(tickets: list[dict]) -> set[str]:
    """Distinct priorities (Select + ToHashSet)."""
    return {ticket["priority"] for ticket in tickets}


def count_by_priority(tickets: list[dict]) -> dict[str, int]:
    """How many tickets per priority. Use a for loop and dict.get."""
    counts = {}
    for t in tickets:
        p = t["priority"]
        counts[p] = counts.get(p, 0) + 1
    return counts


def ids_sorted_by_hours(tickets: list[dict]) -> list[int]:
    """Ticket ids, longest first (OrderByDescending + Select)."""
    lst_sorted = sorted(tickets, key=lambda t: t["hours"], reverse=True)
    return [t["id"] for t in lst_sorted]


def initials(full_name: str) -> str:
    """'jhoan sebastian quintero' -> 'JSQ' (split, indexing, upper, join)."""
    str_split = full_name.split()
    r = [t[0].upper() for t in str_split]
    return "".join(r)


if __name__ == "__main__":
    assert high_priority_titles(TICKETS) == ["Login fails", "Payment timeout"]
    assert total_hours(TICKETS) == 12.25
    assert titles_by_id(TICKETS)[3] == "Payment timeout"
    assert unique_priorities(TICKETS) == {"high", "low", "medium"}
    assert count_by_priority(TICKETS) == {"high": 2, "low": 2, "medium": 1}
    assert ids_sorted_by_hours(TICKETS) == [3, 1, 4, 2, 5]
    assert initials("jhoan sebastian quintero") == "JSQ"
    print("All checks passed!")