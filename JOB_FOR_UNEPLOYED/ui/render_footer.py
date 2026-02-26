import streamlit as st
import os

# Fix: Get project root (ui/ -> project root)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def render_footer(current_page_label: str):
    st.markdown("<br><br><br><br><br><br>", unsafe_allow_html=True)
    page_links = {
        "🏠 Home": "Home.py",
        "📡 JobRadar": "pages/1_📡_JobRadar.py",
        "🔎 JobMatcher": "pages/2_🔎_JobMatcher.py",
        "💼 CareerMatch": "pages/3_💼_CareerMatch.py",
        "📚 SkillBridge": "pages/4_📚_SkillBridge.py",
        "📝 ResumeBuilder": "pages/5_📝_ResumeBuilder.py",
        "🛠️ ATS TuneUp": "pages/6_🛠️_ATS_TuneUp.py"
    }
    page_links.pop(current_page_label, None)
    github_url = "https://github.com/Vivek51-c/opportune-jobMate"
    linkedin_url = "https://www.linkedin.com/in/vivek-kumar-aghicha-06113b346?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app"
    gmail_url = "mailto:vivekkumaraghicha927@.gmail.com"
    st.divider()
    st.caption(
    "<p style='text-align:center'>🚀 <strong>Opportune: JobMate</strong> — an intelligent toolset for resume analysis, role matching, and job automation.</p>"
    "<p style='text-align:center'>Built with ❤️ using Streamlit, spaCy, RapidFuzz and GeminiAPI.</p>",
    unsafe_allow_html=True)
    st.divider()
    col_left, col_right = st.columns([0.4, 0.4])
    with col_left:
        st.markdown("#### 💻 Access the Repo")
        col_gi, col_gl = st.columns([0.1, 0.9], vertical_alignment="center", gap="small")
        st.write("")
        st.markdown("#### 📧 Contact Me", unsafe_allow_html=True)
        col_li, col_ll = st.columns([0.1, 0.99], vertical_alignment="center", gap="small")
        col_ii, col_il = st.columns([0.1, 0.99], vertical_alignment="center", gap="small")
        with col_gi:
            st.image(os.path.join(BASE_DIR, "ui/assets/githublogo.png"), width=20)
        with col_gl:
            st.link_button("GitHub", github_url, type="tertiary")
        with col_li:
            st.image(os.path.join(BASE_DIR, "ui/assets/linkedinlogo.png"), width=20)
        with col_ll:
            st.link_button("LinkedIn", linkedin_url, type="tertiary")
        with col_ii:
            st.image(os.path.join(BASE_DIR, "ui/assets/gmaillogo.png"), width=20)
        with col_il:
            st.write("vivekkumaraghicha927@gmail.com")
    with col_right:
        st.markdown("#### 🔗 Other Links")
        for i, (label, path) in enumerate(page_links.items()):
            st.page_link(path, label=label, use_container_width=True)

    st.divider()
    st.markdown("<p style='font-size: 12px; color: #888; text-align:center'>© 2025 Vivek Kumar Aghicha. All rights reserved.</p>", unsafe_allow_html=True)
    st.divider()
