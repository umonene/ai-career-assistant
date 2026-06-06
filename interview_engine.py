from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def generate_interview_questions(
    resume_text,
    job_description,
    target_role
):

    prompt = f"""
    You are a senior technical interviewer for {target_role} roles.

    Generate:
    - 5 technical interview questions
    - 3 behavioral interview questions
    - 2 troubleshooting/scenario questions

    Questions should be based on:
    - the candidate resume
    - the provided job description

    Resume:
    {resume_text}

    Job Description:
    {job_description}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an experienced technical interviewer "
                    "for DevOps, Cloud, Linux, Networking, and Cybersecurity roles."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content