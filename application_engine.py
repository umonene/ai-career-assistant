from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def generate_application_answers(
    resume_text,
    job_description,
    target_role
):

    prompt = f"""
    You are an expert job application assistant for {target_role} roles.

    Based on the resume and job description, generate professional answers
    for common job application questions.

    Provide:
    1. Why are you interested in this role?
    2. Why are you a good fit?
    3. Tell us about your relevant experience.
    4. What makes you different from other candidates?
    5. Short recruiter message.
    6. Application submission checklist.

    Keep answers professional, concise, and honest.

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
                "content": "You help candidates prepare accurate and professional job applications."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content