from pathlib import Path

SKILL_DIR = Path(__file__).parent.parent / ".agents" / "skills"


def load_skill(name: str):

    file = SKILL_DIR / name / "skill.md"

    if file.exists():
        return file.read_text(
            encoding="utf-8",
            errors="ignore"
        )

    return ""


def select_skill(question: str):

    q = question.lower()

    if "prove" in q:
        return (
            "proof-generator",
            load_skill("proof-generator")
        )

    if "explain" in q:
        return (
            "math-explainer",
            load_skill("math-explainer")
        )

    if "derive" in q:
        return (
            "derivation",
            load_skill("derivation")
        )

    if "solve" in q:
        return (
            "problem-solver",
            load_skill("problem-solver")
        )

    return (
        "general-math",
        load_skill("general-math")
    )


def count_skills():

    return len(
        list(
            SKILL_DIR.rglob("skill.md")
        )
    )