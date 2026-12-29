import streamlit as st
import time
import json
import base64
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Manish Kumar Saini | Software Developer & AI Engineer",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---- CUSTOM CSS ----
st.markdown("""
<style>
    /* ===== VARIABLES ===== */
    :root {
        --primary: #6c63ff;
        --primary-dark: #5a52e0;
        --primary-text: #a29cff;
        --secondary: #00d4aa;
        --secondary-text: #00d4aa;
        --accent: #ff6584;
        --bg: #0d0d1a;
        --bg-alt: #12122b;
        --bg-card: #1a1a35;
        --bg-elevated: #202043;
        --border: rgba(108, 99, 255, 0.2);
        --border-strong: rgba(108, 99, 255, 0.42);
        --text: #e8e8f0;
        --text-strong: #ffffff;
        --text-muted: #8f8fb0;
        --on-accent: #ffffff;
        --gradient: linear-gradient(135deg, #6c63ff, #00d4aa);
        --gradient-deep: linear-gradient(135deg, #5a52e0, #0f766e);
        --gradient-soft: linear-gradient(135deg, rgba(108, 99, 255, 0.14), rgba(0, 212, 170, 0.1));
        --shadow: 0 8px 32px rgba(108, 99, 255, 0.15);
        --shadow-lg: 0 16px 48px rgba(108, 99, 255, 0.22);
        --ring: rgba(108, 99, 255, 0.55);
        --radius: 16px;
        --radius-sm: 10px;
        --nav-height: 72px;
        --ease: cubic-bezier(0.22, 1, 0.36, 1);
        --nav-bg: rgba(13, 13, 26, 0.85);
        --nav-bg-solid: rgba(13, 13, 26, 0.97);
    }

    [data-theme="light"] {
        --primary: #5a52e0;
        --primary-dark: #4740c9;
        --primary-text: #5a52e0;
        --secondary: #009e7d;
        --secondary-text: #007a61;
        --accent: #e04163;
        --bg: #f6f6fb;
        --bg-alt: #ffffff;
        --bg-card: #ffffff;
        --bg-elevated: #f0f0fa;
        --border: rgba(90, 82, 224, 0.16);
        --border-strong: rgba(90, 82, 224, 0.4);
        --text: #33334d;
        --text-strong: #14142b;
        --text-muted: #61617f;
        --on-accent: #ffffff;
        --gradient: linear-gradient(135deg, #6c63ff, #009478);
        --gradient-deep: linear-gradient(135deg, #5a52e0, #0f766e);
        --gradient-soft: linear-gradient(135deg, rgba(108, 99, 255, 0.1), rgba(0, 184, 148, 0.08));
        --shadow: 0 8px 30px rgba(45, 45, 90, 0.09);
        --shadow-lg: 0 16px 44px rgba(45, 45, 90, 0.14);
        --ring: rgba(90, 82, 224, 0.5);
        --nav-bg: rgba(255, 255, 255, 0.85);
        --nav-bg-solid: rgba(255, 255, 255, 0.97);
    }

    /* Scrollbar */
    ::-webkit-scrollbar { width: 8px; }
    ::-webkit-scrollbar-track { background: var(--bg); }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(var(--primary), var(--secondary));
        border-radius: 6px;
    }

    /* Theme toggle */
    .theme-toggle {
        display: grid; place-items: center; transition: transform 0.4s ease;
    }
    .theme-toggle .fa-moon { opacity: 0; transform: rotate(90deg) scale(0.5); }
    .theme-toggle .fa-sun { opacity: 1; transform: rotate(0) scale(1); }
    [data-theme="light"] .theme-toggle .fa-sun { opacity: 0; transform: rotate(-90deg) scale(0.5); }
    [data-theme="light"] .theme-toggle .fa-moon { opacity: 1; transform: rotate(0) scale(1); }

    /* Buttons */
    .btn { display: inline-flex; align-items: center; justify-content: center; gap: 0.55rem;
        padding: 0.8rem 1.9rem; border-radius: 50px; font-weight: 600; font-size: 0.95rem;
        transition: all 0.3s var(--ease); cursor: pointer; border: 2px solid transparent; white-space: nowrap; }
    .btn-primary { background: var(--gradient-deep); color: var(--on-accent);
        box-shadow: 0 4px 20px rgba(108, 99, 255, 0.4); }
    .btn-primary:hover { transform: translateY(-2px); box-shadow: 0 10px 34px rgba(108, 99, 255, 0.55); }
    .btn-outline { border-color: var(--primary); color: var(--primary-text); background: transparent; }
    .btn-outline:hover { background: var(--primary-dark); color: var(--on-accent); transform: translateY(-2px); }
    .btn-ghost { border-color: var(--border-strong); color: var(--text-strong); background: var(--bg-elevated); }
    .btn-ghost:hover { border-color: var(--primary); color: var(--primary-text); transform: translateY(-2px); }
    .btn.copied { border-color: var(--secondary); color: var(--secondary);
        background: rgba(0, 212, 170, 0.12); }

    /* Hero */
    .hero { min-height: 100vh; min-height: 100svh; display: flex; align-items: center; justify-content: center;
        text-align: center; position: relative; overflow: hidden; padding: calc(var(--nav-height) + 3rem) 2rem 5rem; }
    .hero-bg { position: absolute; inset: 0; pointer-events: none; }
    .hero-grid {
        position: absolute; inset: 0;
        background-image:
            linear-gradient(var(--border) 1px, transparent 1px),
            linear-gradient(90deg, var(--border) 1px, transparent 1px);
        background-size: 64px 64px;
        mask-image: radial-gradient(ellipse 70% 60% at 50% 45%, #000 30%, transparent 75%);
        -webkit-mask-image: radial-gradient(ellipse 70% 60% at 50% 45%, #000 30%, transparent 75%);
        opacity: 0.55;
    }
    .hero-shape {
        position: absolute; border-radius: 50%; filter: blur(90px); opacity: 0.18;
    }
    .shape-1 { width: 520px; height: 520px; background: var(--primary); top: -120px; left: -120px;
        animation: float 9s ease-in-out infinite; }
    .shape-2 { width: 420px; height: 420px; background: var(--secondary); bottom: -120px; right: -120px;
        animation: float 11s ease-in-out infinite reverse; }
    .shape-3 { width: 320px; height: 320px; background: var(--accent); top: 50%; left: 50%;
        transform: translate(-50%, -50%); animation: float 7s ease-in-out infinite; }
    @keyframes float {
        0%, 100% { transform: translateY(0) scale(1); }
        50% { transform: translateY(-30px) scale(1.06); }
    }
    .hero-content { position: relative; z-index: 1; max-width: 780px; animation: heroIn 0.9s var(--ease) both; }
    @keyframes heroIn {
        from { opacity: 0; transform: translateY(24px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .hero-status { display: inline-flex; align-items: center; gap: 0.55rem;
        background: var(--bg-elevated); border: 1px solid var(--border); color: var(--text-muted);
        padding: 0.4rem 1rem; border-radius: 50px; font-size: 0.82rem; font-weight: 500; margin-bottom: 1.5rem; }
    .status-dot { width: 8px; height: 8px; border-radius: 50%; background: var(--secondary);
        box-shadow: 0 0 0 0 rgba(0, 212, 170, 0.7); animation: pulse 2.2s infinite; }
    @keyframes pulse {
        0% { box-shadow: 0 0 0 0 rgba(0, 212, 170, 0.6); }
        70% { box-shadow: 0 0 0 9px rgba(0, 212, 170, 0); }
        100% { box-shadow: 0 0 0 0 rgba(0, 212, 170, 0); }
    }
    .hero-greeting { font-size: 1.1rem; color: var(--secondary); font-weight: 500; letter-spacing: 3px;
        text-transform: uppercase; margin-bottom: 0.5rem; }
    .hero-name { font-size: clamp(2.4rem, 6vw, 4.2rem); font-weight: 800;
        background: var(--gradient); -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        background-clip: text; line-height: 1.1; margin-bottom: 1rem; text-wrap: balance; }
    .hero-role { font-size: clamp(1.05rem, 2.5vw, 1.5rem); color: var(--text-muted);
        margin-bottom: 1.75rem; min-height: 2.2rem; font-weight: 500; }
    .cursor { animation: blink 1s step-end infinite; color: var(--primary); font-weight: 400; }
    @keyframes blink { 0%, 100% { opacity: 1; } 50% { opacity: 0; } }

    .hero-stats { display: flex; justify-content: center; gap: 1rem; margin-bottom: 2.25rem; flex-wrap: wrap; }
    .hero-stat { background: var(--bg-elevated); border: 1px solid var(--border);
        border-radius: var(--radius-sm); padding: 0.7rem 1.6px; display: flex; flex-direction: column;
        align-items: center; min-width: 104px; transition: transform 0.3s var(--ease), border-color 0.3s; }
    .hero-stat:hover { transform: translateY(-3px); border-color: var(--primary); }
    .hero-stat strong { font-size: 1.3rem; font-weight: 800; color: var(--text-strong); line-height: 1.2; }
    .hero-stat span { font-size: 0.74rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: 1.2px; }

    .hero-actions { display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap; margin-bottom: 2.5rem; }
    .hero-socials { display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap; }
    .hero-socials a {
        width: 46px; height: 46px; border-radius: 50%; border: 1px solid var(--border);
        display: flex; align-items: center; justify-content: center; color: var(--text-muted);
        font-size: 1rem; transition: all 0.3s var(--ease); background: var(--bg-elevated); }
    .hero-socials a:hover { background: var(--primary); border-color: var(--primary);
        color: var(--on-accent); transform: translateY(-3px); }

    .scroll-down { position: absolute; bottom: 2rem; left: 50%; transform: translateX(-50%);
        color: var(--text-muted); font-size: 1.2rem; animation: bounce 2s ease-in-out infinite;
        width: 42px; height: 42px; border-radius: 50%; border: 1px solid var(--border);
        display: flex; align-items: center; justify-content: center; transition: color 0.3s, border-color 0.3s; }
    .scroll-down:hover { color: var(--primary); border-color: var(--primary); }
    @keyframes bounce {
        0%, 100% { transform: translateX(-50%) translateY(0); }
        50% { transform: translateX(-50%) translateY(8px); }
    }

    /* Sections */
    .section { padding: 6rem 2rem; }
    .section-alt { background: var(--bg-alt); }
    .container { max-width: 1180px; margin: 0 auto; }

    .section-title {
        font-size: clamp(1.8rem, 4vw, 2.6rem); font-weight: 800; text-align: center;
        margin-bottom: 3.5rem; color: var(--text-strong); text-wrap: balance; }
    .section-title span {
        background: var(--gradient); -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        background-clip: text; }

    .sub-title {
        font-size: 1.4rem; font-weight: 700; color: var(--text-strong); margin: 3rem 0 1.5rem;
        position: relative; padding-left: 1rem; }
    .sub-title::before {
        content: ''; position: absolute; left: 0; top: 50%; transform: translateY(-50%);
        width: 4px; height: 70%; background: var(--gradient); border-radius: 2px; }

    /* About */
    .about-grid { display: grid; grid-template-columns: 240px 1fr; gap: 3.5rem; align-items: center; }
    .avatar-ring { width: 180px; height: 180px; border-radius: 50%; background: var(--gradient);
        padding: 3px; margin: 0 auto 1rem; box-shadow: 0 0 45px rgba(108, 99, 255, 0.4);
        transition: transform 0.4s var(--ease), box-shadow 0.4s; }
    .avatar-ring:hover { transform: scale(1.04); box-shadow: 0 0 60px rgba(0, 212, 170, 0.45); }
    .avatar-photo { width: 100%; height: 100%; border-radius: 50%; object-fit: cover; object-position: top center; display: block; }
    .about-location { text-align: center; color: var(--text-muted); font-size: 0.9rem; }
    .about-location i { color: var(--accent); margin-right: 4px; }
    .about-social-mini { display: flex; gap: 0.6rem; justify-content: center; margin-top: 1rem; }
    .about-social-mini a {
        width: 36px; height: 36px; border-radius: 50%; border: 1px solid var(--border);
        display: flex; align-items: center; justify-content: center; color: var(--text-muted);
        font-size: 0.85rem; transition: all 0.3s var(--ease); }
    .about-social-mini a:hover { background: var(--primary); border-color: var(--primary);
        color: var(--on-accent); transform: translateY(-2px); }
    .about-text p { color: var(--text-muted); margin-bottom: 1rem; font-size: 1rem; }
    .about-text p strong { color: var(--text-strong); }
    .about-facts { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem;
        margin: 1.5rem 0; }
    .fact-card { display: flex; align-items: center; gap: 0.9rem;
        background: var(--bg-elevated); border: 1px solid var(--border);
        border-radius: var(--radius-sm); padding: 0.9rem 1.1rem;
        transition: transform 0.3s var(--ease), border-color 0.3s; }
    .fact-card:hover { transform: translateY(-3px); border-color: var(--border-strong); }
    .fact-icon { width: 40px; height: 40px; border-radius: 50%; background: var(--gradient-soft);
        border: 1px solid var(--border); display: flex; align-items: center; justify-content: center;
        color: var(--secondary-text); flex-shrink: 0; }
    .fact-card h4 { font-size: 0.72rem; text-transform: uppercase; letter-spacing: 1.2px;
        color: var(--text-muted); margin-bottom: 0.15rem; }
    .fact-card p { margin: 0; font-size: 0.9rem; color: var(--text-strong); font-weight: 500; }
    .about-tags { display: flex; flex-wrap: wrap; gap: 0.6rem; margin-top: 1.5rem; }
    .about-tags span {
        background: rgba(108, 99, 255, 0.12); border: 1px solid var(--border);
        color: var(--primary-text); padding: 0.4rem 1rem; border-radius: 50px;
        font-size: 0.85rem; font-weight: 500; display: flex; align-items: center; gap: 0.4rem;
        transition: all 0.3s var(--ease); }
    .about-tags span:hover { background: rgba(108, 99, 255, 0.2); transform: translateY(-2px); }

    /* Skills */
    .skills-grid {
        display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 1.5rem;
    }
    .skill-card {
        background: var(--bg-card); border: 1px solid var(--border);
        border-radius: var(--radius); padding: 1.8rem; position: relative; overflow: hidden;
        transition: transform 0.3s var(--ease), box-shadow 0.3s, border-color 0.3s;
    }
    .skill-card::before {
        content: ''; position: absolute; top: 0; left: 0; width: 100%; height: 3px;
        background: var(--gradient); transform: scaleX(0); transform-origin: left;
        transition: transform 0.4s var(--ease); }
    .skill-card:hover::before { transform: scaleX(1); }
    .skill-card:hover { transform: translateY(-5px); box-shadow: var(--shadow-lg);
        border-color: var(--border-strong); }
    .skill-icon {
        width: 50px; height: 50px; border-radius: var(--radius-sm);
        background: var(--gradient-deep); display: flex; align-items: center; justify-content: center;
        color: var(--on-accent); font-size: 1.2rem; margin-bottom: 1rem;
        box-shadow: 0 6px 18px rgba(108, 99, 255, 0.3);
    }
    .skill-card h3 { font-size: 1rem; font-weight: 600; color: var(--text-strong); margin-bottom: 0.8rem; }
    .skill-tags { display: flex; flex-wrap: wrap; gap: 0.5rem; }
    .skill-tags span {
        background: rgba(108, 99, 255, 0.1); border: 1px solid rgba(108, 99, 255, 0.2);
        color: var(--text-muted); padding: 0.25rem 0.75rem; border-radius: 50px;
        font-size: 0.8rem; transition: all 0.25s var(--ease); }
    .skill-tags span:hover { color: var(--text-strong); border-color: var(--primary);
        transform: translateY(-1px); }

    /* Projects */
    .projects-grid {
        display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
        gap: 2rem; align-items: stretch;
    }
    .project-card {
        background: var(--bg-card); border: 1px solid var(--border);
        border-radius: var(--radius); padding: 2rem;
        position: relative; overflow: hidden; transition: transform 0.35s var(--ease),
            box-shadow 0.35s, border-color 0.35s;
        display: flex; flex-direction: column; gap: 0.75rem;
    }
    .project-card::after {
        content: ''; position: absolute; inset: 0; border-radius: var(--radius);
        background: var(--gradient-soft); opacity: 0; transition: opacity 0.35s ease;
        pointer-events: none; }
    .project-card:hover { transform: translateY(-6px); box-shadow: var(--shadow-lg);
        border-color: var(--primary); }
    .project-card:hover::after { opacity: 1; }
    .project-card > * { position: relative; z-index: 1; }

    .project-card.featured { border-color: var(--border-strong); }
    .badge-featured {
        display: inline-flex; align-items: center; gap: 0.35rem; align-self: flex-start;
        background: var(--gradient-deep); color: var(--on-accent);
        padding: 0.22rem 0.75rem; border-radius: 50px;
        font-size: 0.72rem; font-weight: 700; letter-spacing: 0.6px; text-transform: uppercase; }
    .project-header { display: flex; align-items: center; justify-content: space-between; }
    .project-icon {
        width: 50px; height: 50px; border-radius: var(--radius-sm);
        background: var(--gradient-deep); display: flex; align-items: center; justify-content: center;
        color: var(--on-accent); font-size: 1.2rem;
        box-shadow: 0 6px 18px rgba(108, 99, 255, 0.3);
    }
    .project-links a {
        width: 38px; height: 38px; border-radius: 50%;
        border: 1px solid var(--border); display: flex; align-items: center; justify-content: center;
        color: var(--text-muted); font-size: 0.85rem; transition: all 0.25s var(--ease); }
    .project-links a:hover {
        background: var(--primary); border-color: var(--primary);
        color: var(--on-accent); transform: translateY(-2px); }
    .badge-private {
        color: var(--secondary-text); font-size: 0.8rem; font-weight: 600;
        display: flex; align-items: center; gap: 4px; }
    .project-card h3 { font-size: 1.2rem; font-weight: 700; color: var(--text-strong); }
    .project-subtitle {
        font-size: 0.78rem; color: var(--primary-text); font-weight: 600;
        text-transform: uppercase; letter-spacing: 1px; }
    .project-desc { color: var(--text-muted); font-size: 0.9rem; }
    .project-desc a { color: var(--primary-text); word-break: break-word; }
    .project-desc a:hover { text-decoration: underline; }
    .project-highlights { list-style: none; display: flex; flex-direction: column; gap: 0.5rem; }
    .project-highlights li {
        color: var(--text-muted); font-size: 0.85rem; padding-left: 1.1rem; position: relative;
    }
    .project-highlights li::before {
        content: '▸'; position: absolute; left: 0; color: var(--secondary); }
    .project-footer {
        display: flex; align-items: flex-end; justify-content: space-between; gap: 1rem;
        flex-wrap: wrap; margin-top: auto; padding-top: 1rem;
    }
    .project-stack {
        display: flex; flex-wrap: wrap; gap: 0.5rem; flex: 1 1 240px;
    }
    .project-stack span {
        background: rgba(0, 212, 170, 0.1); border: 1px solid rgba(0, 212, 170, 0.25);
        color: var(--secondary-text); padding: 0.2rem 0.7rem; border-radius: 50px;
        font-size: 0.78rem; font-weight: 500; }
    .project-cta {
        display: inline-flex; align-items: center; gap: 0.45rem;
        font-size: 0.82rem; font-weight: 600; color: var(--primary-text);
        white-space: nowrap; transition: gap 0.25s var(--ease), color 0.25s;
    }
    .project-cta i { transition: transform 0.25s var(--ease); }
    .project-cta:hover { color: var(--secondary); gap: 0.7rem; }
    .project-cta:hover i { transform: translateX(3px); }

    /* Timeline */
    .timeline { position: relative; padding-left: 2.5rem; }
    .timeline::before {
        content: ''; position: absolute; left: 11px; top: 0; bottom: 0;
        width: 2px; background: linear-gradient(var(--primary), var(--secondary), transparent);
    }
    .timeline-item { position: relative; margin-bottom: 2rem; }
    .timeline-item:last-child { margin-bottom: 0; }
    .timeline-dot {
        position: absolute; left: -2.5rem; top: 1.6rem; width: 24px; height: 24px;
        border-radius: 50%; background: var(--gradient); border: 4px solid var(--bg-alt);
        box-shadow: 0 0 14px rgba(108, 99, 255, 0.55);
        transition: transform 0.3s var(--ease); z-index: 1;
    }
    .timeline-item:hover .timeline-dot { transform: scale(1.2); }
    .timeline-content {
        background: var(--bg-card); border: 1px solid var(--border);
        border-radius: var(--radius); padding: 2rem;
        transition: box-shadow 0.3s, border-color 0.3s, transform 0.3s var(--ease);
    }
    .timeline-content:hover {
        box-shadow: var(--shadow-lg); border-color: var(--border-strong);
        transform: translateX(4px); }
    .timeline-meta { display: flex; align-items: center; gap: 1rem; flex-wrap: wrap; margin-bottom: 0.75rem; }
    .timeline-date { color: var(--text-muted); font-size: 0.85rem; }
    .timeline-date i { margin-right: 4px; color: var(--primary-text); }
    .timeline-badge {
        background: var(--gradient-deep); color: var(--on-accent);
        padding: 0.22rem 0.85rem; border-radius: 50px;
        font-size: 0.74rem; font-weight: 600; letter-spacing: 0.4px;
    }
    .timeline-content h3 {
        font-size: 1.1rem; font-weight: 700; color: var(--text-strong);
        margin-bottom: 0.4rem; }
    .timeline-org {
        color: var(--primary-text); font-size: 0.88rem; margin-bottom: 1rem;
    }
    .timeline-org i { margin-right: 4px; }
    .timeline-points {
        display: flex; flex-direction: column; gap: 0.55rem; margin-bottom: 1rem;
    }
    .timeline-points li {
        color: var(--text-muted); font-size: 0.9rem; padding-left: 1.1rem; position: relative;
    }
    .timeline-points li::before {
        content: '▸'; position: absolute; left: 0; color: var(--secondary);
    }
    .timeline-points li strong { color: var(--text-strong); }
    .timeline-tech {
        display: flex; flex-wrap: wrap; gap: 0.5rem;
    }
    .timeline-tech span {
        background: rgba(108, 99, 255, 0.1); border: 1px solid var(--border);
        color: var(--primary-text); padding: 0.2rem 0.7rem; border-radius: 50px;
        font-size: 0.78rem;
    }

    /* Education */
    .edu-grid { display: flex; flex-direction: column; gap: 1.2rem; margin-bottom: 1rem; }
    .edu-card {
        background: var(--bg-card); border: 1px solid var(--border);
        border-radius: var(--radius); padding: 1.6rem 2rem;
        display: flex; gap: 1.5rem; align-items: flex-start;
        transition: all 0.3s var(--ease);
    }
    .edu-card.active {
        border-color: var(--primary);
        box-shadow: 0 0 0 1px rgba(108, 99, 255, 0.2), var(--shadow);
    }
    .edu-card:hover {
        transform: translateX(4px); border-color: var(--primary);
    }
    .edu-icon {
        width: 50px; height: 50px; border-radius: var(--radius-sm);
        background: var(--gradient-deep); display: flex; align-items: center; justify-content: center;
        color: var(--on-accent); font-size: 1.2rem; flex-shrink: 0;
        box-shadow: 0 6px 18px rgba(108, 99, 255, 0.3);
    }
    .edu-info h3 {
        font-size: 1rem; font-weight: 700; color: var(--text-strong); margin-bottom: 0.3rem;
    }
    .edu-institution {
        color: var(--primary-text); font-size: 0.88rem; margin-bottom: 0.6rem;
    }
    .edu-meta {
        display: flex; gap: 1.5rem; flex-wrap: wrap;
    }
    .edu-meta span {
        color: var(--text-muted); font-size: 0.85rem;
        display: flex; align-items: center; gap: 4px;
    }
    .edu-score { font-weight: 600; }
    .edu-score.highlight { color: var(--secondary-text); }
    .edu-score.highlight i { color: var(--secondary-text); }

    .cert-grid {
        display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
        gap: 1rem;
    }
    .cert-card {
        background: var(--bg-card); border: 1px solid var(--border);
        border-radius: var(--radius); padding: 1.2rem 1.5rem;
        display: flex; align-items: center; gap: 1rem;
        transition: all 0.3s var(--ease); color: var(--text);
    }
    a.cert-card:hover { border-color: var(--secondary);
        transform: translateY(-2px); box-shadow: var(--shadow); }
    .cert-card > i {
        font-size: 1.8rem; color: var(--secondary-text); flex-shrink: 0;
    }
    .cert-card h4 {
        font-size: 0.95rem; font-weight: 600; color: var(--text-strong);
        margin-bottom: 0.2rem;
    }
    .cert-card p {
        font-size: 0.8rem; color: var(--text-muted);
    }
    .cert-arrow {
        margin-left: auto; font-size: 0.9rem !important;
        color: var(--primary-text) !important; transition: transform 0.25s var(--ease);
    }
    a.cert-card:hover .cert-arrow { transform: translateX(4px); }

    /* Contact */
    .contact-intro {
        text-align: center; color: var(--text-muted);
        max-width: 560px; margin: 0 auto 2rem; font-size: 1rem;
    }
    .contact-actions {
        display: flex; justify-content: center; gap: 1rem; flex-wrap: wrap;
        margin-bottom: 3rem;
    }
    .contact-grid {
        display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1.1rem;
    }
    @media (min-width: 1200px) { .contact-grid { grid-template-columns: repeat(5, 1fr); } }
    .contact-card {
        background: var(--bg-card); border: 1px solid var(--border);
        border-radius: var(--radius); padding: 1.5rem;
        display: flex; align-items: center; gap: 1rem;
        transition: all 0.3s var(--ease); color: var(--text);
    }
    .contact-card:hover {
        border-color: var(--primary); transform: translateY(-3px);
        box-shadow: var(--shadow-lg);
    }
    .contact-card > i {
        width: 48px; height: 48px; border-radius: var(--radius-sm);
        background: var(--gradient-deep); display: flex; align-items: center; justify-content: center;
        color: var(--on-accent); font-size: 1.2rem; flex-shrink: 0;
    }
    .contact-card h4 {
        font-size: 0.78rem; font-weight: 600; color: var(--text-muted);
        text-transform: uppercase; letter-spacing: 1px; margin-bottom: 0.25rem;
    }
    .contact-card p {
        font-size: 0.9rem; font-weight: 500; color: var(--text-strong);
        word-break: break-all;
    }

    /* Footer */
    .footer {
        background: var(--bg); border-top: 1px solid var(--border);
        padding: 2.5rem 2rem; text-align: center;
    }
    .footer-logo {
        display: inline-block; font-size: 1.5rem; font-weight: 800;
        background: var(--gradient); -webkit-background-clip: text;
        -webkit-text-fill-color: transparent; background-clip: text;
        letter-spacing: 2px; margin-bottom: 0.5rem;
    }
    .footer p { color: var(--text-muted); font-size: 0.9rem; }
    .footer strong { color: var(--primary-text); }
    .footer-sub {
        font-size: 0.8rem; margin-top: 0.3rem;
    }
    .footer-socials {
        display: flex; gap: 0.8rem; justify-content: center; margin-top: 1.25rem;
    }
    .footer-socials a {
        width: 38px; height: 38px; border-radius: 50%;
        border: 1px solid var(--border);
        display: flex; align-items: center; justify-content: center;
        color: var(--text-muted); font-size: 0.9rem;
        transition: all 0.3s var(--ease);
    }
    .footer-socials a:hover {
        background: var(--primary); border-color: var(--primary);
        color: var(--on-accent); transform: translateY(-3px);
    }

    /* Back to top */
    .back-to-top {
        position: fixed; right: 1.5rem; bottom: 1.5rem;
        width: 46px; height: 46px; border-radius: 50%;
        border: 1px solid var(--border); background: var(--bg-elevated);
        color: var(--text-muted); font-size: 1rem;
        display: flex; align-items: center; justify-content: cursor: pointer;
        opacity: 0; visibility: hidden;
        transition: all 0.3s var(--ease);
        z-index: 900; box-shadow: var(--shadow);
    }
    .back-to-top.visible {
        opacity: 1; visibility: visible; transform: translateY(0);
    }
    .back-to-top:hover {
        background: var(--primary); border-color: var(--primary);
        color: var(--on-accent); transform: translateY(-3px);
    }

    /* Reveal animations */
    .fade-in {
        opacity: 0; transform: translateY(30px);
        transition: opacity 0.7s var(--ease), transform 0.7s var(--ease);
        transition-delay: var(--delay, 0ms);
    }
    .fade-in.visible {
        opacity: 1; transform: translateY(0);
    }

    /* Reduced motion */
    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: 0.001ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.001ms !important;
            scroll-behavior: auto !important;
        }
        .fade-in { opacity: 1; transform: none; }
    }

    /* Responsive */
    @media (max-width: 980px) {
        .about-grid { grid-template-columns: 1fr; text-align: center; }
        .about-facts { text-align: left; }
        .about-tags { justify-content: center; }
    }
    @media (max-width: 768px) {
        :root { --nav-height: 64px; }
        .nav-links { display: none; flex-direction: column;
            position: fixed; top: var(--nav-height); left: 0; right: 0;
            background: var(--nav-bg-solid); backdrop-filter: blur(18px);
            -webkit-backdrop-filter: blur(18px); padding: 1.5rem 2rem 2rem;
            gap: 0.4rem; border-bottom: 1px solid var(--border);
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.3);
            max-height: calc(100vh - var(--nav-height)); overflow-y: auto; }
        .nav-links.open { display: flex; animation: navIn 0.3s var(--ease) both; }
        @keyframes navIn {
            from { opacity: 0; transform: translateY(-12px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .nav-links a {
            font-size: 1rem; padding: 0.7rem 0; border-bottom: 1px solid var(--border);
        }
        .nav-links li:last-child a { border-bottom: none; }
        .hamburger { display: flex; }
        .projects-grid { grid-template-columns: 1fr; }
        .hero-actions { flex-direction: column; align-items: stretch; }
        .hero-actions .btn { width: 100%; }
        .contact-actions { flex-direction: column; align-items: stretch; }
        .contact-actions .btn { width: 100%; }
        .timeline { padding-left: 2rem; }
        .timeline-dot { left: -2rem; }
        .timeline::before { left: 9px; }
        .edu-card { flex-direction: column; gap: 1rem; }
    }
    @media (max-width: 480px) {
        .section { padding: 4rem 1.25rem; }
        .skills-grid { grid-template-columns: 1fr; }
        .contact-grid { grid-template-columns: 1fr; }
        .cert-grid { grid-template-columns: 1fr; }
        .project-footer { flex-direction: column; align-items: flex-start; }
        .hero-stats { gap: 0.6rem; }
        .hero-stat { min-width: 88px; padding: 0.6rem 1rem; }
        .back-to-top { right: 1rem; bottom: 1rem; }
        .footer { padding: 2rem 1.25rem; }
    }

    /* Reduced motion */
    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: 0.001ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.001ms !important;
            scroll-behavior: auto !important;
        }
        .fade-in { opacity: 1; transform: none; }
    }
</style>
""", unsafe_allow_html=True)

