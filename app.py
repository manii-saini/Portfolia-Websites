import streamlit as st
import json
import base64
import plotly.graph_objects as go
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Manish Kumar Saini | Software Developer & AI Engineer",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---- SESSION STATE INITIALIZATION ----
if 'theme' not in st.session_state:
    st.session_state.theme = 'dark'

if 'theme_toggle_pressed' not in st.session_state:
    st.session_state.theme_toggle_pressed = False

if 'menu_open' not in st.session_state:
    st.session_state.menu_open = False

if 'typewriter_running' not in st.session_state:
    st.session_state.typewriter_running = False

if 'role_index' not in st.session_state:
    st.session_state.role_index = 0

if 'char_index' not in st.session_state:
    st.session_state.char_index = 0

if 'is_deleting' not in st.session_state:
    st.session_state.is_deleting = False

# ---- APPLY THEME ----
theme = st.session_state.theme
if theme == 'dark':
    root_data_theme = 'dark'
    bg_color = '#0d0d1a'
else:
    root_data_theme = 'light'
    bg_color = '#f6f6fb'

# Set data theme attribute
st.markdown(f"""
    <meta name="theme-color" content="{bg_color}">
    <script>
        document.documentElement.setAttribute('data-theme', '{root_data_theme}');
    </script>
""", unsafe_allow_html=True)

# ---- ROLES FOR TYPEWRITER ----
roles = [
    'Software Developer',
    'B.Tech CSE Student',
    'ML & Gen AI Enthusiast',
    'Agentic AI & LangGraph Developer',
    'APK Analyst'
]

# ---- HELPER: Build typewriter JS ----
def build_typewriter_script():
    """Build the typewriter JavaScript as a string, avoiding f-string curly brace issues."""
    # We use .format() with explicit placeholder names to avoid curly brace conflicts
    js = """
<script>
(function() {{
    const roleText = document.getElementById('role-text');
    const roles = {roles};
    const roleDisplay = document.querySelector('.role-text');
    
    let roleIndex = {role_index};
    let charIndex = {char_index};
    let isDeleting = {is_deleting};
    let isRunning = {is_running};
    
    function typeWriter() {{
        const current = roles[roleIndex];
        
        if (isDeleting) {{
            roleDisplay.textContent = current.substring(0, charIndex - 1);
            charIndex--;
        }} else {{
            roleDisplay.textContent = current.substring(0, charIndex + 1);
            charIndex++;
        }}
        
        let delay = isDeleting ? 60 : 100;
        
        if (!isDeleting && charIndex === current.length) {{
            delay = 1800;
            isDeleting = true;
        }} else if (isDeleting && charIndex === 0) {{
            isDeleting = false;
            roleIndex = (roleIndex + 1) % roles.length;
            delay = 300;
        }}
        
        setTimeout(typeWriter, delay);
    }}
    
    // Start only if not in reduced motion
    if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {}
    typeWriter();
}})();
</script>
""".format(
        roles=json.dumps(roles),
        role_index=st.session_state.role_index,
        char_index=st.session_state.char_index,
        is_deleting=str(st.session_state.is_deleting),
        is_running=str(st.session_state.typewriter_running).lower()
    )
    return js

# ---- NAVBAR SCROLL STATE ----
st.session_state.last_scroll_pos = 0
st.session_state.scroll_progress = 0

