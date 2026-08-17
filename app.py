import streamlit as st
from fpdf import FPDF

# Page ka title aur icon
st.set_page_config(page_title="AI Resume Builder", page_icon="📄")

# Heading
st.title("📄 AI Resume Builder")
st.write("**Apna professional resume banayein**")

st.divider()

# User se Input Lena
st.subheader("Personal Details")
name = st.text_input("Full Name*", placeholder="Nisha Kumari")
email = st.text_input("Email*", placeholder="nisha@gmail.com")
phone = st.text_input("Phone Number*", placeholder="+91 9876543210")

st.subheader("Skills")
skills = st.text_area("Apni Skills Likho*", placeholder="Python, Streamlit, GitHub, Data Analysis")

st.subheader("Education")
education = st.text_area("Education Details*", placeholder="B.Tech CSE, XYZ College, 2022-2026")

st.subheader("Experience / Projects")
experience = st.text_area("Experience ya Projects*", placeholder="AI Resume Builder - IBM SkillsBuild Project")

st.divider()

# PDF Banane Ka Function
def create_pdf():
    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font("Arial", 'B', 20)
    pdf.cell(0, 10, 'RESUME', 0, 1, 'C')
    pdf.ln(10)
    
    # Name
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, name, 0, 1, 'C')
    pdf.ln(5)
    
    # Contact Info
    pdf.set_font("Arial", '', 11)
    pdf.cell(0, 8, f"Email: {email} | Phone: {phone}", 0, 1, 'C')
    pdf.ln(10)
    
    # Skills
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, 'SKILLS', 0, 1, 'L')
    pdf.set_font("Arial", '', 11)
    pdf.multi_cell(0, 8, skills)
    pdf.ln(5)
    
    # Education
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, 'EDUCATION', 0, 1, 'L')
    pdf.set_font("Arial", '', 11)
    pdf.multi_cell(0, 8, education)
    pdf.ln(5)
    
    # Experience
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, 'EXPERIENCE / PROJECTS', 0, 1, 'L')
    pdf.set_font("Arial", '', 11)
    pdf.multi_cell(0, 8, experience)
    
    # PDF ko bytes me return karo - Ye sabse important hai
    return pdf.output(dest='S')

# Button Dabane Pe PDF Banao aur Download Do
if st.button("Generate Resume", type="primary"):
    if name and email and phone and skills and education and experience:
        pdf_bytes = create_pdf()
        st.success("Resume Generated Successfully! ✅")
        
        st.download_button(
            label="📥 Download Resume as PDF",
            data=pdf_bytes,
            file_name=f"{name.replace(' ', '_')}_Resume.pdf",
            mime="application/pdf"
        )
    else:
        st.error("Please fill all the required fields marked with *")
