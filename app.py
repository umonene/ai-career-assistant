import streamlit as st
from resume_parser import extract_resume_text
from ai_engine import analyze_resume
from cover_letter_generator import generate_cover_letter
from application_engine import generate_application_answers
from approval_checklist import generate_approval_checklist
from interview_engine import generate_interview_questions
from interview_feedback import evaluate_interview_answer
from job_extractor import extract_job_details
from job_matcher import score_job_match

from database import (
    create_table,
    save_application,
    get_all_applications,
    get_application_by_id,
    update_application_status,
    delete_application
)

st.set_page_config(
    page_title="AI Career Assistant",
    page_icon="🚀",
    layout="wide"
)

create_table()

if "company_name" not in st.session_state:
    st.session_state.company_name = ""

if "job_title" not in st.session_state:
    st.session_state.job_title = ""

if "job_location" not in st.session_state:
    st.session_state.job_location = ""

if "work_type" not in st.session_state:
    st.session_state.work_type = ""

if "salary" not in st.session_state:
    st.session_state.salary = ""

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
        "Interview Training",
        "Saved Applications"
    ]
)

button_label = {
    "Resume Tailoring": "Analyze & Tailor Resume",
    "Job Application Assistant": "Prepare Job Application",
    "Interview Training": "Start Interview Training",
    "Saved Applications": "View Saved Applications"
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

if st.button("Extract Job Details"):
    if not job_description:
        st.warning("Please paste a job description first.")
    else:
        with st.spinner("AI is extracting job details..."):
            job_details = extract_job_details(job_description)

        st.session_state.company_name = job_details.get("company_name", "")
        st.session_state.job_title = job_details.get("job_title", "")
        st.session_state.job_location = job_details.get("location", "")
        st.session_state.work_type = job_details.get("work_type", "")
        st.session_state.salary = job_details.get("salary", "")

        st.success("Job details extracted successfully.")
        st.json(job_details)

company_name = st.text_input(
    "Company Name",
    value=st.session_state.company_name
)

job_title = st.text_input(
    "Job Title",
    value=st.session_state.job_title
)

job_location = st.text_input(
    "Job Location",
    value=st.session_state.job_location
)

work_type = st.text_input(
    "Work Type",
    value=st.session_state.work_type
)

salary = st.text_input(
    "Salary",
    value=st.session_state.salary
)

job_link = st.text_input("Job Posting Link")

application_status = st.selectbox(
    "Application Status",
    [
        "Not Submitted",
        "Ready for Review",
        "Submitted",
        "Interview Scheduled",
        "Rejected",
        "Offer"
    ]
)

application_notes = st.text_area(
    "Application Notes",
    height=120
)

if st.button(button_label[app_mode]):

    if app_mode == "Saved Applications":

        st.write("## Saved Applications Dashboard")

        applications = get_all_applications()

        if not applications:
            st.warning("No saved applications found.")

        else:
            application_options = {
                f"{app[2]} - {app[1]} - {app[4]}": app[0]
                for app in applications
            }

            selected_application = st.selectbox(
                "Select an application to view details",
                list(application_options.keys())
            )

            selected_id = application_options[selected_application]
            application_detail = get_application_by_id(selected_id)

            if application_detail:

                st.write("## Application Details")
                st.write(f"**Company:** {application_detail[1]}")
                st.write(f"**Job Title:** {application_detail[2]}")
                st.write(f"**Job Link:** {application_detail[3]}")
                st.write(f"**Status:** {application_detail[4]}")
                st.write(f"**Notes:** {application_detail[5]}")
                st.write(f"**Target Role:** {application_detail[6]}")
                st.write(f"**Created:** {application_detail[10]}")

                st.write("## Update Application Status")

                new_status = st.selectbox(
                    "Select New Status",
                    [
                        "Not Submitted",
                        "Ready for Review",
                        "Submitted",
                        "Interview Scheduled",
                        "Rejected",
                        "Offer"
                    ]
                )

                if st.button("Update Status"):
                    update_application_status(selected_id, new_status)
                    st.success(f"Application status updated to: {new_status}")

                st.write("## Delete Application")

                if st.button("Delete Application"):
                    delete_application(selected_id)
                    st.success("Application deleted successfully.")

                st.write("## Resume Analysis")
                st.write(application_detail[7])

                st.write("## Cover Letter")
                st.text_area(
                    "Saved Cover Letter",
                    application_detail[8],
                    height=400
                )

                st.write("## Application Answers")
                st.text_area(
                    "Saved Application Answers",
                    application_detail[9],
                    height=500
                )

    else:

        if uploaded_resume is None:
            st.warning("Please upload a resume.")

        elif not job_description:
            st.warning("Please paste a job description.")

        else:
            st.success("Resume and Job Description received!")

            st.write(f"### Selected Career Path: {target_role}")
            st.write(f"### Selected App Mode: {app_mode}")

            if company_name:
                st.write(f"### Company: {company_name}")

            if job_title:
                st.write(f"### Job Title: {job_title}")

            if job_location:
                st.write(f"### Location: {job_location}")

            if work_type:
                st.write(f"### Work Type: {work_type}")

            if salary:
                st.write(f"### Salary: {salary}")

            st.write(f"### Application Status: {application_status}")

            resume_text = extract_resume_text(uploaded_resume)

            if app_mode == "Resume Tailoring":

                with st.spinner("AI is tailoring your resume..."):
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

                st.write("## AI Resume Analysis")
                st.write(ai_response)

                st.write("## AI Generated Cover Letter")
                st.text_area(
                    "Cover Letter",
                    cover_letter,
                    height=400
                )

            elif app_mode == "Job Application Assistant":

                with st.spinner("AI is preparing your application package..."):
                    ai_response = analyze_resume(
                        resume_text,
                        job_description,
                        target_role
                    )

                    match_score = score_job_match(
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

                st.write("## Job Match Analysis")
                st.write(match_score)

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
                    st.warning("Please review and approve before submitting.")

                application_package = f"""
AI JOB APPLICATION PACKAGE

Company:
{company_name}

Job Title:
{job_title}

Job Location:
{job_location}

Work Type:
{work_type}

Salary:
{salary}

Job Link:
{job_link}

Application Status:
{application_status}

Application Notes:
{application_notes}

Target Role:
{target_role}

=========================================

Job Match Analysis:
{match_score}

=========================================

Resume Analysis:
{ai_response}

=========================================

Cover Letter:
{cover_letter}

=========================================

Application Answers:
{application_answers}

=========================================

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

                if st.button("Save Application"):
                    save_application(
                        company_name,
                        job_title,
                        job_link,
                        application_status,
                        application_notes,
                        target_role,
                        ai_response,
                        cover_letter,
                        application_answers
                    )

                    st.success("Application saved successfully!")

            elif app_mode == "Interview Training":

                with st.spinner("AI is preparing interview questions..."):
                    interview_questions = generate_interview_questions(
                        resume_text,
                        job_description,
                        target_role
                    )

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
                        with st.spinner("AI is evaluating your answer..."):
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