# ---- HERO SECTION ----
st.markdown("""
<div style="
    position: fixed; top: 0; left: 0; right: 0; z-index: 1000;
    padding: 0 2rem; transition: background 0.3s, backdrop-filter 0.3s, box-shadow 0.3s, border-color 0.3s;
    border-bottom: 1px solid transparent;
    background: rgba(13, 13, 26, 0.85);
">
    <div style="max-width: 1180px; margin: 0 auto; display: flex; align-items: center; justify-content: space-between; height: 72px;">
        <a href="#home" class="nav-logo" aria-label="Manish Kumar Saini -- back to top" style="
            font-size: 1.6rem; font-weight: 800;
            background: linear-gradient(135deg, #6c63ff, #00d4aa);
            -webkit-background-clip: text; -webkit-text-fill-color: transparent;
            background-clip: text; letter-spacing: 2px;">
            MKS
        </a>
        <ul class="nav-links" id="nav-links" style="
            display: flex; gap: 2rem;
        ">
            <li><a href="#about" class="nav-link">About</a></li>
            <li><a href="#skills" class="nav-link">Skills</a></li>
            <li><a href="#projects" class="nav-link">Projects</a></li>
            <li><a href="#experience" class="nav-link">Experience</a></li>
            <li><a href="#education" class="nav-link">Education</a></li>
            <li><a href="#contact" class="nav-link">Contact</a></li>
        </ul>
        <div class="nav-actions">
            <button class="icon-btn theme-toggle" style="
                width: 40px; height: 40px; border-radius: 50%; border: 1px solid var(--border);
                background: var(--bg-elevated); color: var(--text-muted);
                display: flex; align-items: center; justify-content: cursor: pointer;"
                aria-label="Switch to light theme" title="Toggle theme">
                <i class="fa fa-sun" aria-hidden="true"></i>
                <i class="fa fa-moon" aria-hidden="true"></i>
            </button>
            <button class="hamburger" style="
                display: none; flex-direction: column; gap: 5px; background: none; border: none;
                cursor: pointer; padding: 6px; border-radius: 6px;"
                aria-label="Toggle menu" aria-expanded="false" aria-controls="nav-links">
                <span></span><span></span><span></span>
            </button>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ---- TYPEWRITER ANIMATION ----
st.markdown(build_typewriter_script(), unsafe_allow_html=True)

# ---- ABOUT SECTION ----
st.markdown("""
<section id="about" class="section">
    <div class="container">
        <h2 class="section-title">About <span>Me</span></h2>
        <div class="about-grid">
            <div class="about-avatar">
                <div class="avatar-ring">
                    <img src="WhatsApp Image 2026-04-08 at 22.22.51.jpeg" alt="Portrait of Manish Kumar Saini"
                        class="avatar-photo" width="160" height="160" loading="lazy" />
                </div>
                <div class="about-location">
                    <i class="fa fa-map-marker-alt" aria-hidden="true"></i> Dausa, Rajasthan
                </div>
                <div class="about-social-mini">
                    <a href="https://linkedin.com/in/manish-kumar-saini-7aa3b2288" target="_blank"
                        rel="noopener noreferrer" aria-label="LinkedIn">
                        <i class="fab fa-linkedin"></i></a>
                    <a href="https://github.com/manii-saini" target="_blank" rel="noopener noreferrer"
                        aria-label="GitHub"><i class="fab fa-github"></i></a>
                    <a href="https://leetcode.com/u/manii_9571" target="_blank"
                        rel="noopener noreferrer" aria-label="LeetCode"><i class="fa fa-code"></i></a>
                </div>
            </div>
            <div class="about-text">
                <p>
                    Results-driven B.Tech Computer Science student with a <strong>CGPA of 8.99</strong>, hands-on expertise
                    in software development, Data Structures &amp; Algorithms, Object-Oriented Programming, Machine Learning,
                    Deep Learning, and Generative AI.
                </p>
                <p>
                    Experienced in reverse engineering, static analysis, and building real-world applications -- from industrial
                    web apps and AI-powered Android apps to Gen AI solutions with RAG, LLMs and multi-agent systems. Seeking a
                    <strong>software developer internship</strong> to apply problem-solving skills and deliver high-quality,
                    scalable solutions in an agile development environment.
                </p>

                <div class="about-facts">
                    <div class="fact-card">
                        <span class="fact-icon"><i class="fa fa-language" aria-hidden="true"></i></span>
                        <div>
                            <h4>Languages</h4>
                            <p>Hindi, English</p>
                        </div>
                    </div>
                    <div class="fact-card">
                        <span class="fact-icon"><i class="fa fa-futbol" aria-hidden="true"></i></span>
                        <div>
                            <h4>Hobbies</h4>
                            <p>Cricket, Exploring New Technologies</p>
                        </div>
                    </div>
                </div>

                <div class="about-tags">
                    <span><i class="fa fa-code" aria-hidden="true"></i> Software Developer</span>
                    <span><i class="fa fa-brain" aria-hidden="true"></i> ML & Gen AI Enthusiast</span>
                    <span><i class="fa fa-shield-alt" aria-hidden="true"></i> APK Analyst</span>
                    <span><i class="fa fa-robot" aria-hidden="true"></i> Agentic AI</span>
                </div>
            </div>
        </div>
    </div>
</section>
""", unsafe_allow_html=True)

# ---- SKILLS SECTION ----
st.markdown("""
<section id="skills" class="section section-alt">
    <div class="container">
        <h2 class="section-title">Technical <span>Skills</span></h2>
        <div class="skills-grid">
            <div class="skill-card">
                <div class="skill-icon"><i class="fa fa-terminal" aria-hidden="true"></i></div>
                <h3>Languages</h3>
                <div class="skill-tags">
                    <span>C</span><span>C++</span><span>Java</span><span>Python</span>
                </div>
            </div>

            <div class="skill-card">
                <div class="skill-icon"><i class="fa fa-sitemap" aria-hidden="true"></i></div>
                <h3>Core CS</h3>
                <div class="skill-tags">
                    <span>DSA</span><span>OOP</span><span>SDLC</span><span>Multithreading</span>
                </div>
            </div>

            <div class="skill-card">
                <div class="skill-icon"><i class="fa fa-robot" aria-hidden="true"></i></div>
                <h3>Machine Learning</h3>
                <div class="skill-tags">
                    <span>Supervised Learning</span><span>Unsupervised Learning</span><span>Reinforcement Learning</span>
                </div>
            </div>

            <div class="skill-card">
                <div class="skill-icon"><i class="fa fa-brain" aria-hidden="true"></i></div>
                <h3>Deep Learning</h3>
                <div class="skill-tags">
                    <span>Neuron</span><span>Perceptron</span><span>Propagation</span><span>Hyperparameter Tuning</span>
                </div>
            </div>

            <div class="skill-card">
                <div class="skill-icon"><i class="fa fa-comments" aria-hidden="true"></i></div>
                <h3>Generative AI & Agentic AI</h3>
                <div class="skill-tags">
                    <span>RAG</span><span>LLM</span><span>NLP</span><span>LangChain</span><span>LangGraph</span>
                    <span>MCP</span><span>API</span><span>AI Agents</span><span>Agentic AI</span>
                    <span>Open & Closed-Source Models</span>
                </div>
            </div>

            <div class="skill-card">
                <div class="skill-icon"><i class="fa fa-magic" aria-hidden="true"></i></div>
                <h3>AI Tools</h3>
                <div class="skill-tags">
                    <span>Claude AI</span><span>Claude Code</span><span>OpenCode</span><span>ChatGPT</span>
                    <span>Gemini</span><span>Manus</span><span>NotebookLM</span><span>Google AI Studio</span><span>Google Labs</span>
                </div>
            </div>

            <div class="skill-card">
                <div class="skill-icon"><i class="fa fa-cubes" aria-hidden="true"></i></div>
                <h3>Containerization</h3>
                <div class="skill-tags">
                    <span>Docker</span><span>Kubernetes</span>
                </div>
            </div>

            <div class="skill-card">
                <div class="skill-icon"><i class="fa fa-database" aria-hidden="true"></i></div>
                <h3>Database & DBMS</h3>
                <div class="skill-tags">
                    <span>MySQL</span><span>PostgreSQL</span><span>SQL Queries</span><span>CRUD</span>
                </div>
            </div>

            <div class="skill-card">
                <div class="skill-icon"><i class="fa fa-network-wired" aria-hidden="true"></i></div>
                <h3>Networks</h3>
                <div class="skill-tags">
                    <span>Computer Networks</span><span>TCP/IP</span><span>HTTP/HTTPS</span>
                </div>
            </div>

            <div class="skill-card">
                <div class="skill-icon"><i class="fa fa-desktop" aria-hidden="true"></i></div>
                <h3>Operating Systems</h3>
                <div class="skill-tags">
                    <span>Windows</span><span>Linux/Ubuntu</span>
                </div>
            </div>

            <div class="skill-card">
                <div class="skill-icon"><i class="fa fa-bug" aria-hidden="true"></i></div>
                <h3>Profiling & Debugging</h3>
                <div class="skill-tags">
                    <span>Boost Graph</span><span>Flame Graph</span><span>Sanitizer</span><span>Valgrind</span>
                </div>
            </div>

            <div class="skill-card">
                <div class="skill-icon"><i class="fa fa-tools" aria-hidden="true"></i></div>
                <h3>Tools</h3>
                <div class="skill-tags">
                    <span>Git</span><span>GitHub</span><span>VS Code</span><span>Jupyter</span>
                    <span>Google Colab</span><span>Apktool</span><span>JADX</span>
                </div>
            </div>
        </div>
    </div>
</section>
""", unsafe_allow_html=True)

# ---- PROJECTS SECTION ----
st.markdown("""
<section id="projects" class="section">
    <div class="container">
        <h2 class="section-title">My <span>Projects</span></h2>
        <div class="projects-grid">
""", unsafe_allow_html=True)

# Project 1: ResearchMind
st.markdown("""
            <div class="project-card featured">
                <div class="project-header">
                    <div class="project-icon"><i class="fa fa-flask" aria-hidden="true"></i></div>
                    <div class="project-links">
                        <a href="https://research-agent-system.streamlit.app"
                            target="_blank" rel="noopener noreferrer" title="Live Demo"
                            aria-label="ResearchMind live demo"><i class="fa fa-external-link-alt"
                                aria-hidden="true"></i></a>
                    </div>
                </div>
                <span class="badge-featured"><i class="fa fa-star" aria-hidden="true"></i> Featured</span>
                <h3>ResearchMind</h3>
                <p class="project-subtitle">Multi-Agent AI Research System</p>
                <p class="project-desc">
                    A multi-agent AI research assistant that automates web research and generates structured
                    research reports.
                </p>
                <ul class="project-highlights">
                    <li>Tavily web search paired with BeautifulSoup for scraping and cleaning relevant page content</li>
                    <li>Writer & Critic chains built with LangChain and the OpenAI API to generate, evaluate and iteratively improve reports</li>
                    <li>Sequential LCEL workflow combining search, content extraction, report generation and evaluation</li>
                </ul>
                <div class="project-footer">
                    <div class="project-stack">
                        <span>Python</span><span>LangChain</span><span>OpenAI API</span><span>Tavily API</span>
                        <span>BeautifulSoup</span><span>LCEL</span>
                    </div>
                    <a class="project-cta" href="https://research-agent-system.streamlit.app"
                        target="_blank" rel="noopener noreferrer">
                        Live Demo <i class="fa fa-arrow-right" aria-hidden="true"></i>
                    </a>
                </div>
            </div>
""", unsafe_allow_html=True)

# Project 2: SmartScan AI
st.markdown("""
            <div class="project-card">
                <div class="project-header">
                    <div class="project-icon"><i class="fa fa-camera" aria-hidden="true"></i></div>
                    <div class="project-links">
                        <a href="https://play.google.com/store/apps/details?id=com.smartscanai.app"
                            target="_blank" rel="noopener noreferrer" title="Google Play Store"
                            aria-label="SmartScan AI on Google Play"><i class="fab fa-google-play"
                                aria-hidden="true"></i></a>
                    </div>
                </div>
                <h3>SmartScan AI</h3>
                <p class="project-subtitle">AI-Powered Android App</p>
                <p class="project-desc">
                    Android application built with Java and the Camera2 API that captures and scans real-world
                    objects in real-time, then delivers detailed AI-generated descriptions via the OpenAI Vision API.
                    Available on the Google Play Store.
                </p>
                <ul class="project-highlights">
                    <li>Camera2 API for real-time image capture &amp; scanning</li>
                    <li>OpenAI Vision API integration via REST API with JSON parsing</li>
                    <li>Efficient image processing and asynchronous API communication for smooth real-time UX</li>
                </ul>
                <div class="project-footer">
                    <div class="project-stack">
                        <span>Java</span><span>Android</span><span>OpenAI Vision API</span><span>Camera2 API</span>
                        <span>REST API</span>
                    </div>
                    <a class="project-cta" href="https://play.google.com/store/apps/details?id=com.smartscanai.app"
                        target="_blank" rel="noopener noreferrer">
                        Play Store <i class="fa fa-arrow-right" aria-hidden="true"></i>
                    </a>
                </div>
            </div>
""", unsafe_allow_html=True)

# Project 3: AI Travel Planning System
st.markdown("""
            <div class="project-card">
                <div class="project-header">
                    <div class="project-icon"><i class="fa fa-plane" aria-hidden="true"></i></div>
                    <div class="project-links">
                        <span class="badge-private"><i class="fa fa-lock" aria-hidden="true"></i> Private</span>
                    </div>
                </div>
                <h3>AI Travel Planning System</h3>
                <p class="project-subtitle">Multi-Agent AI Application</p>
                <p class="project-desc">
                    A real-world multi-agent AI system that automatically generates complete, budget-constrained travel
                    plans. Four specialized agents (Flight Search, Hotel Search, Itinerary, and Final Response) are
                    orchestrated as a LangGraph workflow, backed by PostgreSQL conversation memory with an interactive
                    Streamlit interface to generate and download itineraries.
                </p>
                <ul class="project-highlights">
                    <li>LangGraph workflow coordinating 4 specialized AI agents with agent-to-agent collaboration</li>
                    <li>Real-time flight &amp; hotel data via AviationStack and Tavily APIs</li>
                    <li>Groq-hosted Llama 3.3 70B with PostgreSQL-based memory for contextual multi-turn planning</li>
                </ul>
                <div class="project-footer">
                    <div class="project-stack">
                        <span>LangGraph</span><span>LangChain</span><span>Groq</span><span>Llama 3.3 70B</span>
                        <span>PostgreSQL</span><span>Streamlit</span><span>Tavily API</span><span>AviationStack API</span>
                        <span>Python</span>
                    </div>
                    <a class="project-cta" href="https://ai-travel-planning-multi-agent-system-ubgdte5ox3ue5ywfdahh6e.streamlit.app/"
                        target="_blank" rel="noopener noreferrer">
                        Live Demo <i class="fa fa-arrow-right" aria-hidden="true"></i>
                    </a>
                </div>
            </div>
""", unsafe_allow_html=True)

# ---- NEW PROJECT: Chat With Your PDF ----
st.markdown("""
            <div class="project-card">
                <div class="project-header">
                    <div class="project-icon"><i class="fa fa-file-pdf" aria-hidden="true"></i></div>
                    <div class="project-links">
                        <a href="https://chat-with-your-pdf-streamlit-app-xxxx.streamlit.app"
                            target="_blank" rel="noopener noreferrer" title="Live Demo"
                            aria-label="Chat With Your PDF live demo"><i class="fa fa-external-link-alt"
                                aria-hidden="true"></i></a>
                    </div>
                </div>
                <h3>Chat With Your PDF</h3>
                <p class="project-subtitle">RAG-Based AI Application</p>
                <p class="project-desc">
                    AI-powered application that allows users to upload PDF documents and ask questions about their content,
                    receiving relevant, context-based answers without manually searching through lengthy documents.
                </p>
                <ul class="project-highlights">
                    <li>PDF Upload and text extraction using PyPDFLoader</li>
                    <li>Text splitting using RecursiveCharacterTextSplitter (Chunk Size: 500, Overlap: 50)</li>
                    <li>Embedding generation using nomic-embed-text</li>
                    <li>Vector storage using FAISS</li>
                    <li>Retrieve Top 3 relevant chunks using FAISS semantic search</li>
                    <li>Generate context-based answers using Llama 3.2 through Ollama</li>
                    <li>Display answers with source page references</li>
                </ul>
                <div class="project-footer">
                    <div class="project-stack">
                        <span>Python</span><span>LangChain</span><span>Streamlit</span><span>FAISS</span>
                        <span>Ollama</span><span>Llama 3.2</span><span>nomic-embed-text</span><span>PyPDFLoader</span>
                    </div>
                    <a class="project-cta" href="https://chat-with-your-pdf-streamlit-app-xxxx.streamlit.app"
                        target="_blank" rel="noopener noreferrer">
                        Live Demo <i class="fa fa-arrow-right" aria-hidden="true"></i>
                    </a>
                </div>
            </div>
""", unsafe_allow_html=True)

# ---- NEW PROJECT: AI Personal Assistant Using MCP ----
st.markdown("""
            <div class="project-card">
                <div class="project-header">
                    <div class="project-icon"><i class="fa fa-robot" aria-hidden="true"></i></div>
                    <div class="project-links">
                        <a href="https://ai-personal-assistant-mcp-streamlit-app-xxxx.streamlit.app"
                            target="_blank" rel="noopener noreferrer" title="Live Demo"
                            aria-label="AI Personal Assistant MCP live demo"><i class="fa fa-external-link-alt"
                                aria-hidden="true"></i></a>
                    </div>
                </div>
                <h3>AI Personal Assistant Using MCP</h3>
                <p class="project-subtitle">Model Context Protocol Assistant</p>
                <p class="project-desc">
                    AI-powered personal assistant that understands user queries, identifies the appropriate tool,
                    and performs real-world tasks through the Model Context Protocol (MCP).
                </p>
                <ul class="project-highlights">
                    <li>Calculator tool: Performs addition, subtraction, multiplication, and division</li>
                    <li>Date & Time tool: Retrieves current date, time, and identifies the current day</li>
                    <li>Notes Management tool: Creates, searches, and retrieves previously saved notes</li>
                    <li>MCP client-server architecture with FastMCP communication</li>
                    <li>LLM (Ollama) decides which tool is required for each query</li>
                </ul>
                <div class="project-footer">
                    <div class="project-stack">
                        <span>Python</span><span>Streamlit</span><span>Ollama</span>
                        <span>MCP Python SDK</span><span>FastMCP</span><span>JSON</span><span>Asyncio</span>
                    </div>
                    <a class="project-cta" href="https://ai-personal-assistant-mcp-streamlit-app-xxxx.streamlit.app"
                        target="_blank" rel="noopener noreferrer">
                        Live Demo <i class="fa fa-arrow-right" aria-hidden="true"></i>
                    </a>
                </div>
            </div>
""", unsafe_allow_html=True)

# ---- CLOSE PROJECTS GRID ----
st.markdown("""
        </div>
    </section>
""", unsafe_allow_html=True)

# ---- EXPERIENCE SECTION ----
st.markdown("""
<section id="experience" class="section section-alt">
    <div class="container">
        <h2 class="section-title">Work <span>Experience</span></h2>
        <div class="timeline">
            <div class="timeline-item">
                <div class="timeline-dot" aria-hidden="true"></div>
                <div class="timeline-content">
                    <div class="timeline-meta">
                        <span class="timeline-date"><i class="fa fa-calendar" aria-hidden="true"></i>
                            May 2026 – Jun 2026 (45 Days)</span>
                        <span class="timeline-badge">Internship</span>
                    </div>
                    <h3>Software Engineering Intern</h3>
                    <p class="timeline-org"><i class="fa fa-building" aria-hidden="true"></i>
                        JRS Innovation Solutions Inc, Jaipur</p>
                    <ul class="timeline-points">
                        <li>Contributed to the development of industrial web applications for the <strong>Shift Logbook</strong>
                            and <strong>Predictive Maintenance</strong> modules.</li>
                        <li>Developed responsive web pages, resolved UI and functionality issues, and collaborated with the
                            team to enhance performance and user experience.</li>
                        <li>Supported backend functionality and debugging for an ongoing <strong>Android application</strong>,
                            and participated in an <strong>Issue Tracker</strong> project using Git and GitHub.</li>
                    </ul>
                    <div class="timeline-tech">
                        <span>Web Development</span><span>Android</span><span>Debugging</span><span>Git</span>
                        <span>GitHub</span>
                    </div>
                </div>
            </div>

            <div class="timeline-item">
                <div class="timeline-dot" aria-hidden="true"></div>
                <div class="timeline-content">
                    <div class="timeline-meta">
                        <span class="timeline-date"><i class="fa fa-calendar" aria-hidden="true"></i>
                            Feb 2026 – Mar 2026 (2 Months)</span>
                        <span class="timeline-badge">Research Intern</span>
                    </div>
                    <h3>UAV Android APK Deobfuscation Framework</h3>
                    <p class="timeline-org"><i class="fa fa-university" aria-hidden="true"></i>
                        Government Engineering College, Ajmer (GEC Ajmer)</p>
                    <ul class="timeline-points">
                        <li>Developed an <strong>SMT-based framework</strong> for deobfuscating UAV Android APKs by
                            modeling obfuscated control flow as constraint systems and simplifying them with the
                            <strong>Z3 SMT Solver</strong>, integrating <strong>Androguard</strong> and <strong>Triton</strong>
                            for static and symbolic analysis.</li>
                        <li>Designed the system for <strong>pattern-independent deobfuscation</strong> of unseen obfuscation
                            techniques while preserving UAV-specific operational semantics.</li>
                        <li>Contributed to an APK analysis tool that extracts permissions, detects obfuscation techniques
                            such as <strong>control flow flattening</strong> and renaming, and generates structured
                            inspection reports.</li>
                    </ul>
                    <div class="timeline-tech">
                        <span>Androguard</span><span>Triton</span><span>Z3 SMT Solver</span><span>Apktool</span>
                        <span>JADX</span><span>Static & Symbolic Analysis</span>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>
""", unsafe_allow_html=True)

# ---- EDUCATION SECTION ----
st.markdown("""
<section id="education" class="section">
    <div class="container">
        <h2 class="section-title">My <span>Education</span></h2>
        <div class="edu-grid">

            <div class="edu-card active">
                <div class="edu-icon"><i class="fa fa-graduation-cap" aria-hidden="true"></i></div>
                <div class="edu-info">
                    <h3>B.Tech – Computer Science &amp; Engineering</h3>
                    <p class="edu-institution">Government Engineering College, Ajmer (GEC Ajmer)</p>
                    <div class="edu-meta">
                        <span><i class="fa fa-calendar" aria-hidden="true"></i> 2023 – 2027 (Expected)</span>
                        <span class="edu-score highlight"><i class="fa fa-star" aria-hidden="true"></i>
                            CGPA: 8.99 / 10</span>
                    </div>
                </div>
            </div>

            <div class="edu-card">
                <div class="edu-icon"><i class="fa fa-school" aria-hidden="true"></i></div>
                <div class="edu-info">
                    <h3>Senior Secondary (12th)</h3>
                    <p class="edu-institution">Jyotiba Phule Adaresh VM Sr. Sec. School</p>
                    <div class="edu-meta">
                        <span class="edu-score"><i class="fa fa-percent" aria-hidden="true"></i> 83%</span>
                    </div>
                </div>
            </div>

            <div class="edu-card">
                <div class="edu-icon"><i class="fa fa-book" aria-hidden="true"></i></div>
                <div class="edu-info">
                    <h3>Secondary (10th)</h3>
                    <p class="edu-institution">Govt. Var. Upd. School</p>
                    <div class="edu-meta">
                        <span class="edu-score"><i class="fa fa-percent" aria-hidden="true"></i> 63%</span>
                    </div>
                </div>
            </div>
        </div>

        <!-- Certifications -->
        <h3 class="sub-title">Certifications</h3>
        <div class="cert-grid">
            <div class="cert-card">
                <i class="fa fa-certificate" aria-hidden="true"></i>
                <div>
                    <h4>C</h4>
                    <p>Aptech Coaching Center, Ajmer</p>
                </div>
            </div>
            <div class="cert-card">
                <i class="fa fa-certificate" aria-hidden="true"></i>
                <div>
                    <h4>Java</h4>
                    <p>Programming Express Coaching Center, Ajmer</p>
                </div>
            </div>
        </div>

        <!-- Intern Certifications -->
        <h3 class="sub-title">Intern Certifications</h3>
        <div class="cert-grid">
            <div class="cert-card">
                <i class="fa fa-briefcase" aria-hidden="true"></i>
                <div>
                    <h4>Software Engineering Intern</h4>
                    <p>JRS Innovation Solutions Inc, Jaipur</p>
                </div>
            </div>
            <div class="cert-card">
                <i class="fa fa-file-code" aria-hidden="true"></i>
                <div>
                    <h4>Java Assessment Test</h4>
                    <p>Infotact Solutions</p>
                </div>
            </div>
        </div>

        <!-- Competitive Coding -->
        <h3 class="sub-title">Competitive Coding</h3>
        <div class="cert-grid">
            <a class="cert-card" href="https://leetcode.com/u/manii_9571" target="_blank" rel="noopener noreferrer">
                <i class="fa fa-code" aria-hidden="true"></i>
                <div>
                    <h4>LeetCode — manii_9571</h4>
                    <p>Solved DSA problems across Arrays, Strings, Linked Lists, Trees &amp; Dynamic Programming</p>
                </div>
                <i class="fa fa-arrow-right cert-arrow" aria-hidden="true"></i>
            </a>
        </div>
    </div>
</section>
""", unsafe_allow_html=True)

# ---- CONTACT SECTION ----
st.markdown("""
<section id="contact" class="section section-alt">
    <div class="container">
        <h2 class="section-title">Get In <span>Touch</span></h2>
        <p class="contact-intro">
            I'm actively looking for software developer internship opportunities. Feel free to reach out -- I'd love
            to connect!
        </p>
        <div class="contact-actions">
            <a href="mailto:sainimk4735@gmail.com" class="btn btn-primary">
                <i class="fa fa-paper-plane" aria-hidden="true"></i> Send an Email
            </a>
            <button type="button" class="btn btn-outline" id="copy-email">
                <i class="fa fa-copy" aria-hidden="true"></i> <span>Copy Email</span>
            </button>
            <a href="Manish_Kumar_Saini_new_software_Resume.pdf" class="btn btn-ghost" download>
                <i class="fa fa-download" aria-hidden="true"></i> Download Resume
            </a>
        </div>
        <div class="contact-grid">
            <a class="contact-card" href="mailto:sainimk4735@gmail.com">
                <i class="fa fa-envelope" aria-hidden="true"></i>
                <div>
                    <h4>Email</h4>
                    <p>sainimk4735@gmail.com</p>
                </div>
            </a>
            <a class="contact-card" href="tel:+919571483164">
                <i class="fa fa-phone" aria-hidden="true"></i>
                <div>
                    <h4>Phone</h4>
                    <p>+91-9571483164</p>
                </div>
            </a>
            <a class="contact-card" href="https://linkedin.com/in/manish-kumar-saini-7aa3b2288"
                target="_blank" rel="noopener noreferrer">
                <i class="fab fa-linkedin" aria-hidden="true"></i>
                <div>
                    <h4>LinkedIn</h4>
                    <p>manish-kumar-saini</p>
                </div>
            </a>
            <a class="contact-card" href="https://github.com/manii-saini" target="_blank" rel="noopener noreferrer">
                <i class="fab fa-github" aria-hidden="true"></i>
                <div>
                    <h4>GitHub</h4>
                    <p>manii-saini</p>
                </div>
            </a>
            <a class="contact-card" href="https://leetcode.com/u/manii_9571" target="_blank"
                rel="noopener noreferrer">
                <i class="fa fa-code" aria-hidden="true"></i>
                <div>
                    <h4>LeetCode</h4>
                    <p>manii_9571</p>
                </div>
            </a>
        </div>
    </div>
</section>
""", unsafe_allow_html=True)

# ---- FOOTER ----
st.markdown("""
<footer class="footer">
    <div class="container">
        <a href="#home" class="footer-logo" aria-label="Back to top">MKS</a>
        <p class="footer-text">Designed & Built by <strong>Manish Kumar Saini</strong></p>
        <p class="footer-sub">B.Tech CSE Student | GEC Ajmer | 2026</p>
        <div class="footer-socials">
            <a href="mailto:sainimk4735@gmail.com" aria-label="Email"><i class="fa fa-envelope"
                aria-hidden="true"></i></a>
            <a href="https://linkedin.com/in/manish-kumar-saini-7aa3b2288" target="_blank"
                rel="noopener noreferrer" aria-label="LinkedIn"><i class="fab fa-linkedin"></i></a>
            <a href="https://github.com/manii-saini" target="_blank" rel="noopener noreferrer"
                aria-label="GitHub"><i class="fab fa-github"></i></a>
            <a href="https://leetcode.com/u/manii_9571" target="_blank" rel="noopener noreferrer"
                aria-label="LeetCode"><i class="fa fa-code"></i></a>
        </div>
    </div>
</footer>
""", unsafe_allow_html=True)

# ---- BACK TO TOP ----
st.markdown("""
<button class="back-to-top" aria-label="Back to top" title="Back to top">
    <i class="fa fa-arrow-up" aria-hidden="true"></i>
</button>
""", unsafe_allow_html=True)

# ---- JAVASCRIPT FOR INTERACTIVITY ----
# Theme toggle
st.markdown("""
<script>
document.addEventListener('DOMContentLoaded', function() {
    const html = document.documentElement;
    const themeMeta = document.querySelector('meta[name="theme-color"]');
    
    var t = localStorage.getItem('mks-theme');
    if (!t) {
        t = window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
    }
    html.setAttribute('data-theme', t);
    themeMeta.setAttribute('content', t === 'dark' ? '#0d0d1a' : '#f6f6fb');
});
</script>
""", unsafe_allow_html=True)

# Hamburger menu and other JS
st.markdown("""
<script>
document.addEventListener('DOMContentLoaded', function() {
    // Close mobile menu on link click
    document.querySelectorAll('.nav-links a').forEach(link => {
        link.addEventListener('click', () => {
            document.body.classList.remove('menu-open');
        });
    });
    
    // Back to top
    const backToTop = document.querySelector('.back-to-top');
    const navbar = document.querySelector('nav');
    const scrollProgress = document.querySelector('#scroll-progress span');
    
    window.addEventListener('scroll', () => {
        const scrollTop = window.scrollY;
        const scrollable = document.documentElement.scrollHeight - window.innerHeight;
        
        navbar.classList.toggle('scrolled', scrollTop > 40);
        backToTop.classList.toggle('visible', scrollTop > 500);
        
        if (scrollProgress && scrollable > 0) {
            const pct = (scrollTop / scrollable) * 100;
            scrollProgress.style.width = Math.min(pct, 100) + '%';
        }
    });
    
    // Check active nav link
    const sections = document.querySelectorAll('section[id]');
    const navItems = document.querySelectorAll('.nav-links a');
    
    function updateActiveLink() {
        const scrollPos = window.scrollY + 140;
        let current = '';
        
        sections.forEach((section) => {
            if (section.offsetTop <= scrollPos) {
                current = section.getAttribute('id');
            }
        });
        
        navItems.forEach((link) => {
            link.classList.toggle('active', link.getAttribute('href') === '#' + current);
        });
    }
    
    window.addEventListener('scroll', () => {
        if (!window.ticking) {
            window.requestAnimationFrame(updateActiveLink);
            window.ticking = true;
        }
    });
    
    // Hamburger menu
    const hamburger = document.querySelector('.hamburger');
    const navLinks = document.querySelector('#nav-links');
    
    function setMenu(open) {
        navLinks.classList.toggle('open', open);
        hamburger.classList.toggle('active', open);
        hamburger.setAttribute('aria-expanded', String(open));
        hamburger.setAttribute('aria-label', open ? 'Close menu' : 'Toggle menu');
        document.body.classList.toggle('menu-open', open);
    }
    
    hamburger.addEventListener('click', () => setMenu(!navLinks.classList.contains('open')));
    
    // Close menu on link click
    navLinks.querySelectorAll('a').forEach(link => {
        link.addEventListener('click', () => setMenu(false));
    });
    
    // Click outside to close
    document.addEventListener('click', (e) => {
        if (navLinks.classList.contains('open') && !navLinks.contains(e.target) && !hamburger.contains(e.target)) {
            setMenu(false);
        }
    });
    
    // Email copy function
    async function copyText(text) {
        if (navigator.clipboard && window.isSecureContext) {
            try {
                await navigator.clipboard.writeText(text);
                return;
            } catch (e) {}
        }
        const ta = document.createElement('textarea');
        ta.value = text;
        ta.setAttribute('readonly', '');
        ta.style.position = 'fixed';
        ta.style.top = '-1000px';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        ta.setSelectionRange(0, text.length);
        const ok = document.execCommand('copy');
        document.body.removeChild(ta);
        if (!ok) throw new Error('copy failed');
    }
    
    // Initialize
    document.addEventListener('DOMContentLoaded', function() {
        copyText('sainimk4735@gmail.com');
    });
});
</script>
""", unsafe_allow_html=True)

# ---- SCROLL FADE-IN ----
st.markdown("""
<script>
document.addEventListener('DOMContentLoaded', function() {
    // Get the selector string from the Python variable
    var selectorStr = {selectors};
    
    var revealTargets = document.querySelectorAll(selectorStr);
    
    revealTargets.forEach((el, index) => {
        el.classList.add('fade-in');
        el.style.setProperty('--delay', '{{(index % 6) * 70}}ms');
    });
    
    if ('IntersectionObserver' in window) {
        var observer = new IntersectionObserver(function(entries) {
            entries.forEach(function(entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
        
        revealTargets.forEach((el) => observer.observe(el));
    } else {
        revealTargets.forEach((el) => el.classList.add('visible'));
    }
});
</script>
""".format(selectors=json.dumps(".section-title, .sub-title, .skill-card, .project-card, .edu-card, .cert-card, .contact-card, .timeline-item, .about-grid, .fact-card, .hero-stat, .contact-actions"), rootMargin="0px 0px -40px 0px"), unsafe_allow_html=True)

# ---- COPY EMAIL ----
st.markdown("""
<script>
const copyBtn = window.parent.document.querySelector('#copy-email');
const EMAIL = 'sainimk4735@gmail.com';

async function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
        try {
            await navigator.clipboard.writeText(text);
            return;
        } catch (e) {
            /* fall through */
        }
    }
    const ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.top = '-1000px';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    ta.setSelectionRange(0, text.length);
    const ok = document.execCommand('copy');
    document.body.removeChild(ta);
    if (!ok) throw new Error('copy failed');
}

if (copyBtn) {
    copyBtn.addEventListener('click', async () => {
        var label = copyBtn.querySelector('span');
        var icon = copyBtn.querySelector('i');
        var original = label.textContent;
        
        try {
            await copyText(EMAIL);
            label.textContent = 'Copied!';
            icon.className = 'fa fa-check';
            copyBtn.classList.add('copied');
        } catch (e) {
            label.textContent = EMAIL;
            icon.className = 'fa fa-envelope';
        }
        
        setTimeout(function() {
            label.textContent = original;
            icon.className = 'fa fa-copy';
            copyBtn.classList.remove('copied');
        }, 2200);
    });
}
</script>
""", unsafe_allow_html=True)

st.markdown("---")
st.caption("Portfolio Website • Built with Streamlit • Manish Kumar Saini")