# -*- coding: utf-8 -*-
"""
Created on Sun Feb  1 21:23:59 2026

@author: Belinda
"""
import streamlit as st
import pandas as pd
import numpy as np

# Title of the app
st.title("Concise Profile of Belinda Moyo")


st.write(
    "<span style='color: steelblue;'>🎓PhD Candidate</span>",
    unsafe_allow_html=True
)

st.write(
    "<span style='color: steelblue;'>🔬 Research Focus: Perovskite Solar Cells</span>",
    unsafe_allow_html=True
)

st.write(f"Research interestes: Renewable and energy storage devices")




# Display basic profile information
st.subheader("Overview")
st.write(f"Motivated scientist with a passion for renewable (green) energy and electrochemical energy conversion devices.I aspire to inspire and mentor students while sharing my enthusiasm for scientific inquiry and discovery.")
st.write(f"Motto: If it doesn’t breathe, it can be conquered!")

st.subheader(f"Certifications")
st.write(f"Certificated Natural Scientist, South African Council for Natural Scientific Professions, (SACNASP) Membership ID: 122805") 

st.subheader("Skills")
st.write("**Knowledge**") 

st.markdown("""
1. Physics
2. Material science
3. Renewable Energy
4. Energy storage
""")

st.write("**Analytical Techniques**") 

st.markdown("""
1. RAMAN & FTIR
2. Gas-sorption analyses
3. Electrochemistry
4. Quantitative analysis
""")

st.write("**Data Analysis and Programming**") 

st.markdown("""
1.  Data Analysis and Interpretation
2. Python programming
3. Machine learning
""")



 #Add a section for publications
st.subheader("📄Publications")


st.write(f"1. Electrochemical analysis of nanoporous carbons derived from activation of polypyrrole for stable supercapacitors")

#download pdf of article

with open("Publication_article.pdf", "rb") as f:
    st.download_button(
        label="📥 Download Publication_article (PDF)",
        data=f,
        file_name="Publication_article.pdf",
        mime="application/pdf"
)

st.write(f"2. Process optimization and electrochemical investigation of nanostructured carbon materials for mixed assembly energy storage devices")
with open("Publication_Dissertation.pdf", "rb") as f:
    st.download_button(
        label="📥 Download Publication_Dissertation (PDF)",
        data=f,
        file_name="Process optimization and electrochemical investigation of nanostructured carbon materials for mixed assembly energy storage devices.pdf",
        mime="application/pdf"
)       

st.subheader(f"Hobbies")
st.markdown("""
1. Hiking
2. Cycling
3. Gardening
3. Crocheting
""")


# Add a contact section
st.subheader("Contact details")
email = "belinda.moyo@ymail.com"
st.write(f"For more information, you can contact me at {email}.")