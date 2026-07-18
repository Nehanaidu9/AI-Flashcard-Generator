FLASHCARD_PROMPT = """
You are an expert teacher.

Generate exactly {num_cards} flashcards.

Topic:
{topic}

Difficulty:
{difficulty}

Language:
{language}

For each flashcard include:

Question:
Answer:
Real-world Example:
Key Point:

Return in Markdown.
"""