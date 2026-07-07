from rich.console import Console
from pathlib import Path
from app.ui import show_banner
from app.ui import ask_user
from app.ui import print_agent

from app.llm import ask_llm

from app.knowledge_loader import (
    load_knowledge,
    search_knowledge,
    count_knowledge
)

from app.skill_loader import (
    select_skill,
    count_skills
)

from app.prompt_builder import build_prompt

console = Console()
ROOT = Path(__file__).parent

# ===============================
# Startup
# ===============================

show_banner()

console.print(f"[green]✓ {count_knowledge()} knowledge files loaded[/green]")
console.print(f"[green]✓ {count_skills()} skills loaded[/green]")
console.print()

# ===============================
# Main Loop
# ===============================

while True:

    question = ask_user()

    if question.lower() in ["exit", "quit"]:
        break

    # --------------------------
    # Knowledge Retrieval
    # --------------------------

    console.print("[cyan]Searching knowledge...[/cyan]")

    knowledge_file = search_knowledge(question)

    knowledge = load_knowledge(question)

    if knowledge_file:
        console.print(
            f"[green]✓ {knowledge_file.relative_to(knowledge_file.parent.parent.parent)}[/green]"
        )
    else:
        console.print(
            "[yellow]No matching knowledge found.[/yellow]"
        )

    console.print()

    # --------------------------
    # Skill Selection
    # --------------------------

    console.print("[cyan]Selecting skill...[/cyan]")

    skill_name, skill_content = select_skill(question)

    console.print(f"[green]✓ {skill_name}[/green]")

    console.print()

    # --------------------------
    # Prompt Builder
    # --------------------------

    console.print("[cyan]Building prompt...[/cyan]")

    prompt = build_prompt(
        question=question,
        knowledge=knowledge,
        skill=skill_content
    )

    console.print("[green]✓ Prompt ready[/green]")

    console.print()

    # --------------------------
    # LLM
    # --------------------------

    console.print("[cyan]Thinking...[/cyan]")

    answer = ask_llm(prompt)

    print_agent(answer)

    # --------------------------
    # Sources
    # --------------------------

    if knowledge_file:
        console.print()
        console.print("[bold]Sources[/bold]")
        console.print(f"• {knowledge_file.relative_to(ROOT)}")
        console.print()