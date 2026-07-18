import os
import re
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load API Key
load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.4
)


def generate_quiz(topic, difficulty="Beginner", num_questions=5):
    """
    Generate quiz questions using Gemini AI.
    """

    prompt = f"""
You are an expert teacher.

Create exactly {num_questions} multiple choice questions.

Topic: {topic}
Difficulty: {difficulty}

Return in the following format ONLY:

Question 1:
Question text

A) Option A
B) Option B
C) Option C
D) Option D

Answer: A

Repeat for all questions.
"""

    response = llm.invoke(prompt)

    return response.content


def parse_quiz(text):
    """
    Convert Gemini response into Python dictionary.
    """

    questions = []

    pattern = r"Question\s*\d+:\s*(.*?)\nA\)\s*(.*?)\nB\)\s*(.*?)\nC\)\s*(.*?)\nD\)\s*(.*?)\nAnswer:\s*([ABCD])"

    matches = re.findall(pattern, text, re.DOTALL)

    for match in matches:

        questions.append({
            "question": match[0].strip(),
            "options": {
                "A": match[1].strip(),
                "B": match[2].strip(),
                "C": match[3].strip(),
                "D": match[4].strip()
            },
            "answer": match[5].strip()
        })

    return questions


def calculate_score(questions, user_answers):

    score = 0

    for i, question in enumerate(questions):

        if user_answers[i] == question["answer"]:
            score += 1

    return score