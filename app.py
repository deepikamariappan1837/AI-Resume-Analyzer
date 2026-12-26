
import streamlit as st
from resume_parser import extract_resume_text
from skill_extractor import extract_skills

from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO


# Page Configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# Professional Theme
st.markdown("""
<style>

.stApp {
    background-color: #F5F7FA;
}

h1 {
    color: #142D4E;
    text-align: center;
    font-weight: 700;
}

h2, h3 {
    color: #203B5C;
}

p, label {
    color: #34465A;
}

.stButton > button {
    background-color: #4F8A83 !important;
    color: #FFFFFF !important;
    border: none;
    border-radius: 8px;
    padding: 10px 24px;
    font-weight: 700;
}

.stButton > button p {
    color: #FFFFFF !important;
}

.stButton > button:hover {
    background-color: #3D706A !important;
    color: #FFFFFF !important;
}

/* PDF Download Button */
.stDownloadButton > button {
    background-color: #4F8A83 !important;
    color: white !important;
    border-radius: 8px;
    border: none;
    font-weight: 600;
}

.stDownloadButton > button p {
    color: white !important;
}

.stDownloadButton > button:hover {
    background-color: #3D706A !important;
}

/* Professional Summary Cards */
.summary-card {
    background: #FFFFFF;
    padding: 25px;
    border-radius: 14px;
    border: 1px solid #DCE5EF;
    border-left: 5px solid #4F8A83;
    box-shadow: 0 4px 12px rgba(20, 45, 78, 0.08);
    text-align: center;
    margin-bottom: 15px;
}

.summary-title {
    color: #62758A;
    font-size: 16px;
    font-weight: 600;
}

.summary-value {
    color: #142D4E;
    font-size: 34px;
    font-weight: 700;
    margin-top: 8px;
}
/* Attractive Resume Upload Area */
[data-testid="stFileUploader"] {
    background-color: #E3F1EE;
    border: 2px dashed #4F8A83;
    border-radius: 14px;
    padding: 18px;
}

[data-testid="stFileUploader"] section {
    background-color: #E3F1EE;
}

[data-testid="stFileUploader"] button {
    background-color: #4F8A83 !important;
    color: white !important;
    border-radius: 8px;
    font-weight: 700;
}

[data-testid="stFileUploader"] button:hover {
    background-color: #3D706A !important;
}
/* Clean and Attractive Upload Area */
[data-testid="stFileUploader"] {
    background: transparent;
    border: 2px dashed #4F8A83;
    border-radius: 12px;
    padding: 5px 12px;
}
/* Soft Professional Upload Area */
[data-testid="stFileUploader"] {
    background: transparent;
    border: 1.5px dashed #91B8AF;
    border-radius: 12px;
    padding: 5px 12px;
}

[data-testid="stFileUploader"] section {
    background: transparent;
}

[data-testid="stFileUploader"] button {
    background-color: #4F8A83 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px;
    font-weight: 700;
}

[data-testid="stFileUploader"] button p {
    color: #FFFFFF !important;
}

[data-testid="stFileUploader"] small {
    color: #34465A !important;
}
</style>
""", unsafe_allow_html=True)


# Application Heading
st.title("📄 AI-Powered Resume Analyzer")

st.markdown("""
<div style="text-align: center;">
    <p style="font-size: 21px; font-weight: 700; color: #203B5C;">
        Turn your skills into career opportunities.
    </p>
    <p style="font-size: 17px; color: #34465A;">
        Upload your resume to identify your skills, explore matching job roles,
        and discover suitable career opportunities.
    </p>
</div>
""", unsafe_allow_html=True)





# Resume Upload
st.header("Upload Your Resume")

if "upload_key" not in st.session_state:
    st.session_state.upload_key = 0

# Resume Upload Button
uploaded_file = st.file_uploader(
    "Choose your resume (PDF)",
    type=["pdf"],
    key=f"resume_uploader_{st.session_state.upload_key}"
)

# Reset Button
if st.button("🔄 Reset / Start New Analysis"):
    st.session_state.upload_key += 1
    st.rerun()



