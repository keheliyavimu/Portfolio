import streamlit as st
from streamlit_lottie import st_lottie
import requests

# ------------- Page Setup -------------
st.set_page_config(
    page_title="Vimukthi Koralage | Portfolio",
    page_icon="💡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ------------- Load CSS -------------
with open("style.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


# ------------- Lottie Animation Loader -------------
def load_lottie(url):
    try:
        r = requests.get(url)
        if r.status_code == 200:
            return r.json()
    except Exception:
        return None
    return None


# ------------- Lottie Animation -------------
lottie_ai = load_lottie("https://assets9.lottiefiles.com/packages/lf20_vnikrcia.json")

# Header Section
st.markdown('<div class="section-title" style="animation-delay:0.2s;">Who I Am</div>', unsafe_allow_html=True)

col1, col2 = st.columns([1, 2])

with col1:
    if lottie_ai:
        st_lottie(lottie_ai, height=180, key="ai_intro")
    else:
        st.image("profile.png", use_container_width=True)

with col2:
    st.markdown("""
    I am a <span class="highlight">relentless problem solver</span> and <span class="highlight">tech innovator</span>.  
    I thrive on taking complex problems and building <span class="highlight">intelligent, impactful solutions</span> that work in the real world.  
    
    My expertise spans AI, ML, NLP, Data Engineering, and Interactive Systems.  
    I spend days iterating, prototyping, and optimizing until the solution is polished, efficient, and creative.
    """, unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)


# ------------- Projects Section -------------
st.markdown('<div class="section-title" style="animation-delay:0.3s;">Projects & Innovations</div>', unsafe_allow_html=True)


# ===== Project 1 =====
with st.container():
    st.markdown('<div class="project-header">Adaptive Math Lesson Planning (AI + SOMs)</div>', unsafe_allow_html=True)

    with st.expander("See Details"):
        st.markdown('<div class="subsection">Problem & Challenge</div>', unsafe_allow_html=True)
        st.markdown("""
        Traditional math teaching often fails to address <span class="highlight">individual learning gaps</span>.  
        The goal was to create a system that dynamically understands each student’s learning behavior and personalizes lessons.
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Solution & Novelty</div>', unsafe_allow_html=True)
        st.markdown("""
        Built a <span class="highlight">dynamic AI-powered system</span> that clusters students using Self-Organizing Maps (SOMs):
        <ul>
        <li>Adaptive ranking of lessons using cognitive and performance data.</li>
        <li>Integration of multi-source datasets: exams, gamified assessments, and study preferences.</li>
        <li>Interactive dashboards for both teachers and students.</li>
        </ul>
        <b>Novelty:</b> Combines unsupervised clustering, cognitive modeling, and dashboard visualization in one ecosystem.
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">What I Did</div>', unsafe_allow_html=True)
        st.markdown("""
        <ul>
        <li>Data cleaning and integration of multi-source datasets.</li>
        <li>Developed SOM-based AI models to identify student learning patterns.</li>
        <li>Designed interactive dashboards with Streamlit and Power BI.</li>
        <li>Iterated 10+ models based on feedback loops and real data testing.</li>
        <li>Published insights in IEEE demonstrating effectiveness.</li>
        </ul>
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Tech & Skills</div>', unsafe_allow_html=True)
        st.markdown("""
        <div>
        <span class="tech">Python</span><span class="tech">NumPy</span><span class="tech">Pandas</span>
        <span class="tech">Self-Organizing Maps</span><span class="tech">Streamlit</span><span class="tech">Power BI</span>
        <span class="tech">Data Analysis</span><span class="tech">Feature Engineering</span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Effort & Iterations</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="effort-box">
        Worked over several weeks, iterated 10+ models, optimized dashboards through multiple feedback loops, tested on real student datasets.
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


# ===== Project 2 =====
with st.container():
    st.markdown('<div class="project-header">Multi-Agent AI System Development</div>', unsafe_allow_html=True)

    with st.expander("See Details"):
        st.markdown('<div class="subsection">Problem & Challenge</div>', unsafe_allow_html=True)
        st.markdown("""
        Manual workflows for research, scoring, and validation are <span class="highlight">time-consuming and error-prone</span>.  
        Goal: create an autonomous multi-agent AI system performing complex tasks reliably and ethically.
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Solution & Novelty</div>', unsafe_allow_html=True)
        st.markdown("""
        Developed a <span class="highlight">multi-agent system</span> where each agent handles a specific task (research, validation, scoring, leaderboard).  
        Agents communicate via REST APIs, utilize NLP and LLMs, and follow Responsible AI principles.

        <b>Novelty:</b> Multi-agent orchestration, LLM integration, and workflow automation reducing manual effort while maintaining precision.
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">What I Did</div>', unsafe_allow_html=True)
        st.markdown("""
        <ul>
        <li>Built independent agent modules with Python and Flask.</li>
        <li>Integrated NLP pipelines and LLMs for structured and unstructured data.</li>
        <li>Developed validation and scoring mechanisms for research workflows.</li>
        <li>Coordinated agent tasks using API-based communication.</li>
        <li>Stress-tested, debugged, and optimized multiple iterations.</li>
        </ul>
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Tech & Skills</div>', unsafe_allow_html=True)
        st.markdown("""
        <div>
        <span class="tech">Python</span><span class="tech">Flask</span><span class="tech">REST APIs</span>
        <span class="tech">NLP</span><span class="tech">LLMs</span><span class="tech">Multi-Agent Systems</span>
        <span class="tech">System Design</span><span class="tech">Automation</span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Effort & Iterations</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="effort-box">
        Developed over weeks with continuous testing, integrated 5+ agent modules, iterated over multiple communication protocols, refined scoring logic, and stress-tested workflows on real datasets.
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ===== Licenses & Certifications =====
st.markdown('<div class="section-title">Licenses & Certifications</div>', unsafe_allow_html=True)

# --- Certification 1 ---
with st.container():
    st.markdown('<div class="project-header">Getting Started with R</div>', unsafe_allow_html=True)
    with st.expander("See Details"):
        st.markdown('<div class="subsection">Overview</div>', unsafe_allow_html=True)
        st.markdown("""
        <p>Issued by <b>Coursera Project Network</b> in <b>Oct 2025</b>.</p>
        <p>This course introduced data manipulation and descriptive analysis using the R programming language.</p>
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Skills & Tools</div>', unsafe_allow_html=True)
        st.markdown("""
        <div>
        <span class="tech">R (Programming Language)</span>
        <span class="tech">Descriptive Analysis</span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Credential</div>', unsafe_allow_html=True)
        st.markdown("""
        <a href="https://www.coursera.org/account/accomplishments/verify/S1DH9KVJ5TKG" target="_blank">
        🎓 View Credential
        </a>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


# --- Certification 2 ---
with st.container():
    st.markdown('<div class="project-header">Python for Data Science, AI & Development</div>', unsafe_allow_html=True)
    with st.expander("See Details"):
        st.markdown('<div class="subsection">Overview</div>', unsafe_allow_html=True)
        st.markdown("""
        <p>Issued by <b>IBM</b> in <b>Aug 2025</b>.</p>
        <p>This certification focused on applying Python for AI and data science with emphasis on Pandas, NumPy, Matplotlib, and OOP concepts.</p>
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Skills & Tools</div>', unsafe_allow_html=True)
        st.markdown("""
        <div>
        <span class="tech">Python</span><span class="tech">Object-Oriented Programming (OOP)</span>
        <span class="tech">Pandas</span><span class="tech">NumPy</span>
        <span class="tech">Matplotlib</span><span class="tech">Web Scraping</span>
        <span class="tech">Data Analysis</span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Credential</div>', unsafe_allow_html=True)
        st.markdown("""
        <a href="https://www.coursera.org/account/accomplishments/verify/MHN4SMFY0SRB" target="_blank">
        🎓 View Credential
        </a>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


# --- Certification 3 ---
with st.container():
    st.markdown('<div class="project-header">Introduction to Business Analysis Using Spreadsheets: Basics</div>', unsafe_allow_html=True)
    with st.expander("See Details"):
        st.markdown('<div class="subsection">Overview</div>', unsafe_allow_html=True)
        st.markdown("""
        <p>Issued by <b>Coursera Project Network</b> in <b>Jul 2025</b>.</p>
        <p>This course provided hands-on experience with spreadsheet-based business analysis and data modeling.</p>
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Skills & Tools</div>', unsafe_allow_html=True)
        st.markdown("""
        <div>
        <span class="tech">Business Analysis</span><span class="tech">Spreadsheets</span>
        <span class="tech">Data Interpretation</span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Credential</div>', unsafe_allow_html=True)
        st.markdown("""
        <a href="https://www.coursera.org/account/accomplishments/verify/ZHHOIUI96SB7" target="_blank">
        🎓 View Credential
        </a>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


st.markdown('<div class="divider"></div>', unsafe_allow_html=True)


# ===== Pet Project =====
st.markdown('<div class="section-title">Pet Project</div>', unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="project-header">Inventho</div>', unsafe_allow_html=True)

    with st.expander("See Details"):
        st.markdown('<div class="subsection">Overview</div>', unsafe_allow_html=True)
        st.markdown("""
        <p>
        <b>Inventho</b> is a science and technology website dedicated to publishing high-quality, research-driven articles across diverse disciplines.  
        The platform blends modern web design, accessibility, and content strategy to engage students and researchers.
        </p>
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Link</div>', unsafe_allow_html=True)
        st.markdown("""
        <a href="https://inventho.com/" target="_blank" style="color:#00e6ff; font-weight:600; font-size:1.05rem;">
        🌐 Visit Inventho
        </a>
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Key Features</div>', unsafe_allow_html=True)
        st.markdown("""
        <ul>
        <li>Modern, responsive web interface for multi-domain science content.</li>
        <li>SEO-optimized article structure for improved discoverability.</li>
        <li>Content moderation pipeline ensuring research credibility.</li>
        </ul>
        """, unsafe_allow_html=True)

        st.markdown('<div class="subsection">Tech Stack</div>', unsafe_allow_html=True)
        st.markdown("""
        <div>
        <span class="tech">HTML</span><span class="tech">CSS</span><span class="tech">SEO</span>
        <span class="tech">Content Strategy</span><span class="tech">Web Design</span>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ------------- Experience Section -------------
st.markdown('<div class="section-title" style="animation-delay:0.4s;">Experience & Research</div>', unsafe_allow_html=True)
st.markdown("""
**Research Analyst Intern – Infintel Research (Jan 2025 – May 2025)**  
- Automated reporting pipelines with Python and Power BI.  
- Built dashboards and streamlined data workflows.

**Education:**  
- BSc (Hons) in IT (Data Science) – SLIIT (2021–2025)  
- BA (Hons) in Business Administration – London Metropolitan University (2019–2022)

**Publications:**  
- IEEE Paper: [Adaptive Mathematics Lesson Planning for Personalized Learning](https://ieeexplore.ieee.org/document/11140449)
""", unsafe_allow_html=True)


st.markdown('<div class="divider"></div>', unsafe_allow_html=True)


# ------------- Footer Section -------------
st.markdown("""
<div class='footer'>
<p>📬 <a href='mailto:keheliyavimu@gmail.com'>keheliyavimu@gmail.com</a> |
🔗 <a href='https://linkedin.com/in/vimukthi-koralage' target='_blank'>LinkedIn</a></p>
<p class='footnote'>© 2025 Vimukthi Koralage — Built with ❤️ using Streamlit</p>
</div>
""", unsafe_allow_html=True)
