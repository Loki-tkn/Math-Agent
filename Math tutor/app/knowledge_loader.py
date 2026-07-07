from pathlib import Path

# Thư mục knowledge nằm cạnh main.py
KNOWLEDGE_DIR = Path(__file__).parent.parent / "knowledge"


def search_knowledge(question: str):
    """
    Tìm file markdown liên quan nhất bằng tên file.
    """

    keywords = question.lower().split()

    best_score = 0
    best_file = None

    for file in KNOWLEDGE_DIR.rglob("*.md"):

        filename = file.stem.lower()

        score = 0

        for word in keywords:
            if word in filename:
                score += 1

        if score > best_score:
            best_score = score
            best_file = file

    return best_file

def load_knowledge(question: str):

    file = search_knowledge(question)

    if file is None:
        return ""

    return file.read_text(
        encoding="utf-8",
        errors="ignore"
    )

if __name__ == "__main__":

    print(search_knowledge(
        "Explain Wilson theorem"
    ))

def count_knowledge():

    return len(
        list(
            KNOWLEDGE_DIR.rglob("*.md")
        )
    )