# ---- SESSION STATE INITIALIZATION ----
if 'theme' not in st.session_state:
    try:
        stored = st.experimental_get_query_params()
        # Check for theme parameter
        if 'theme' in stored:
            st.session_state.theme = stored['theme'][0]
        else:
            # Auto-detect based on display mode
            st.session_state.theme = 'dark'
    except:
        st.session_state.theme = 'dark'

if 'theme_toggle_pressed' not in st.session_state:
    st.session_state.theme_toggle_pressed = False

# Apply theme
root = st
if st.session_state.theme == 'dark':
    root_data_theme = 'dark'
    bg_color = '#0d0d1a'
else:
    root_data_theme = 'light'
    bg_color = '#f6f6fb'

# Set data theme attribute via meta
st.markdown(f"""
    <meta name="theme-color" content="{bg_color}">
    <script>
        document.documentElement.setAttribute('data-theme', '{root_data_theme}');
    </script>
""", unsafe_allow_html=True)

# ---- HAMBURGER MENU STATE ----
if 'menu_open' not in st.session_state:
    st.session_state.menu_open = False

# ---- TYPEWRITER EFFECT ----
roles = [
    'Software Developer',
    'B.Tech CSE Student',
    'ML & Gen AI Enthusiast',
    'Agentic AI & LangGraph Developer',
    'APK Analyst'
]

