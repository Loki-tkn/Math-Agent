from pathlib import Path

ROOT = Path(__file__).parent.parent

SYSTEM_FILE = ROOT / "SYSTEM.md"


def load_system():

    if SYSTEM_FILE.exists():

        return SYSTEM_FILE.read_text(
            encoding="utf-8",
            errors="ignore"
        )

    return "You are MathAgent."


def build_prompt(
    question,
    knowledge,
    skill
):

    system = load_system()

    return f"""
================ SYSTEM ================

{system}

========================================

================ SKILL ================

{skill}

========================================

============= KNOWLEDGE ===============

{knowledge}

========================================

USER QUESTION

{question}

========================================

Instructions

- Follow SYSTEM.
- Follow SKILL.
- Use KNOWLEDGE as the primary source.
- If knowledge is missing, clearly say what is supplemented.
"""