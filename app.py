import streamlit as st
from fpdf import FPDF

st.title("AI Resume Builder")
st.write("Apna professional resume banayein")

# Input fields
name = st.text_input("Full Name")
email = st.text_input("Email")
phone = st.text_input("Phone Number")
skills = st.text_area("Skills")
education = st.text_area("Education")
experience = st.text_area("Experience")

# Generate Resume Button
if st.button("Generate Resume"):
    st.subheader("Your Resume")
    
    st.write(f"**Name:** {name}")
    st.write(f"**Email:** {email}")
    st.write(f"**Phone:** {phone}")
    st.write(f"**Skills:** {skills}")
    st.write(f"**Education:** {education}")
    st.write(f"**Experience:** {experience}")
    
    st.success("Resume Generated Successfully!")
    
    # PDF Generate Function
    def create_pdf():
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=16)
        pdf.cell(200, 10, txt="Resume", ln=True, align='C')
        pdf.ln(10)
        
        pdf.set_font("Arial", size=12)
        pdf.cell(200, 10, txt=f"Name: {name}", ln=True)
        pdf.cell(200, 10, txt=f"Email: {email}", ln=True)
        pdf.cell(200, 10, txt=f"Phone: {phone}", ln=True)
        pdf.ln(5)
        pdf.multi_cell(0, 10, txt=f"Skills: {skills}")
        pdf.ln(5)
        pdf.multi_cell(0, 10, txt=f"Education: {education}")
        pdf.ln(5)
        pdf.multi_cell(0, 10, txt=f"Experience: {experience}")
        
        return pdf.output(dest='S')
    
    # Download Button
    pdf_file = create_pdf()
    st.download_button(
        label="📄 Download Resume as PDF",
        data=pdf_file,
        file_name=f"{name}_Resume.pdf",
        mime="application/pdf"
    )
    
    # AI Summary Section
    st.markdown("---")
    st.subheader("✨ AI Generated Summary")
    
    summary = f"""Motivated B.Tech CSE student at GNIOT with foundational knowledge in {skills}. Currently building projects in Python and Streamlit. Eager to learn AI/ML technologies and contribute to innovative solutions. Strong problem-solving mindset with a passion for technology."""
    
    st.info(summary)