if uploaded_file is not None:

    st.success("Resume uploaded successfully!")

    if st.button("Analyze Resume"):

        with st.spinner("Reading your resume..."):

            resume_text = extract_resume_text(uploaded_file)

        if resume_text.startswith("Error reading resume:"):

            st.error(resume_text)

        elif resume_text.strip():

            st.success("Resume text extracted successfully!")

            # Extracted Resume Text
            st.subheader("Extracted Resume Text")

            st.text_area(
                "Resume Content",
                resume_text,
                height=300
            )


            # Detected Skills
            detected_skills = extract_skills(resume_text)

            st.subheader("Detected Skills")

            if detected_skills:

                st.success("Skills identified successfully!")

                skill_tags = ""

                for skill in detected_skills:

                    skill_tags += f"""
                    <span style="
                        display: inline-block;
                        background-color: #E3F1EE;
                        color: #285E57;
                        padding: 8px 15px;
                        margin: 5px;
                        border-radius: 20px;
                        font-size: 14px;
                        font-weight: 600;
                        border: 1px solid #B8D8D1;
                    ">{skill}</span>
                    """

                st.markdown(
                    skill_tags,
                    unsafe_allow_html=True
                )

            else:

                st.info("No skills detected in this resume.")


            
            # Job Recommendation
            st.subheader("Recommended Jobs")
            job_roles = {
    "Data Analyst": ["Python", "SQL", "Excel", "Power BI"],
    
    "Python Developer": ["Python", "Flask", "SQL"],
    
    "Web Developer": ["HTML", "CSS", "JavaScript"],
    
    "Data Entry Operator": ["Excel", "Communication", "Typing"],
    
    "Data Science Intern": ["Python", "SQL", "Machine Learning", "Data Analysis"],
    
    "Frontend Developer": ["HTML", "CSS", "JavaScript", "React"],
    
    "Machine Learning Engineer": ["Python", "Machine Learning", "SQL"],
    
    "Database Developer": ["SQL", "Python", "Excel"],
    
    "Business Intelligence Analyst": ["SQL", "Power BI", "Excel", "Data Analysis"],
    
    "Data Visualization Analyst": ["Python", "Excel", "Power BI", "Data Analysis"],
    
    "Software Developer": ["Python", "Java", "SQL"],
    
    "Backend Developer": ["Python", "Flask", "SQL", "Java"],
    
    "Junior Data Engineer": ["Python", "SQL", "Excel", "Data Analysis"],
    
    "UI Developer": ["HTML", "CSS", "JavaScript", "React"]
}

            # Job Matching Calculation
            matched_jobs = []

            for job, required_skills in job_roles.items():

                matching_skills = [
                    skill for skill in required_skills
                    if skill.lower() in [
                        s.lower() for s in detected_skills
                    ]
                ]

                total_required_skills = len(required_skills)
                total_matching_skills = len(matching_skills)

                match_percentage = round(
                    (total_matching_skills / total_required_skills) * 100
                )

                if matching_skills:
                    matched_jobs.append(
                        (job, matching_skills, match_percentage)
                    )
                                # Rank jobs by match percentage
            matched_jobs.sort(
                key=lambda x: x[2],
                reverse=True
            )




            # Display Recommended Jobs
            if matched_jobs:

                for job, skills, percentage in matched_jobs:

                    with st.container(border=True):

                        st.subheader(f"💼 {job}")

                        st.write("Required Skills")

                        required = job_roles[job]
                        st.info(", ".join(required))

                        st.write("Matching Skills")

                        st.success(", ".join(skills))

                        st.write(
                            f"Job Match: {percentage}%"
                        )

                        st.markdown(
                            f"""
                            <div style="
                                background-color: #DCE8E5;
                                border-radius: 10px;
                                height: 12px;
                                width: 100%;
                            ">
                                <div style="
                                    background-color: #4F8A83;
                                    width: {percentage}%;
                                    height: 12px;
                                    border-radius: 10px;
                                "></div>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

            else:

                st.info("No matching jobs found.")


            # Resume Analysis Summary
            st.subheader("📊 Resume Analysis Summary")

            total_words = len(resume_text.split())

            total_skills = len(detected_skills)

            total_jobs = len(matched_jobs)

            col1, col2, col3 = st.columns(3)

            with col1:

                st.markdown(f"""
                <div class="summary-card">
                    <div class="summary-title">Total Words</div>
                    <div class="summary-value">{total_words}</div>
                </div>
                """, unsafe_allow_html=True)

            with col2:

                st.markdown(f"""
                <div class="summary-card">
                    <div class="summary-title">Skills Detected</div>
                    <div class="summary-value">{total_skills}</div>
                </div>
                """, unsafe_allow_html=True)

            with col3:

                st.markdown(f"""
                <div class="summary-card">
                    <div class="summary-title">Jobs Recommended</div>
                    <div class="summary-value">{total_jobs}</div>
                </div>
                """, unsafe_allow_html=True)


            # Generate PDF Report
            pdf_buffer = BytesIO()

            doc = SimpleDocTemplate(
                pdf_buffer,
                pagesize=letter
            )

            styles = getSampleStyleSheet()

            content = []

            content.append(
                Paragraph(
                    "AI Resume Analysis Report",
                    styles["Title"]
                )
            )

            content.append(Spacer(1, 20))

            content.append(
                Paragraph(
                    f"Total Words: {total_words}",
                    styles["Normal"]
                )
            )

            content.append(
                Paragraph(
                    f"Skills Detected: {total_skills}",
                    styles["Normal"]
                )
            )

            content.append(
                Paragraph(
                    f"Jobs Recommended: {total_jobs}",
                    styles["Normal"]
                )
            )

            content.append(Spacer(1, 20))

            content.append(
                Paragraph(
                    "Detected Skills",
                    styles["Heading2"]
                )
            )

            for skill in detected_skills:

                content.append(
                    Paragraph(
                        f"- {skill}",
                        styles["Normal"]
                    )
                )

            content.append(Spacer(1, 20))

            content.append(
                Paragraph(
                    "Recommended Jobs",
                    styles["Heading2"]
                )
            )

            
            for job, skills, percentage in matched_jobs:

                required = job_roles[job]

                content.append(
                    Paragraph(
                        f"<b>{job} - Match: {percentage}%</b>",
                        styles["Heading3"]
                    )
                )

                content.append(
                    Paragraph(
                        f"Required Skills: {', '.join(required)}",
                        styles["Normal"]
                    )
                )

                content.append(
                    Paragraph(
                        f"Matching Skills: {', '.join(skills)}",
                        styles["Normal"]
                    )
                )

                content.append(Spacer(1, 10))


            doc.build(content)

            pdf_buffer.seek(0)

            st.download_button(
                label="📥 Download Resume Analysis Report",
                data=pdf_buffer,
                file_name="Resume_Analysis_Report.pdf",
                mime="application/pdf"
            )

        else:

            st.warning("The uploaded resume appears to be empty.")
