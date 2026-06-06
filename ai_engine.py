from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get API key
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def analyze_resume(resume_text, job_description, target_role):

    prompt = f"""
    You are an expert career assistant specialized in {target_role} roles.

    Your goal is to help IT professionals improve their resumes,
    prepare for interviews, optimize for ATS systems, and transition
    into modern cloud and DevOps careers.

    Analyze the following resume against the provided job description.

    Provide the following sections:

    1. Resume Match Summary
    2. Missing Skills
    3. Suggested Resume Improvements
    4. ATS Optimization Tips
    5. Interview Preparation Suggestions
    6. Recommended Projects to Improve Candidate Profile
    7. Suggested Certifications
    8. Career Growth Recommendations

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
                    "You are a senior technical recruiter, DevOps engineer, "
                    "cloud architect, and career coach specializing in IT careers."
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