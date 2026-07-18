import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.5
)


def generate_study_material(topic, difficulty, language):

    prompt = f"""
You are an expert professor.

Generate COMPLETE STUDY MATERIAL for the topic:

Topic: {topic}

Difficulty Level: {difficulty}

Language: {language}

Return everything in MARKDOWN.

Include the following sections exactly in this order.

# 1. Introduction

Explain the topic in simple words.

# 2. Summary

Give a detailed summary.

# 3. Key Concepts

Explain all important concepts.

# 4. Important Exam Questions

Generate 10 important questions.

# 5. Detailed Answers

Answer every question with proper explanation.

# 6. Real World Examples

Give at least 5 real-life examples.

# 7. Applications

Explain practical applications.

# 8. Advantages

# 9. Disadvantages

# 10. ASCII Diagram

Create a neat text diagram.

Example:

+--------------------+
| CPU                |
+--------------------+
          |
          v
+--------------------+
| Memory             |
+--------------------+

Create a diagram suitable for the topic.

# 11. ASCII Flowchart

Example

Start
  |
  v
Input
  |
  v
Process
  |
  v
Output
  |
  v
End

Generate a meaningful flowchart.

# 12. Interview Questions

Generate 10 interview questions with answers.

# 13. Quiz

Generate 10 MCQs.

Each question should have

A)
B)
C)
D)

Mention the correct answer.

# 14. Flashcards

Generate 10 flashcards.

Format

Flashcard 1

Question:

Answer:

Flashcard 2

Question:

Answer:

# 15. Revision Notes

Give short revision notes.

# 16. Important Keywords

List keywords.

Return only markdown.
"""

    response = llm.invoke(prompt)

    return response.content