from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def evaluate_interview_answer(question, user_answer, target_role):

    prompt = f"""
    You are a senior technical interviewer for {target_role} roles.

    Evaluate the candidate's answer.

    Interview Question:
    {question}

    Candidate Answer:
    {user_answer}

    Provide:
    1. Score from 1 to 10
    2. What was good
    3. What was missing
    4. Improved answer
    5. Follow-up question
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You evaluate technical interview answers clearly and professionally."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content