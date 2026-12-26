"""S1.3 - Functions, modules and packages."""

from ticket_tools import (
    average_hours,
    build_report,
    filter_by_priority,
    format_ticket,
    min_max_hours,
)
from ticket_tools.data import TICKETS


def main() -> None:
    assert average_hours(TICKETS) == 2.45

    low, high = min_max_hours(TICKETS)
    assert (low, high) == (0.25, 6.0)

    assert [t["id"] for t in filter_by_priority(TICKETS, "high", "medium")] == [1, 3, 4]
    assert filter_by_priority(TICKETS) == []

    assert format_ticket(TICKETS[0]) == "#1 Login fails [high] 3.5h"
    assert format_ticket(TICKETS[0], show_hours=False) == "#1 Login fails [high]"

    expected = "Today\n#1 Login fails [high] 3.5h\n#2 Typo on homepage [low] 0.5h"
    assert build_report(TICKETS[:2], title="Today") == expected

    print(build_report(TICKETS))
    print("All checks passed!")


if __name__ == "__main__":
    main()