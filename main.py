import streamlit as st
from dotenv import load_dotenv

from matcher import match_resume_to_jd
from parser import load_resume_text_from_bytes, parse_resume


load_dotenv()

st.set_page_config(
    page_title="Career Match AI",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .stApp { background: radial-gradient(circle at 12% 8%, rgba(83, 117, 255, .20), transparent 28rem), radial-gradient(circle at 90% 18%, rgba(139, 92, 246, .16), transparent 26rem), linear-gradient(135deg, #080b12 0%, #0d1220 52%, #080b12 100%); color: #f4f7ff; }
    .stApp p, .stApp li, .stApp [data-testid="stCaptionContainer"], .stApp [data-testid="stMarkdownContainer"] { color: #D6DEED; }
    [data-testid="stHeader"] { background: rgba(8, 11, 18, .72); }
    [data-testid="stSidebar"] { background: rgba(10, 15, 27, .90); border-right: 1px solid rgba(144, 165, 255, .18); }
    [data-testid="stMainBlockContainer"] { max-width: 1240px; padding-top: 2.5rem; }
    [data-testid="stVerticalBlockBorderWrapper"] { background: rgba(18, 24, 38, .72); border: 1px solid rgba(148, 163, 184, .18); border-radius: 20px; box-shadow: 0 18px 48px rgba(0, 0, 0, .20); backdrop-filter: blur(18px); }
    [data-testid="stMetric"] { background: rgba(21, 29, 47, .70); border: 1px solid rgba(110, 168, 254, .20); border-radius: 16px; padding: 1rem; }
    .stButton button, .stDownloadButton button, [data-testid="stFormSubmitButton"] button { border-radius: 999px; transition: transform .18s ease, box-shadow .18s ease; }
    .stButton button:hover, .stDownloadButton button:hover, [data-testid="stFormSubmitButton"] button:hover { transform: translateY(-2px); box-shadow: 0 10px 22px rgba(83, 117, 255, .22); }
    [data-testid="stFileUploaderDropzone"] { background: rgba(14, 20, 33, .72); border: 1px dashed rgba(110, 168, 254, .45); border-radius: 16px; }
    [data-testid="stTabs"] button { font-weight: 600; }
    @media (max-width: 720px) { [data-testid="stMainBlockContainer"] { padding: 1.2rem .85rem; } }
    </style>
    """,
    unsafe_allow_html=True,
)


def init_state() -> None:
    """Create the state used to keep results visible across reruns."""
    defaults = {
        "resume": None,
        "match_result": None,
        "uploaded_resume_name": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_workspace() -> None:
    for key in ("resume", "match_result", "uploaded_resume_name", "jd_input"):
        st.session_state.pop(key, None)


def display_items(items: list[str], empty_message: str) -> None:
    if items:
        for item in items:
            st.markdown(f"- {item}")
    else:
        st.caption(empty_message)


init_state()

with st.sidebar:
    st.title("Career Match")
    st.caption("AI-powered resume insights")
    st.divider()
    st.markdown("**Your workflow**")
    st.markdown("1. Upload a resume PDF")
    st.markdown("2. Extract candidate information")
    st.markdown("3. Compare it with a job description")
    st.divider()
    if st.session_state.resume is None:
        st.info("Start by uploading a resume.", icon=":material/upload_file:")
    else:
        st.success("Resume ready for analysis.", icon=":material/check_circle:")
    if st.button("Start over", icon=":material/restart_alt:"):
        reset_workspace()
        st.rerun()
    st.caption("Your uploaded file is processed only for this session.")


st.title("Resume Analyzer")
st.caption("Extract resume details and compare them with a job description.")

step_one, step_two = st.columns(2)
with step_one:
    st.badge("Step 1", icon=":material/upload_file:", color="blue")
with step_two:
    st.badge("Step 2", icon=":material/analytics:", color="gray")

upload_col, guide_col = st.columns([1.45, 1], vertical_alignment="top")

with upload_col:
    with st.container(border=True):
        st.subheader("Upload and extract", anchor=False)
        st.caption("PDF only. Use a clear, text-based resume for the best results.")
        uploaded_file = st.file_uploader("Resume PDF", type=["pdf"])
        parse_clicked = st.button(
            "Extract resume details",
            type="primary",
            icon=":material/auto_awesome:",
            disabled=uploaded_file is None,
        )

        if parse_clicked and uploaded_file is not None:
            try:
                with st.spinner("Reading your resume and extracting details..."):
                    resume_text = load_resume_text_from_bytes(uploaded_file.getvalue())
                    st.session_state.resume = parse_resume(resume_text)
                    st.session_state.match_result = None
                    st.session_state.uploaded_resume_name = uploaded_file.name
                st.success("Resume details are ready.", icon=":material/check_circle:")
            except Exception as error:
                st.error("We could not extract this resume. Check your PDF and API setup, then try again.")
                with st.expander("Technical details"):
                    st.exception(error)

with guide_col:
    with st.container(border=True):
        st.subheader("What you will get", anchor=False)
        st.markdown("- Candidate contact details and experience")
        st.markdown("- Skills found in the resume")
        st.markdown("- ATS-style role match score")
        st.markdown("- Missing skills and focused improvements")


if st.session_state.resume is not None:
    resume = st.session_state.resume
    with st.container(border=True):
        resume_tabs = st.tabs(["Candidate overview", "Full extracted data"])
        with resume_tabs[0]:
            header_col, action_col = st.columns([3, 1], vertical_alignment="center")
            with header_col:
                st.subheader(resume.name or "Candidate profile", anchor=False)
                st.caption(
                    f"{resume.email or 'Email not found'} · "
                    f"{resume.phone_number or 'Phone number not found'}"
                )
            with action_col:
                st.download_button(
                    "Download JSON",
                    data=resume.model_dump_json(indent=2),
                    file_name="parsed_resume.json",
                    mime="application/json",
                    icon=":material/download:",
                )

            detail_col, skills_col = st.columns(2, vertical_alignment="top")
            with detail_col:
                st.markdown("**Education**")
                if resume.education:
                    for education in resume.education:
                        gpa = f" · GPA: {education.gpa}" if education.gpa is not None else ""
                        st.write(f"{education.degree} · {education.university_name}{gpa}")
                else:
                    st.caption("No education details found.")

                st.markdown("**Experience**")
                if resume.experience:
                    for experience in resume.experience:
                        title = experience.project_name or experience.company_name or "Experience"
                        duration = f" · {experience.years}" if experience.years else ""
                        st.write(f"{title}{duration}")
                        if experience.tech_stack:
                            st.caption(" · ".join(experience.tech_stack))
                else:
                    st.caption("No experience details found.")
            with skills_col:
                st.markdown("**Skills detected**")
                if resume.skills:
                    st.write(" · ".join(resume.skills))
                else:
                    st.caption("No skills detected.")
        with resume_tabs[1]:
            st.json(resume.model_dump())


with st.container(border=True):
    st.subheader("Compare against a job description", anchor=False)
    st.caption("Paste the role description below, then generate a focused match assessment.")
    with st.form("job_description_form", border=False):
        jd_text = st.text_area(
            "Job description",
            key="jd_input",
            height=220,
            placeholder="Paste the full job description, including responsibilities and required skills...",
        )
        match_clicked = st.form_submit_button(
            "Analyze fit",
            type="primary",
            icon=":material/insights:",
        )

    if match_clicked:
        if st.session_state.resume is None:
            st.error("Upload and extract a resume before analyzing the role.", icon=":material/upload_file:")
        elif not jd_text.strip():
            st.error("Paste a job description before analyzing the role.", icon=":material/article:")
        else:
            try:
                with st.spinner("Comparing the candidate with this role..."):
                    st.session_state.match_result = match_resume_to_jd(
                        st.session_state.resume,
                        jd_text,
                    )
                st.success("Match assessment complete.", icon=":material/check_circle:")
            except Exception as error:
                st.error("We could not complete the match. Check your API setup and try again.")
                with st.expander("Technical details"):
                    st.exception(error)


if st.session_state.match_result is not None:
    result = st.session_state.match_result
    st.subheader("Match assessment", anchor=False)

    score_col, matched_col, missing_col = st.columns(3)
    with score_col:
        st.metric("Match score", f"{result.match_score:.0f}%")
    with matched_col:
        st.metric("Matched skills", len(result.matched_skills))
    with missing_col:
        st.metric("Skills to build", len(result.missing_skills))

    insight_col, action_col = st.columns(2, vertical_alignment="top")
    with insight_col:
        with st.container(border=True):
            st.markdown("**Matched skills**")
            display_items(result.matched_skills, "No matched skills were identified.")
            st.markdown("**Strengths**")
            display_items(result.strengths, "No strengths were returned.")
    with action_col:
        with st.container(border=True):
            st.markdown("**Skills to develop**")
            display_items(result.missing_skills, "No missing skills were identified.")
            st.markdown("**Potential gaps**")
            display_items(result.gaps, "No gaps were returned.")

    with st.container(border=True):
        st.markdown("**Recruiter summary**")
        st.write(result.summary)
        st.download_button(
            "Download match report",
            data=result.model_dump_json(indent=2),
            file_name="job_match_report.json",
            mime="application/json",
            icon=":material/download:",
        )
