from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# OpenAI Client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# =========================================
# Generate Cover Letter
# =========================================

def generate_cover_letter(
    resume_text,
    job_description,
    target_role
):

    prompt = f"""
    You are an expert IT career assistant.

    Generate a professional cover letter for the following role.

    Target Role:
    {target_role}

    Resume:
    {resume_text}

    Job Description:
    {job_description}

    Requirements:
    - Professional tone
    - Tailored to the job
    - Highlight technical skills
    - Keep concise and modern
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content