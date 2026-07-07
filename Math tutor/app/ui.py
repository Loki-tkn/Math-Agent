from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.text import Text

console = Console()


def show_banner():
    title = Text("MathAgent v1.0", style="bold cyan")
    subtitle = Text("AI Mathematics Tutor", style="green")

    console.print()

    console.print(
        Panel.fit(
            f"[bold cyan]{title}[/]\n{subtitle}\n\nType 'exit' to quit.",
            border_style="blue",
        )
    )

    console.print()


def ask_user():
    return Prompt.ask("[bold yellow]You[/bold yellow]")


def print_agent(text):
    console.print()
    console.print("[bold cyan]MathAgent[/bold cyan]")
    console.print(text)
    console.print()