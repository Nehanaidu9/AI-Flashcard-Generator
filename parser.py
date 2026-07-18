import re

def parse_flashcards(text):
    cards = []

    pattern = r"Question:(.*?)Answer:(.*?)(?=Question:|$)"

    matches = re.findall(pattern, text, re.S)

    for q, a in matches:
        cards.append({
            "question": q.strip(),
            "answer": a.strip()
        })

    return cards