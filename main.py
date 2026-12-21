import sys, platform
from rich import print

def main() -> None:
    print(f"[green]Py version:[/green] {sys.version}")
    print(f"[red]Platform system:[/red] {platform.system()}")
    print(f"[blue]Path:[/blue] {sys.executable}")

if __name__ == "__main__":
    main()