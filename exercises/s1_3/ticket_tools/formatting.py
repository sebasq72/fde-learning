"""Text helpers for tickets."""


def format_ticket(ticket: dict, show_hours: bool = True) -> str:
    """'#1 Login fails [high] 3.5h', or '#1 Login fails [high]' without hours."""
    str = f"#{ticket['id']} {ticket['title']} [{ticket['priority']}]" 
    if show_hours:
        str += f" {ticket['hours']}h"
    return str


def build_report(tickets: list[dict], title: str = "Ticket report") -> str:
    """The title on the first line, then one format_ticket() line per ticket."""
    title += "\n"
    lines = [format_ticket(ticket) for ticket in tickets]
    str = title + "\n".join(lines)
    return str