if 'role_index' not in st.session_state:
    st.session_state.role_index = 0
    st.session_state.char_index = 0
    st.session_state.is_deleting = False
    st.session_state.typewriter_running = False

role_text = roles[st.session_state.role_index]

# ---- NAVBAR SCROLL STATE ----
st.session_state.last_scroll_pos = 0

# ---- BACKGROUND PROGRESS BAR ----
st.session_state.scroll_progress = 0

# ---- HERO SECTION ----
st.markdown("""
    <style>
    /* Override streamlit padding */
    .main .block-container { padding-top: calc(2rem + 72px); padding-bottom: 2rem; }
    </style>
""", unsafe_allow_html=True)

# Hero content
st.markdown("""
<div class="hero" style="padding-top: calc(2rem + 72px)">
    <div class="hero-bg">
        <div class="hero-grid"></div>
        <div class="hero-shape shape-1"></div>
        <div class="hero-shape shape-2"></div>
        <div class="hero-shape shape-3"></div>
    </div>
    <div class="hero-content">
        <p class="hero-status">
            <span class="status-dot" aria-hidden="true"></span>
            Open to Software Developer Internships
        </p>
        <p class="hero-greeting">Hello, I'm</p>
        <h1 class="hero-name" id="role-text"><span class="cursor" aria-hidden="true">|</span></h1>
        <div class="hero-role" id="role-role"><span class="role-text"></span></div>

        <div class="hero-stats">
            <div class="hero-stat">
                <strong>8.99</strong>
                <span>CGPA</span>
            </div>
            <div class="hero-stat">
                <strong>3+</strong>
                <span>Projects</span>
            </div>
            <div class="hero-stat">
                <strong>2</strong>
                <span>Internships</span>
            </div>
        </div>

        <div class="hero-actions">
            <a href="#projects" class="btn btn-primary"><i class="fa fa-code" aria-hidden="true"></i> View Projects</a>
            <a href="Manish_Kumar_Saini_new_software_Resume.pdf" class="btn btn-outline" download>
                <i class="fa fa-download" aria-hidden="true"></i> Resume
            </a>
        </div>
        <div class="hero-socials">
            <a href="mailto:sainimk4735@gmail.com" title="Email" aria-label="Email"><i class="fa fa-envelope" aria-hidden="true"></i></a>
            <a href="https://linkedin.com/in/manish-kumar-saini-7aa3b2288" target="_blank" rel="noopener noreferrer" title="LinkedIn">
                <i class="fab fa-linkedin" aria-hidden="true"></i></a>
            <a href="https://github.com/manii-saini" target="_blank" rel="noopener noreferrer" title="GitHub">
                <i class="fab fa-github" aria-hidden="true"></i></a>
            <a href="https://leetcode.com/u/manii_9571" target="_blank" rel="noopener noreferrer" title="LeetCode">
                <i class="fa fa-code" aria-hidden="true"></i></a>
            <a href="tel:+919571483164" title="Phone" aria-label="Phone"><i class="fa fa-phone" aria-hidden="true"></i></a>
        </div>
        <a href="#about" class="scroll-down" aria-label="Scroll to About section">
            <i class="fa fa-chevron-down" aria-hidden="true"></i>
        </a>
    </div>
</div>
""", unsafe_allow_html=True)

