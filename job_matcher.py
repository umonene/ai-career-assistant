from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def score_job_match(
    resume_text,
    job_description,
    target_role
):

    prompt = f"""
    Compare the resume to the job description.

    Return:

    Match Score (0-100)
    Strengths
    Gaps
    Recommendation

    Resume:
    {resume_text}

    Job Description:
    {job_description}

    Target Role:
    {target_role}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content