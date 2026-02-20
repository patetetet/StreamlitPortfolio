import streamlit as st
import pandas as pd
import numpy as np
from datetime import date
 
 
st.set_page_config(
    page_title="Joshua Noel Lo's Portfolio",
    page_icon="🚀",
    layout="wide"
)
 
st.sidebar.title("Navigation")
section = st.sidebar.radio(
    "Go to",
    ["Home", "Autobiography", "Portfolio", "Contact"]
)
 
 
 
if section == "Home":
    st.title("Hi, I'm Patricia Mae Rosel!")
    st.subheader("Aspiring Front-End Developer | Game Enthusiast | Crochet Artist")
 
    col1, col2 = st.columns(2)
 
    with col1:
        st.markdown("""
        ### Welcome!
        This is my **autobiography and portfolio with Experiences**. 
        """)
 
    st.success("Use the sidebar to navigate!")
 
elif section == "Autobiography":
    st.header("My Story")
 
    with st.expander("Early Life"):
        st.write("""
        I’m Patricia Mae Rosel, a creative soul who loves turning simple yarn into something beautiful through crochet. I enjoy expressing myself through handmade pieces, but I’m also deeply curious about the digital world. Coding excites me because it challenges my mind and lets me create in a different way. I love playing games, not just for fun, but because they inspire me to learn more and maybe build something of my own one day. I’m someone who’s always learning, always creating, and always growing.
        """)
 
    with st.expander("Education"):
        st.write("""
        - Degree: BSIT  
        - University: Cebu Institute of Technology - University  
        - Graduation Year: 2022–2026
        """)
 
    with st.expander("Interests"):
        st.write("""
        - Programming 
        - Games 
        - UI/UX Design
        - Crochet 
        - Cooking 
        """)
 
    st.markdown("### Learning Progress")
    st.progress(80)
 
 
elif section == "Portfolio":
    st.header("Projects")
 
    tab1, tab2 = st.tabs(["GitHub Projects", "Experiences"])
 
    with tab1:
        st.subheader("GitHub Repositories")
 
        st.markdown("""
        ### My Projects
 
        - **Streamlit Portfolio Website**  
          👉 https://github.com/patetetet   
        """)
 
        st.info("All projects are hosted and version-controlled on GitHub.")

    with tab2:
        st.subheader("Experiences")
 
        st.markdown("""
        ### My Experiences
        - Clinic Assistant
        - Data Entry Specialist  
        """)
 

elif section == "Contact":
    st.header("Contact Me")
 
    with st.form("contact_form"):
        name = st.text_input("Your Name")
        email = st.text_input("Your Email")
        message = st.text_area("Message")
        submitted = st.form_submit_button("Send")
 
        if submitted:
            st.success(f"Thanks {name}! I'll get back to you soon.")
 
    st.markdown("---")
    st.markdown("""
    **Links**
    - GitHub: https://github.com/patetetet   
    """)
 
 
st.markdown("---")
st.caption(f"© {date.today().year} | Built with Love <3")