# ---- TYPEWRITER ANIMATION ----
st.markdown(f"""
<script>
(function() {{
    const roleText = document.getElementById('role-text');
    const roles = {json.dumps(roles)};
    const roleDisplay = document.querySelector('.role-text');
    
    let roleIndex = {st.session_state.role_index};
    let charIndex = {st.session_state.char_index};
    let isDeleting = {str(st.session_state.is_deleting)};
    let isRunning = {str(st.session_state.typewriter_running).lower()};
    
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
    if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {{}}
    typeWriter();
}});
</script>
""", unsafe_allow_html=True)

# ---- SCROLL FADE-IN ----
reveal_targets = """
    .section-title, .sub-title, .skill-card, .project-card, .edu-card, .cert-card, 
    .contact-card, .timeline-item, .about-grid, .fact-card, .hero-stat, .contact-actions
"""
st.markdown(f"""
<script>
document.addEventListener('DOMContentLoaded', function() {{
    const revealTargets = document.querySelectorAll({json.dumps(eval(reveal_targets))});
    
    revealTargets.forEach((el, index) => {{
        el.classList.add('fade-in');
        el.style.setProperty('--delay', `${(index % 6) * 70}ms`);
    }});

    if ('IntersectionObserver' in window) {{
        const observer = new IntersectionObserver((entries) => {{
            entries.forEach((entry) => {{
                if (entry.isIntersecting) {{
                    entry.target.classList.add('visible');
                    observer.unobserve(entry.target);
                }}
            }});
        }, {{ threshold: 0.12, rootMargin: '0px 0px -40px 0px' }});

        revealTargets.forEach((el) => observer.observe(el));
    }} else {{
        revealTargets.forEach((el) => el.classList.add('visible'));
    }}
}});
</script>
""", unsafe_allow_html=True)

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
    copyBtn.addEventListener('click', async () => {{
        const label = copyBtn.querySelector('span');
        const icon = copyBtn.querySelector('i');
        const original = label.textContent;

        try {
            await copyText(EMAIL);
            label.textContent = 'Copied!';
            icon.className = 'fa fa-check';
            copyBtn.classList.add('copied');
        }} catch (e) {{
            label.textContent = EMAIL;
            icon.className = 'fa fa-envelope';
        }}

        setTimeout(() => {{
            label.textContent = original;
            icon.className = 'fa fa-copy';
            copyBtn.classList.remove('copied');
        }}, 2200);
    }});
}
</script>
""", unsafe_allow_html=True)

# ---- NAVBAR ----
st.markdown("""
<div style="
    position: fixed; top: 0; left: 0; right: 0; z-index: 1000;
    padding: 0 2rem; transition: background 0.3s, backdrop-filter 0.3s, box-shadow 0.3s, border-color 0.3s;
    border-bottom: 1px solid transparent;
    background: rgba(13, 13, 26, 0.85);
