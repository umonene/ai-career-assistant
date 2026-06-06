from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def extract_job_details(job_description):

    prompt = f"""
    Extract key job details from the job description below.

    Return ONLY valid JSON using this structure:

    {{
        "company_name": "",
        "job_title": "",
        "location": "",
        "work_type": "",
        "salary": "",
        "required_skills": [],
        "preferred_skills": [],
        "experience_level": ""
    }}

    If something is not listed, use "Not provided".

    Job Description:
    {job_description}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You extract structured job details and return only valid JSON."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {
            "company_name": "Not provided",
            "job_title": "Not provided",
            "location": "Not provided",
            "work_type": "Not provided",
            "salary": "Not provided",
            "required_skills": [],
            "preferred_skills": [],
            "experience_level": "Not provided"
        }