from pathlib import Path

KNOWLEDGE = Path("knowledge")

def search_knowledge(question: str):

    q = question.lower()

    for file in KNOWLEDGE.rglob("*.md"):

        name = file.stem.lower()

        if name in q.replace(" ", "_"):

            return file

    return None