">
    <div style="max-width: 1180px; margin: 0 auto; display: flex; align-items: center; justify-content: space-between; height: 72px;">
        <a href="#home" class="nav-logo" aria-label="Manish Kumar Saini — back to top" style="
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

# ---- HERO ROLE TOGGLER ----
st.markdown("""
<script>
const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

// Initialize theme from server
document.addEventListener('DOMContentLoaded', function() {
    const html = document.documentElement;
    const themeMeta = document.querySelector('meta[name="theme-color"]');
    
    // Set theme from the meta content or system preference
    var t = localStorage.getItem('mks-theme');
    if (!t) {
        t = window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
    }
    html.setAttribute('data-theme', t);
    themeMeta.setAttribute('content', t === 'dark' ? '#0d0d1a' : '#f6f6fb');
});
</script>
""", unsafe_allow_html=True)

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
                    Experienced in reverse engineering, static analysis, and building real-world applications — from industrial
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
                    <li>Camera2 API for real-time image capture & scanning</li>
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
                    <li>Real-time flight & hotel data via AviationStack and Tavily APIs</li>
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
                    <h3>B.Tech – Computer Science & Engineering</h3>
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
                    <p>Solved DSA problems across Arrays, Strings, Linked Lists, Trees & Dynamic Programming</p>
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
            I'm actively looking for software developer internship opportunities. Feel free to reach out — I'd love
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
st.markdown("""
<script>
// Theme toggle
const themeToggle = document.querySelector('.theme-toggle');
const html = document.documentElement;
const themeMeta = document.querySelector('meta[name="theme-color"]');

themeToggle.addEventListener('click', () => {
    const next = html.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    html.setAttribute('data-theme', next);
    themeMeta.setAttribute('content', next === 'dark' ? '#0d0d1a' : '#f6f6fb');
    try {
        localStorage.setItem('mks-theme', next);
    } catch (e) {}
});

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

window.addEventListener('scroll', () => {{
    const scrollTop = window.scrollY;
    const scrollable = document.documentElement.scrollHeight - window.innerHeight;
    
    navbar.classList.toggle('scrolled', scrollTop > 40);
    backToTop.classList.toggle('visible', scrollTop > 500);
    
    if (scrollProgress && scrollable > 0) {{
        const pct = (scrollTop / scrollable) * 100;
        scrollProgress.style.width = Math.min(pct, 100) + '%';
    }}
}});

// Check active nav link
const sections = document.querySelectorAll('section[id]');
const navItems = document.querySelectorAll('.nav-links a');

function updateActiveLink() {{
    const scrollPos = window.scrollY + 140;
    let current = '';
    
    sections.forEach((section) => {{
        if (section.offsetTop <= scrollPos) {{
            current = section.getAttribute('id');
        }}
    }});
    
    navItems.forEach((link) => {{
        link.classList.toggle('active', link.getAttribute('href') === `#${current}`);
    }});
}}

window.addEventListener('scroll', () => {{
    if (!window.ticking) {;
        window.requestAnimationFrame(updateActiveLink);
        window.ticking = true;
    }}
}});

// Initialize ticking
window.ticking = false;

// Hamburger menu
const hamburger = document.querySelector('.hamburger');
const navLinks = document.querySelector('#nav-links');

function setMenu(open) {{
    navLinks.classList.toggle('open', open);
    hamburger.classList.toggle('active', open);
    hamburger.setAttribute('aria-expanded', String(open));
    hamburger.setAttribute('aria-label', open ? 'Close menu' : 'Toggle menu');
    document.body.classList.toggle('menu-open', open);
}}

hamburger.addEventListener('click', () => setMenu(!navLinks.classList.contains('open')));

// Close menu on link click
navLinks.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => setMenu(false));
});

// Click outside to close
document.addEventListener('click', (e) => {{
    if (navLinks.classList.contains('open') && !navLinks.contains(e.target) && !hamburger.contains(e.target)) {;
        setMenu(false);
    }
}});

// Email copy function
async function copyText(text) {{
    if (navigator.clipboard && window.isSecureContext) {{
        try {{
            await navigator.clipboard.writeText(text);
            return;
        }} catch (e) {{
            /* fall through */
        }}
    }}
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
}}

// Initialize
document.addEventListener('DOMContentLoaded', function() {{
    copyText('sainimk4735@gmail.com');
}});
</script>
""", unsafe_allow_html=True)

st.markdown("---")
st.caption("Portfolio Website • Built with Streamlit • Manish Kumar Saini")