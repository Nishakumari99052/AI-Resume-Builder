import streamlit as st
from fpdf import FPDF

st.set_page_config(page_title="AI Resume Builder", page_icon="📄")
st.title("📄 AI Resume Builder")
st.write("**Apna professional resume banayein**")
st.divider()

name = st.text_input("Full Name*")
email = st.text_input("Email*")
phone = st.text_input("Phone Number*")
skills = st.text_area("Skills*")
education = st.text_area("Education*")
experience = st.text_area("Experience / Projects*")

st.divider()

def create_pdf():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, 'RESUME', 0, 1, 'C')
    pdf.ln(10)
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, name.strip(), 0, 1, 'L')
    pdf.set_font("Arial", '', 11)
    pdf.cell(0, 8, f"Email: {email.strip()} | Phone: {phone.strip()}", 0, 1, 'L')
    pdf.ln(8)
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 8, 'SKILLS', 0, 1, 'L')
    pdf.set_font("Arial", '', 11)
    pdf.multi_cell(0, 6, skills.strip())
    pdf.ln(4)
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 8, 'EDUCATION', 0, 1, 'L')
    pdf.set_font("Arial", '', 11)
    pdf.multi_cell(0, 6, education.strip())
    pdf.ln(4)
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 8, 'EXPERIENCE / PROJECTS', 0, 1, 'L')
    pdf.set_font("Arial", '', 11)
    pdf.multi_cell(0, 6, experience.strip())
    return pdf.output(dest='S').encode('latin-1')

if st.button("Generate Resume", type="primary"):
    if name.strip() and email.strip() and phone.strip() and skills.strip() and education.strip() and experience.strip():
        pdf_data = create_pdf()
        st.success("Resume Generated Successfully! ✅")
        st.balloons()
        st.download_button(
            label="📥 Download Resume as PDF",
            data=pdf_data,
            file_name=f"{name.replace(' ', '_')}_Resume.pdf",
            mime="application/pdf"
        )
    else:
        st.error("Please fill all the required fields marked with *")
