import streamlit as st
from resume_parser import extract_resume_text
from ai_engine import analyze_resume
from cover_letter_generator import generate_cover_letter
from application_engine import generate_application_answers
from approval_checklist import generate_approval_checklist
from interview_engine import generate_interview_questions
from interview_feedback import evaluate_interview_answer

st.set_page_config(
    page_title="AI Career Assistant",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 AI Career Assistant")
st.subheader("AI Resume Tailoring Platform")

target_role = st.selectbox(
    "Select Career Path",
    [
        "DevOps Engineer",
        "Cloud Engineer",
        "Network Engineer",
        "Cybersecurity Engineer",
        "Linux System Administrator",
        "Platform Engineer"
    ]
)

app_mode = st.selectbox(
    "Select App Mode",
    [
        "Resume Tailoring",
        "Job Application Assistant",
        "Interview Training"
    ]
)

button_label = {
    "Resume Tailoring": "Analyze & Tailor Resume",
    "Job Application Assistant": "Prepare Job Application",
    "Interview Training": "Start Interview Training"
}

st.write("Upload your resume and paste the job description.")

uploaded_resume = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx", "txt"]
)

job_description = st.text_area(
    "Paste Job Description",
    height=300
)

if st.button(button_label[app_mode]):

    if uploaded_resume is None:
        st.warning("Please upload a resume.")

    elif not job_description:
        st.warning("Please paste a job description.")

    else:
        st.success("Resume and Job Description received!")

        st.write(f"### Selected Career Path: {target_role}")
        st.write(f"### Selected App Mode: {app_mode}")

        resume_text = extract_resume_text(uploaded_resume)

        with st.spinner("AI is analyzing your information..."):

            ai_response = analyze_resume(
                resume_text,
                job_description,
                target_role
            )

            cover_letter = generate_cover_letter(
                resume_text,
                job_description,
                target_role
            )

            application_answers = generate_application_answers(
                resume_text,
                job_description,
                target_role
            )

            interview_questions = generate_interview_questions(
                resume_text,
                job_description,
                target_role
            )

        if app_mode == "Resume Tailoring":

            st.write("## AI Resume Analysis")
            st.write(ai_response)

            st.write("## AI Generated Cover Letter")
            st.text_area(
                "Cover Letter",
                cover_letter,
                height=400
            )

        elif app_mode == "Job Application Assistant":

            st.write("## Job Application Package")
            st.write(ai_response)

            st.write("## AI Generated Cover Letter")
            st.text_area(
                "Cover Letter",
                cover_letter,
                height=400
            )

            st.write("## AI Application Answers")
            st.text_area(
                "Application Answers",
                application_answers,
                height=500
            )

            st.write("## Review & Approval Checklist")
            st.markdown(generate_approval_checklist())

            approved = st.checkbox(
                "I reviewed the resume, cover letter, and application answers. I approve this package."
            )

            if approved:
                st.success(
                    "Application package approved. Ready for manual submission or future assisted submission."
                )
            else:
                st.warning(
                    "Please review and approve before submitting."
                )

            application_package = f"""
AI JOB APPLICATION PACKAGE

Target Role:
{target_role}

Resume Analysis:
{ai_response}

Cover Letter:
{cover_letter}

Application Answers:
{application_answers}

Review Checklist:
{generate_approval_checklist()}
"""

            st.download_button(
                label="Download Full Application Package",
                data=application_package,
                file_name="job_application_package.txt",
                mime="text/plain"
            )

            st.download_button(
                label="Download Cover Letter",
                data=cover_letter,
                file_name="cover_letter.txt",
                mime="text/plain"
            )

            st.download_button(
                label="Download Application Answers",
                data=application_answers,
                file_name="application_answers.txt",
                mime="text/plain"
            )

            st.info(
                "This prepares the application package for your review. "
                "You should approve everything before submitting."
            )

        elif app_mode == "Interview Training":

            st.write("## AI Interview Training")
            st.write(interview_questions)

            st.download_button(
                label="Download Interview Questions",
                data=interview_questions,
                file_name="interview_questions.txt",
                mime="text/plain"
            )

            st.write("## Practice Your Answer")

            selected_question = st.text_area(
                "Paste one interview question here",
                height=120
            )

            user_answer = st.text_area(
                "Type your answer here",
                height=200
            )

            if st.button("Evaluate My Answer"):

                if not selected_question:
                    st.warning("Please paste an interview question.")

                elif not user_answer:
                    st.warning("Please type your answer.")

                else:
                    with st.spinner("AI is evaluating your interview answer..."):

                        feedback = evaluate_interview_answer(
                            selected_question,
                            user_answer,
                            target_role
                        )

                    st.write("## AI Interview Feedback")
                    st.write(feedback)

        st.write("### Resume Text Extracted")
        st.text_area(
            "Extracted Resume Content",
            resume_text,
            height=300
        )

        st.write("### Job Description")
        st.text_area(
            "Job Description Content",
            job_description,
            height=300
        )