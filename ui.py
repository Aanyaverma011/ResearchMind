"""Shared look & feel for every ResearchMind page (Zentora-style design):
theme CSS, navbar, sidebar (history), reusable sections, FAQ data and footer."""

import json
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

import streamlit as st

ROOT = Path(__file__).parent
HISTORY_FILE = ROOT / "research_history.json"

CONTACT_EMAIL = "hello@researchmind.app"  # placeholder - change to your own
GITHUB_URL = "https://github.com/Aanyaverma011/ResearchMind"
LINKEDIN_URL = "https://www.linkedin.com/in/aanya-verma-74a1872a3/"
DEMO_URL = "https://research-mind-ai-agent.streamlit.app/"

PAGE_HOME = "app.py"
PAGE_ABOUT_US = "pages/1_About_Us.py"
PAGE_HOW = "pages/2_How_It_Works.py"
PAGE_FAQ = "pages/3_FAQ.py"
PAGE_CONTACT = "pages/4_Contact.py"
PAGE_ABOUT = "pages/5_About.py"

LOGO_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="40" height="40">'
    '<rect width="64" height="64" rx="14" fill="#F26A1B"/>'
    '<g fill="none" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M34 13H20a3 3 0 0 0-3 3v28a3 3 0 0 0 3 3h7"/>'
    '<path d="M34 13l9 9v6"/><path d="M34 13v9h9"/>'
    '<path d="M23 25h5M23 32h8M23 39h4"/>'
    '<circle cx="40" cy="38" r="8.5"/><path d="M46.5 44.5L52 50"/></g>'
    '<g fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round">'
    '<path d="M36.5 41.5v-2M40 41.5v-5M43.5 41.5v-8"/></g></svg>'
)
BRAND = f'<div class="brand">{LOGO_SVG}<span>Research<b>Mind</b></span></div>'

FAQS = [
    ("Basics", "What is ResearchMind?",
     "ResearchMind turns a question into a structured research report. Two AI agents (Search and Reader) find and read sources, then two LLM chains (Writer and Critic) write the report and review it."
     "report. One agent searches the web, one reads the best source, one writes the report and one "
     "reviews it critically."),
    ("Basics", "How long does one research task take?",
     "Usually under a minute or two. The exact time depends on the topic, the website being read "
     "and how busy the AI services are. The finished time is shown with the results."),
    ("Basics", "Do I need to create an account?",
     "No. Type a topic and press Start Research. There is no login or sign-up."),
    ("Sources and accuracy", "Where do the sources come from?",
     "The Search Agent uses the Tavily web search service to find recent pages. The three most "
     "useful results are listed under Sources, and the Reader Agent reads one of them."),
    ("Sources and accuracy", "Is the report always correct?",
     "No. AI-written reports can contain mistakes or miss context. Treat the report as a strong "
     "first draft and open the linked sources to verify important facts."),
    ("Sources and accuracy", "What does the critic score mean?",
     "The Critic Chain reads the finished report and rates it out of 10 for clarity, structure and "
     "completeness. It also lists strengths and weaknesses. It rates the writing, not whether the "
     "facts are true."),
    ("Your reports", "Is my research history stored?",
     "Yes, but only on the machine running the app. The last five reports are saved in a local "
     "file called research_history.json and appear in the sidebar."),
    ("Your reports", "How do I delete my history?",
     "Press Clear History at the bottom of the sidebar. This empties the list and overwrites the "
     "local history file."),
    ("Your reports", "Can I download a report?",
     "Yes. Every report can be downloaded as Markdown (.md) or as plain text (.txt) with the "
     "buttons under the report."),
    ("Technology", "Which technology does ResearchMind use?",
     "The interface is built with Streamlit. The agents are built with LangChain, language models "
     "are served through Groq, web search comes from Tavily, and pages are read with Python and "
     "BeautifulSoup."),
    ("Technology", "Why does it read only one source?",
     "Reading one well-chosen page keeps each run fast and within model limits. The other sources "
     "stay linked so you can read them yourself."),
]


# ============================================================
# HISTORY STORAGE
# ============================================================

def load_history():
    try:
        if HISTORY_FILE.exists():
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, list):
                return data
    except Exception:
        pass
    return []


def save_history(history):
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


# ============================================================
# SMALL HELPERS
# ============================================================

_card_counter = [0]
_band_counter = [0]


def box(key=None, border=True):
    """A container; `key` (Streamlit >= 1.39) allows CSS styling.
    Bordered boxes without a key get an automatic "card_N" key."""
    if key is None and border:
        _card_counter[0] += 1
        key = f"card_{_card_counter[0]}"
    try:
        return st.container(border=border, key=key)
    except TypeError:
        return st.container(border=border)


def band(kind="white"):
    """A full-width coloured section. kind: hero | gray | white."""
    _band_counter[0] += 1
    return st.container(key=f"band{kind[0]}_{_band_counter[0]}")


def html(markup):
    """Render HTML. Newlines are removed so Markdown never treats it as a code block."""
    st.markdown("".join(line.strip() for line in markup.split("\n")), unsafe_allow_html=True)


def icon(path, color="#E8601C", size=30):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="{size}" height="{size}" '
            f'fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round">{path}</svg>')


ICONS = {
    "monitor": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
    "heart": '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
    "flask": '<path d="M10 2v7.5L4.5 19a2 2 0 0 0 1.7 3h11.6a2 2 0 0 0 1.7-3L14 9.5V2M8.5 2h7"/>',
    "trend": '<path d="M22 7l-8.5 8.5-5-5L2 17M16 7h6v6"/>',
    "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5v14Z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
    "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10ZM2 21c0-3 1.85-5.36 5.08-6"/>',
    "scale": '<path d="M12 3v18M5 21h14M5 8h14M5 8l-3 7a4 4 0 0 0 6 0L5 8ZM19 8l-3 7a4 4 0 0 0 6 0l-3-7Z"/>',
    "code": '<path d="m16 18 6-6-6-6M8 6l-6 6 6 6"/>',
    "zap": '<path d="M13 2 3 14h9l-1 8 10-12h-9l1-8Z"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
    "read": '<path d="M2 4h6a4 4 0 0 1 4 4v13a3 3 0 0 0-3-3H2zM22 4h-6a4 4 0 0 0-4 4v13a3 3 0 0 1 3-3h7z"/>',
    "pen": '<path d="M12 20h9M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/>',
    "check": '<circle cx="12" cy="12" r="10"/><path d="m8 12 3 3 5-6"/>',
    "rocket": '<path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09ZM12 15l-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2Z"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
    "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    "quote": '<path d="M3 21c3 0 7-1 7-8V5H3v8h4M14 21c3 0 7-1 7-8V5h-7v8h4"/>',
}


# ============================================================
# PAGE SETUP
# ============================================================

def init_state():
    ss = st.session_state
    ss.setdefault("results", {})
    ss.setdefault("current_topic", "")
    ss.setdefault("pending_topic", None)
    ss.setdefault("research_time", 0.0)
    if "history" not in ss:
        ss.history = load_history()


def setup(title="ResearchMind"):
    """Call first on every page."""
    icon_file = ROOT / "assets" / "logo.png"
    st.set_page_config(
        page_title="ResearchMind | Where Questions Meet Answers" if title == "ResearchMind"
        else f"{title} | ResearchMind",
        page_icon=str(icon_file) if icon_file.exists() else None,
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    _card_counter[0] = 0
    _band_counter[0] = 0
    init_state()
    inject_css()
    render_sidebar()
    render_navbar()


# ============================================================
# CSS
# ============================================================

CSS = """
<style>
@font-face { font-family: 'Poppins'; font-weight: 400; font-display: swap; src: url('app/static/Poppins-Regular.ttf') format('truetype'); }
@font-face { font-family: 'Poppins'; font-weight: 500; font-display: swap; src: url('app/static/Poppins-Medium.ttf') format('truetype'); }
@font-face { font-family: 'Poppins'; font-weight: 600; font-display: swap; src: url('app/static/Poppins-Bold.ttf') format('truetype'); }
@font-face { font-family: 'Poppins'; font-weight: 700; font-display: swap; src: url('app/static/Poppins-Bold.ttf') format('truetype'); }

:root {
    --page: #ffffff; --soft: #f6f8fa; --card: #ffffff; --line: #e6e9ee;
    --ink: #1c2030; --text: #2b2f38; --muted: #6b7280;
    --orange: #e8601c; --orange-dark: #c94d09; --orange-soft: #fdeee3;
    --teal: #52b29a; --teal-dark: #3f9a83; --rose: #c95a6b; --yellow: #edb83d; --purple: #7c5ce0;
    --black: #17181c; --shadow: 0 10px 40px rgba(28, 32, 48, .08);
}

/* ---------- base ---------- */
.stApp { background: var(--page); color: var(--text); }
.stApp, .stApp p, .stApp li, .stApp label, .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5,
.stApp button, .stApp input, .stApp textarea, .stApp a,
.stApp [data-testid="stMarkdownContainer"], .stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stMetricValue"], .stApp [data-testid="stMetricLabel"] {
    font-family: 'Poppins', 'Segoe UI', Arial, sans-serif;
}
.stApp h1, .stApp h2, .stApp h3, .stApp h4 { color: var(--ink); font-weight: 700; }
.block-container { max-width: 1180px; padding-top: 3.7rem; padding-bottom: 0; }
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p { color: var(--muted) !important; }
.stApp a { color: var(--orange); }
footer { visibility: hidden; }
[data-testid="stSidebarNav"] { display: none; }
[data-testid="stMain"], section.stMain { overflow-x: hidden; }

/* ---------- black top strip ---------- */
[data-testid="stHeader"] { background: var(--black) !important; height: 2.75rem; min-height: 2.75rem; }
[data-testid="stHeader"]::after {
    content: "Email: __EMAIL__"; position: absolute; right: 1.5rem; top: 50%; transform: translateY(-50%);
    color: #fff; font-size: .78rem; font-family: 'Poppins', Arial, sans-serif;
}
[data-testid="stToolbarActions"], [data-testid="stAppDeployButton"], [data-testid="stDeployButton"], .stDeployButton,
#MainMenu, [data-testid="stMainMenu"], [data-testid="stStatusWidget"] { display: none !important; }
[data-testid="stHeader"] button, [data-testid="stHeader"] span, [data-testid="stHeader"] svg { color: #fff !important; fill: currentColor; }

/* ---------- sidebar ---------- */
section[data-testid="stSidebar"] { background: #fff; border-right: 1px solid var(--line); }
section[data-testid="stSidebar"] h4 { font-size: .8rem; letter-spacing: .08em; text-transform: uppercase; color: var(--muted); font-weight: 600; }
section[data-testid="stSidebar"] .stButton > button { justify-content: flex-start; font-size: .84rem; font-weight: 500; min-height: 40px; background: #fff; border: 1px solid var(--line); color: var(--text); }
section[data-testid="stSidebar"] .stButton > button p { text-align: left; color: var(--text); font-weight: 500; }
section[data-testid="stSidebar"] .stButton > button:hover { border-color: var(--orange); background: var(--orange-soft); }
.side-brand { display: flex; align-items: center; gap: 10px; font-weight: 700; font-size: 1.15rem; color: var(--ink); }

/* ---------- buttons ---------- */
.stButton > button, .stDownloadButton > button, .stFormSubmitButton > button {
    border-radius: 8px !important; min-height: 46px; font-weight: 600; box-shadow: none;
    background: #fff; color: var(--ink); border: 1px solid #cfd4dd;
}
.stButton > button p, .stDownloadButton > button p, .stFormSubmitButton > button p { color: inherit; font-weight: 600; }
.stButton > button:hover { border-color: var(--orange); color: var(--orange-dark); background: #fff; }
.stButton > button[kind="primary"], button[data-testid="stBaseButton-primary"], .stFormSubmitButton > button {
    background: var(--orange) !important; border-color: var(--orange) !important; color: #fff !important;
}
.stButton > button[kind="primary"] p, button[data-testid="stBaseButton-primary"] p, .stFormSubmitButton > button p { color: #fff !important; }
.stButton > button[kind="primary"]:hover, button[data-testid="stBaseButton-primary"]:hover, .stFormSubmitButton > button:hover {
    background: var(--orange-dark) !important; border-color: var(--orange-dark) !important;
}
.stDownloadButton > button { background: var(--teal) !important; border-color: var(--teal) !important; color: #fff !important; }
.stDownloadButton > button p { color: #fff !important; }
.stDownloadButton > button:hover { background: var(--teal-dark) !important; border-color: var(--teal-dark) !important; color: #fff !important; }

/* ---------- inputs ---------- */
.stTextInput input, .stTextArea textarea { background: #fff !important; color: var(--ink) !important; border: 1px solid #cfd4dd !important; border-radius: 8px !important; }
.stTextInput input { min-height: 50px; }
.stTextInput input:focus, .stTextArea textarea:focus { border-color: var(--orange) !important; box-shadow: 0 0 0 3px rgba(232,96,28,.14) !important; }
.stTextInput input::placeholder, .stTextArea textarea::placeholder { color: #8b93a1 !important; }

/* ---------- cards ---------- */
[class*="st-key-card_"], div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #fff !important; border: 1px solid var(--line) !important; border-radius: 14px; box-shadow: var(--shadow);
}
.st-key-inputbox { background-color: var(--soft) !important; box-shadow: none !important; }
[data-testid="stMetric"] { background: var(--card); border: 1px solid var(--line); border-radius: 14px; padding: 14px 16px; box-shadow: var(--shadow); }
[data-testid="stMetricLabel"] p { color: var(--muted); }
[data-testid="stMetricValue"] { color: var(--ink); }
[data-testid="stExpander"] { background: var(--card); border: 1px solid var(--line); border-radius: 12px; box-shadow: none; }
[data-testid="stExpander"] summary p { color: var(--ink); font-weight: 600; }
button[data-baseweb="tab"] p { font-weight: 600; }
button[data-baseweb="tab"][aria-selected="true"] p { color: var(--orange); }

/* ---------- full-width bands ---------- */
[class*="st-key-bandh_"], [class*="st-key-bandg_"], [class*="st-key-bandw_"], .st-key-zfooter, .st-key-navbar { position: relative; isolation: isolate; }
[class*="st-key-bandh_"]::before, [class*="st-key-bandg_"]::before, [class*="st-key-bandw_"]::before, .st-key-zfooter::before, .st-key-navbar::before {
    content: ""; position: absolute; z-index: -1; top: -1rem; bottom: -1rem; left: -100vw; right: -100vw;
}
[class*="st-key-bandh_"]::before { background: var(--soft); }
[class*="st-key-bandg_"]::before { background: #f7f8fa; }
[class*="st-key-bandw_"]::before { background: #fff; }
[class*="st-key-bandh_"] { padding: 3rem 0 3.4rem; }
[class*="st-key-bandg_"], [class*="st-key-bandw_"] { padding: 3.6rem 0; }
.st-key-zfooter { padding: 3.2rem 0 0; margin-top: 3.4rem; }
.st-key-zfooter::before { background: var(--soft); top: -1rem; bottom: 0; }

/* ---------- navbar ---------- */
.st-key-navbar { margin-bottom: .6rem; }
.st-key-navbar::before { background: #fff; border-bottom: 1px solid var(--line); top: -3rem; bottom: -.9rem; }
.st-key-navbar > div { align-items: center; }
.brand { display: flex; align-items: center; gap: 10px; font-weight: 700; font-size: 1.55rem; color: var(--ink); letter-spacing: -.01em; }
.brand b { color: var(--orange); font-weight: 700; }
.st-key-navbar .brand { position: relative; top: -8px; }
a[data-testid="stPageLink-NavLink"] { border-radius: 8px; justify-content: center; }
a[data-testid="stPageLink-NavLink"] p { color: var(--text); font-weight: 500; font-size: .95rem; }
a[data-testid="stPageLink-NavLink"]:hover { background: var(--orange-soft); }
a[data-testid="stPageLink-NavLink"]:hover p { color: var(--orange-dark); }
.st-key-nav_cta a[data-testid="stPageLink-NavLink"] { background: var(--teal); }
.st-key-nav_cta a[data-testid="stPageLink-NavLink"] p { color: #fff; font-weight: 600; }
.st-key-nav_cta a[data-testid="stPageLink-NavLink"]:hover { background: var(--teal-dark); }
.st-key-navbar a[data-testid="stPageLink-NavLink"][aria-current="page"]:not(.st-key-nav_cta *) { background: transparent !important; }
.st-key-nav_cta a {
    width: auto !important;
    padding: 10px 20px !important;
    white-space: nowrap !important;
    min-height: 42px !important;
}
/* ---------- typography ---------- */
.kicker { text-align: center; color: #7b8494; font-size: .78rem; font-weight: 600; letter-spacing: .22em; text-transform: uppercase; }
.sec-title { text-align: center; font-weight: 700; font-size: clamp(1.7rem, 3.4vw, 2.5rem); line-height: 1.25; color: var(--ink); margin: .5rem 0 .4rem; }
.sec-sub { text-align: center; color: var(--muted); font-size: 1rem; max-width: 620px; margin: .9rem auto 2.2rem; line-height: 1.75; }
.uline { position: relative; display: inline-block; }
.uline::after { content: ""; position: absolute; left: 12%; right: 12%; bottom: -9px; height: 7px;
    background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 8' preserveAspectRatio='none'%3E%3Cpath d='M2 6 Q50 -2 98 6' fill='none' stroke='%23E8601C' stroke-width='2.4' stroke-linecap='round'/%3E%3C/svg%3E") center / 100% 100% no-repeat; }
.or { color: var(--orange); } .rose { color: var(--rose); } .teal { color: var(--teal); }
.left-kicker { color: #7b8494; font-size: .78rem; font-weight: 600; letter-spacing: .22em; text-transform: uppercase; }
.left-title { font-weight: 700; font-size: clamp(1.8rem, 3.2vw, 2.5rem); line-height: 1.25; color: var(--ink); margin: .6rem 0 1.1rem; }
.left-text { color: var(--muted); font-size: 1rem; line-height: 1.85; }
.card-name { font-weight: 700; font-size: 1.3rem; color: var(--ink); margin: 2px 0; }
.card-title { font-weight: 700; font-size: 1.05rem; color: var(--ink); margin-bottom: 6px; }
.card-text { color: var(--muted); font-size: .9rem; line-height: 1.7; }
.tag { font-size: .7rem; font-weight: 600; letter-spacing: .12em; color: var(--muted); text-transform: uppercase; }
ul.ticks { list-style: none; padding: 0; margin: 12px 0 0; }
ul.ticks li { color: var(--text); font-size: .9rem; margin: 8px 0; padding-left: 26px; position: relative; }
ul.ticks li::before { content: ""; position: absolute; left: 0; top: 5px; width: 14px; height: 8px; border-left: 3px solid var(--yellow); border-bottom: 3px solid var(--yellow); transform: rotate(-45deg); }
.zbtn, .stApp a.zbtn { display: inline-block; background: var(--teal); color: #fff !important; padding: 15px 30px; border-radius: 6px; font-weight: 600; font-size: 1rem; text-decoration: none !important; }
.zbtn:hover, .stApp a.zbtn:hover { background: var(--teal-dark); }
.stApp a.zbtn.orange { background: var(--orange); } .stApp a.zbtn.orange:hover { background: var(--orange-dark); }
.dots { position: absolute; width: 130px; height: 130px; pointer-events: none; opacity: .55;
    background-image: radial-gradient(var(--teal) 1.6px, transparent 1.7px); background-size: 14px 14px; }

/* ---------- hero ---------- */
.hero-title { font-weight: 700; font-size: clamp(2.3rem, 4.8vw, 3.7rem); line-height: 1.15; color: var(--ink); margin: 0 0 1.4rem; letter-spacing: -.01em; }
.hero-text { color: #4b5160; font-size: 1.12rem; line-height: 1.85; max-width: 560px; margin-bottom: 2rem; }
.hero-art { position: relative; height: 430px; max-width: 460px; margin-left: auto; }
.hero-art .arch { position: absolute; right: 10px; top: 0; width: 330px; height: 410px; border-radius: 165px 165px 22px 22px; background: linear-gradient(165deg, #fde1cf, #f6b08a); }
.hero-art .doc { position: absolute; right: 52px; top: 96px; width: 250px; padding: 22px 20px; border-radius: 16px; background: #fff; box-shadow: 0 18px 50px rgba(28,32,48,.18); transform: rotate(3deg); }
.hero-art .doc i { display: block; height: 8px; border-radius: 4px; background: #e9ecf1; margin: 11px 0; }
.hero-art .doc i.h { height: 12px; width: 70%; background: var(--orange); margin-top: 0; }
.hero-art .doc i.s { width: 55%; } .hero-art .doc i.m { width: 82%; }
.hero-art .chips { display: flex; gap: 6px; margin-top: 16px; }
.hero-art .chips span { font-size: .68rem; font-weight: 600; padding: 4px 9px; border-radius: 20px; background: #e8f5f0; color: var(--teal-dark); }
.hero-art .float { position: absolute; left: 0; bottom: 8px; background: #fff; border-radius: 12px; padding: 16px 22px 16px 20px; box-shadow: var(--shadow); }
.hero-art .float b.t { display: block; font-size: 1.02rem; color: var(--ink); margin-bottom: 8px; }
.hero-art .float .row { display: flex; align-items: center; gap: 14px; }
.hero-art .avs { display: flex; } .hero-art .avs span { width: 32px; height: 32px; border-radius: 50%; border: 2px solid #fff; margin-left: -8px; color: #fff; font-size: .72rem; font-weight: 700; display: flex; align-items: center; justify-content: center; }
.hero-art .avs span:first-child { margin-left: 0; }
.hero-art .num { font-size: 1.5rem; font-weight: 700; color: var(--orange); line-height: 1; }
.hero-art .lbl { font-size: .85rem; color: var(--muted); }
.hero-art .blob { position: absolute; left: 70px; top: 190px; width: 46px; height: 32px; border-radius: 55% 45% 60% 40%; background: var(--yellow); }
.hero-art .wave { position: absolute; right: 0; top: -6px; }

/* ---------- category grid ---------- */
.cat-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; }
a.cat { display: flex; align-items: center; gap: 24px; padding: 34px 36px; border-radius: 12px; text-decoration: none !important; transition: transform .15s ease; }
a.cat:hover { transform: translateY(-3px); }
a.cat span { font-weight: 700; font-size: 1.05rem; color: var(--ink); }

/* ---------- split feature ---------- */
.split-art { position: relative; height: 400px; border-radius: 26px 26px 26px 120px; overflow: hidden; background: linear-gradient(150deg, #cfeee4, #52b29a); }
.split-art .doc { position: absolute; left: 44px; top: 54px; width: 62%; padding: 24px; border-radius: 16px; background: #fff; box-shadow: 0 18px 50px rgba(28,32,48,.2); }
.split-art .doc i { display: block; height: 9px; border-radius: 5px; background: #e9ecf1; margin: 12px 0; }
.split-art .doc i.h { width: 60%; height: 14px; background: var(--rose); margin-top: 0; }
.split-art .doc i.m { width: 80%; } .split-art .doc i.s { width: 45%; }
.split-art .stat { position: absolute; right: 24px; bottom: 28px; background: #fff; border-radius: 12px; padding: 16px 22px; box-shadow: var(--shadow); display: flex; align-items: center; gap: 14px; }
.split-art .stat .n { font-size: 1.8rem; font-weight: 700; color: var(--teal); line-height: 1; }
.split-art .stat .l { font-size: .85rem; color: var(--muted); }
.checks { list-style: none; padding: 0; margin: 1.4rem 0 0; }
.checks li { font-weight: 600; color: var(--ink); font-size: 1.05rem; padding: 7px 0 7px 34px; position: relative; }
.checks li::before { content: ""; position: absolute; left: 4px; top: 13px; width: 15px; height: 8px; border-left: 3px solid var(--yellow); border-bottom: 3px solid var(--yellow); transform: rotate(-45deg); }

/* ---------- topic cards ---------- */
.t-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 22px; }
a.tcard { display: block; background: #fff; border-radius: 16px; overflow: hidden; box-shadow: var(--shadow); text-decoration: none !important; transition: transform .15s ease; }
a.tcard:hover { transform: translateY(-4px); }
.tcard .ban { position: relative; height: 150px; display: flex; align-items: center; justify-content: center; }
.tcard .pill { position: absolute; top: 14px; right: 14px; background: var(--orange); color: #fff; font-size: .78rem; font-weight: 600; padding: 7px 12px; border-radius: 6px; }
.tcard .bd { padding: 20px 22px 8px; }
.tcard .chip { display: inline-block; background: #e8f5f0; color: var(--teal-dark); font-size: .78rem; font-weight: 600; padding: 5px 14px; border-radius: 20px; margin-bottom: 12px; }
.tcard h4 { font-size: 1.02rem; line-height: 1.4; color: var(--ink); margin: 0 0 10px; min-height: 2.8em; }
.tcard .rate { color: var(--yellow); font-size: .95rem; letter-spacing: 2px; } .tcard .rate small { color: var(--muted); letter-spacing: 0; font-size: .8rem; }
.tcard .price { font-weight: 700; font-size: 1.25rem; color: var(--teal); margin: 8px 0 14px; }
.tcard .ft { display: flex; justify-content: space-between; border-top: 1px solid var(--line); padding: 14px 22px 18px; color: var(--muted); font-size: .85rem; }

/* ---------- stats ---------- */
.stats { position: relative; display: grid; grid-template-columns: 1fr 1fr; max-width: 640px; margin: 0 auto; background: #fff; border-radius: 14px; box-shadow: var(--shadow); }
.stats > div { padding: 46px 20px; text-align: center; }
.stats > div:nth-child(odd) { border-right: 1px solid var(--line); } .stats > div:nth-child(-n+2) { border-bottom: 1px solid var(--line); }
.stats .n { font-size: 2.7rem; font-weight: 700; line-height: 1.1; } .stats .l { margin-top: 12px; font-weight: 600; letter-spacing: .08em; color: #4b5160; font-size: .88rem; text-transform: uppercase; }

/* ---------- who-for / agents / tech ---------- */
.two-col { display: grid; grid-template-columns: 1fr 1.6fr; gap: 40px; align-items: start; }
.q-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 22px; }
.qcard { background: #fff; border-radius: 16px; padding: 30px; box-shadow: var(--shadow); }
.qcard .av { width: 58px; height: 58px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin-bottom: 18px; position: relative; }
.qcard p { color: var(--muted); line-height: 1.8; font-size: .98rem; margin: 0 0 14px; }
.qcard b { color: var(--ink); font-size: 1.05rem; display: block; } .qcard small { color: var(--muted); font-size: .9rem; }
.a-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 22px; }
.acard { background: #fff; border-radius: 16px; overflow: hidden; box-shadow: var(--shadow); }
.acard .top { position: relative; height: 190px; display: flex; align-items: center; justify-content: center; }
.acard .top .ic { width: 84px; height: 84px; border-radius: 50%; background: #fff; display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 24px rgba(28,32,48,.12); }
.acard .top .sn { position: absolute; top: 14px; right: 14px; width: 38px; height: 38px; border-radius: 50%; background: var(--orange); color: #fff; font-weight: 700; display: flex; align-items: center; justify-content: center; }
.acard .bd { padding: 20px 22px 24px; } .acard h4 { margin: 0 0 4px; font-size: 1.12rem; } .acard p { margin: 0; color: var(--muted); font-size: .9rem; line-height: 1.65; }
.tech-grid { display: grid; grid-template-columns: repeat(4, 1fr); border: 1px solid var(--line); border-radius: 10px; background: #fff; overflow: hidden; }
.tech-grid div { height: 96px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px; border-right: 1px solid var(--line); border-bottom: 1px solid var(--line); font-weight: 700; color: var(--ink); font-size: .92rem; }
.tech-grid div:nth-child(4n) { border-right: 0; } .tech-grid div:nth-child(n+5) { border-bottom: 0; }
.tech-grid i { width: 14px; height: 14px; border-radius: 50%; display: block; }
.cta { text-align: center; }
.cta .big { font-weight: 700; font-size: clamp(2.2rem, 4.4vw, 3.3rem); color: var(--ink); }
.cta .mid { font-weight: 700; font-size: clamp(1.4rem, 2.6vw, 2rem); color: var(--ink); margin: .5rem 0 1.8rem; }

/* ---------- inner pages ---------- */
.mcard { background: #fff; border-radius: 16px; padding: 34px 38px; box-shadow: var(--shadow); margin-bottom: 22px; }
.mcard h3 { display: flex; align-items: center; gap: 12px; font-size: 1.5rem; margin: 0 0 14px; }
.mcard p { color: #3b4150; font-size: 1.02rem; line-height: 1.85; margin: 0 0 10px; }
.s3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 22px; margin-bottom: 22px; }
.s3 > div { background: #fbf0ee; border-radius: 16px; padding: 30px 10px; text-align: center; }
.s3 .n { font-size: 2.6rem; font-weight: 700; color: var(--orange); line-height: 1.2; } .s3 .l { font-weight: 700; color: var(--ink); }
.s2 { display: grid; grid-template-columns: 1fr 1fr; gap: 22px; } .s2 .mcard { margin-bottom: 0; } .s2 .mcard h3 { font-size: 1.3rem; }
.contact-title { text-align: center; font-weight: 700; font-size: 2.4rem; color: var(--ink); margin: 0; }
.contact-line { width: min(500px, 80%); height: 2px; background: #f3d6c4; margin: 1.1rem auto 2rem; }
.contact-band { display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; background: #d65d26; border-radius: 12px; padding: 38px 20px; color: #fff; max-width: 880px; margin: 0 auto; }
.contact-band .c { text-align: center; } .contact-band .c small { display: block; font-size: 1.3rem; font-weight: 600; } .contact-band .c a, .contact-band .c span { color: #fff !important; font-size: clamp(1.2rem, 2.6vw, 2.1rem); font-weight: 700; text-decoration: none !important; word-break: break-all; }
.contact-band .or-dot { width: 74px; height: 74px; border-radius: 50%; background: #fff; color: #d65d26; font-size: 1.25rem; display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 24px rgba(0,0,0,.18); }

/* ---------- footer ---------- */
.foot-grid { display: grid; grid-template-columns: 1.3fr 1fr 1fr 1.3fr; gap: 40px; padding-bottom: 2.6rem; }
.foot-grid h5 { font-size: 1.35rem; font-weight: 700; color: var(--ink); margin: 0 0 1.3rem; }
.foot-grid p, .foot-grid li, .foot-grid li a { color: var(--muted) !important; font-size: .98rem; line-height: 1.75; }
.foot-grid ul { list-style: none; padding: 0; margin: 0; } .foot-grid li { margin: 0 0 .85rem; }
.stApp .foot-grid li a { text-decoration: none; } .stApp .foot-grid li a:hover { color: var(--orange) !important; }
.foot-grid p b { color: var(--muted); font-weight: 700; }
.soc { display: flex; gap: 18px; margin-top: 1.3rem; align-items: center; }
.foot-bottom { position: relative; border-top: 1px solid #e2e6ec; text-align: center; padding: 1.6rem 0 1.8rem; color: var(--muted); font-size: .98rem; }
.foot-bottom b { color: var(--teal); font-weight: 600; }
.stApp a.totop { position: absolute; right: 0; top: 14px; width: 52px; height: 52px; border: 2px solid var(--rose); border-radius: 50%; display: flex; align-items: center; justify-content: center; text-decoration: none; }

@media (max-width: 900px) {
    .cat-grid, .a-grid, .t-grid { grid-template-columns: 1fr 1fr; }
    .two-col, .q-grid, .s2, .foot-grid { grid-template-columns: 1fr; }
    .s3 { grid-template-columns: 1fr; } .hero-art { margin: 1rem auto 0; }
}
@media (max-width: 600px) {
    .cat-grid, .a-grid, .t-grid { grid-template-columns: 1fr; }
    .contact-band { grid-template-columns: 1fr; gap: 20px; } .tech-grid { grid-template-columns: 1fr 1fr; }
    .block-container { padding-left: 1rem; padding-right: 1rem; }
}
</style>
"""


def inject_css():
    st.markdown(CSS.replace("__EMAIL__", CONTACT_EMAIL), unsafe_allow_html=True)


# ============================================================
# NAVBAR + SIDEBAR
# ============================================================


def render_navbar():
    html('<div id="top"></div>')

    with box("navbar", border=False):
        cols = st.columns(
            [2.3, 0.7, 1.0, 1.3, 0.6, 0.95, 0.75, 1.5],
            vertical_alignment="center"
        )

        with cols[0]:
            html(BRAND)

        pages = [
            PAGE_HOME,
            PAGE_ABOUT_US,
            PAGE_HOW,
            PAGE_FAQ,
            PAGE_CONTACT,
            PAGE_ABOUT,
        ]

        labels = [
            "Home",
            "About Us",
            "How It Works",
            "FAQ",
            "Contact",
            "About",
        ]

        for col, page, label in zip(cols[1:7], pages, labels):
            with col:
                if page == PAGE_HOME:
                    html('<a href="./" target="_self">Home</a>')
                else:
                    st.page_link(page, label=label)

        with cols[7]:
            with box("nav_cta", border=False):
                html(
                    '<a class="zbtn" href="./#start-research" '
                    'target="_self">Start Research</a>'
                )

def render_sidebar():
    with st.sidebar:
        html(f'<div class="side-brand">{LOGO_SVG}<span>ResearchMind</span></div>')
        st.caption("Your AI research workspace")
        st.divider()
        st.markdown("#### Recent research")
        history = st.session_state.history
        if not history:
            st.caption("No research yet. Your searches will appear here.")
        else:
            for index, item in enumerate(reversed(history)):
                real_index = len(history) - 1 - index
                name = str(item.get("topic", "Untitled research"))
                if len(name) > 34:
                    name = name[:34] + "..."
                if st.button(name, key=f"history_button_{real_index}", use_container_width=True):
                    st.session_state.results = item.get("results", {})
                    st.session_state.current_topic = item.get("topic", "")
                    st.session_state.pending_topic = item.get("topic", "")
                    st.session_state.research_time = item.get("time", 0.0)
                    st.switch_page(PAGE_HOME)
        st.divider()
        if st.button("Clear history", key="clear_history_button", use_container_width=True):
            st.session_state.history = []
            save_history([])
            st.session_state.results = {}
            st.session_state.current_topic = ""
            st.session_state.pending_topic = ""
            st.rerun()


# ============================================================
# REUSABLE SECTION PIECES
# ============================================================

def section_head(kicker, title_html, sub=None):
    parts = [f'<div class="kicker">{kicker}</div>'] if kicker else []
    parts.append(f'<div class="sec-title">{title_html}</div>')
    if sub:
        parts.append(f'<div class="sec-sub">{sub}</div>')
    html("".join(parts))


def topic_href(topic):
    return f"./?topic={quote(topic)}"


TOPICS = [
    ("Technology & AI", "monitor", "#2f9e87", "#f1f8f5", "Latest advances in artificial intelligence"),
    ("Health & Medicine", "heart", "#e0526b", "#fdf1f3", "Recent breakthroughs in medicine and healthcare"),
    ("Science & Discovery", "flask", "#3cb26b", "#f1f9f3", "Recent CRISPR gene editing breakthroughs"),
    ("Business & Finance", "trend", "#e8a317", "#fdf8ee", "Global business and finance trends in 2026"),
    ("Education & Careers", "book", "#7c5ce0", "#f4f2fd", "The future of online education and careers"),
    ("Environment & Climate", "leaf", "#e07a2f", "#fdf4ee", "Recent progress in climate change solutions"),
    ("Law & Policy", "scale", "#4f6ef0", "#f1f4fd", "How AI regulation is evolving around the world"),
    ("Engineering & Code", "code", "#d6409f", "#fdf0f8", "How are AI agents changing software development?"),
    ("Energy & Space", "zap", "#3b8fe0", "#f1f7fd", "Recent progress in fusion energy"),
]

POPULAR = [
    ("Technology", "LLM agents in 2026", "monitor", "#fbd9c4,#f4a77b"),
    ("Science", "Recent CRISPR gene editing breakthroughs", "flask", "#d6efe6,#7cc9b1"),
    ("Energy", "Recent progress in fusion energy", "zap", "#dbe5fb,#8fa8ee"),
    ("Software", "How are AI agents changing software development?", "code", "#f9d6e6,#e58bb4"),
]

AGENTS = [
    ("Search Agent", "Finds recent web pages", "Uses Tavily to find recent pages and keeps the 3 best sources.", "search", "#e2f3ee", "#2f9e87"),
    ("Reader Agent", "Reads the best source", "Picks one relevant page and pulls out the important facts.", "read", "#fdeee3", "#e8601c"),
    ("Writer Chain", "Writes the report", "Turns search results and notes into a structured report.", "pen", "#f4f2fd", "#7c5ce0"),
    ("Critic Chain", "Reviews the report", "Scores it out of 10 and lists strengths and weaknesses.", "check", "#fdf1f3", "#c95a6b"),
]

TECH = [("Streamlit", "#e8601c"), ("LangChain", "#2f9e87"), ("Groq", "#c95a6b"), ("Tavily", "#7c5ce0"),
        ("Python", "#edb83d"), ("BeautifulSoup", "#3b8fe0"), ("Requests", "#d6409f"), ("GitHub", "#1c2030")]


def render_home_sections():
    """Landing-page sections shown on the home page below the research tool."""
    # --- categories
    with band("white"):
        section_head(None, 'Explore Research by <span class="uline">Category</span> on ResearchMind',
                     "Where questions meet answers — find sourced, reviewed research on any topic, field or timeline.")
        cards = "".join(
            f'<a class="cat" href="{topic_href(t)}" target="_self" style="background:{bg}">'
            f'{icon(ICONS[ic], col, 46)}<span>{name}</span></a>'
            for name, ic, col, bg, t in TOPICS
        )
        html(f'<div class="cat-grid">{cards}</div>')

    # --- split feature
    with band("white"):
        left, right = st.columns([1, 1.05], gap="large", vertical_alignment="center")
        with left:
            html('<div class="split-art"><div class="doc"><i class="h"></i><i></i><i class="m"></i><i></i><i class="s"></i>'
                 '<i class="m"></i></div><div class="stat"><div class="n">2+2</div><div class="l">Agents &amp;<br>Chains</div></div></div>')
        with right:
            html('<div class="left-kicker">The future of research</div>'
                 '<div class="left-title">Research Without Limits With <span class="rose uline">ResearchMind</span></div>'
                 '<div class="left-text">ResearchMind is a multi-agent AI assistant where questions and answers connect without '
                 'friction. Search. Read. Write. — get a structured, sourced research report delivered in minutes, not hours.</div>'
                 '<ul class="checks"><li>2 Agents + 2 Chains</li><li>Linked Sources</li><li>Built-in Critic Review</li></ul>')

    # --- popular topics
    with band("gray"):
        section_head("Trending topics", 'Explore Popular Topics &amp; <span class="uline">Start Research</span>')
        cards = ""
        for cat, topic, ic, grad in POPULAR:
            g1, g2 = grad.split(",")
            cards += (
                f'<a class="tcard" href="{topic_href(topic)}" target="_self">'
                f'<div class="ban" style="background:linear-gradient(135deg,{g1},{g2})">{icon(ICONS[ic], "#fff", 64)}'
                f'<span class="pill">~1 Min</span></div>'
                f'<div class="bd"><span class="chip">{cat}</span><h4>{topic}</h4>'
                f'<div class="rate">★★★★★ <small>(Critic-scored /10)</small></div>'
                f'<div class="price">Free</div></div>'
                f'<div class="ft"><span>3 Sources</span><span>4 Agents</span></div></a>'
            )
        html(f'<div class="t-grid">{cards}</div>')

    # --- stats
    with band("white"):
        html('<div style="position:relative"><div class="dots" style="left:12%;top:-30px"></div><div class="stats">'
             '<div><div class="n" style="color:#52b29a">2+2</div><div class="l">AI Agents &amp; Chains</div></div>'
             '<div><div class="n" style="color:#c95a6b">3</div><div class="l">Sources Per Report</div></div>'
             '<div><div class="n" style="color:#edb83d">10</div><div class="l">Point Critic Score</div></div>'
             '<div><div class="n" style="color:#7c5ce0">2</div><div class="l">Export Formats</div></div></div></div>')

    # --- who it is for
    with band("white"):
        html('<div class="two-col"><div><div class="left-kicker">Who it is for</div>'
             '<div class="left-title">What Our <span class="uline">ResearchMind</span> Community Needs</div>'
             '<div class="left-text">Students and professionals use ResearchMind to learn, collaborate and decide faster '
             '— building knowledge without borders.</div><br>'
             '<a class="zbtn orange" href="How_It_Works" target="_self">How It Works &rarr;</a></div>'
             '<div class="q-grid">'
             f'<div class="qcard"><div class="av" style="background:#fdeee3">{icon(ICONS["book"], "#e8601c", 28)}</div>'
             '<p>Turn any assignment topic into a structured first draft with linked sources you can check and cite.</p>'
             '<b>Students</b><small>Learners &amp; Researchers</small></div>'
             f'<div class="qcard"><div class="av" style="background:#e8f5f0">{icon(ICONS["briefcase"], "#2f9e87", 28)}</div>'
             '<p>Scan a new field quickly, then open the linked sources to verify the facts that matter to you.</p>'
             '<b>Professionals</b><small>Analysts &amp; Creators</small></div></div></div>')

    # --- agents
    with band("gray"):
        section_head("Meet the team", 'Featured Agents on <span class="uline">ResearchMind</span>')
        cards = "".join(
            f'<div class="acard"><div class="top" style="background:{bg}"><div class="ic">{icon(ICONS[ic], col, 40)}</div>'
            f'<span class="sn">{i}</span></div><div class="bd"><h4>{name}</h4>'
            f'<p><b style="color:{col}">{role}</b><br>{text}</p></div></div>'
            for i, (name, role, text, ic, bg, col) in enumerate(AGENTS, start=1)
        )
        html(f'<div class="a-grid">{cards}</div>')

    # --- call to action
    with band("white"):
        html('<div class="cta"><div class="big">Search. Read. Write. <span class="or">Critique.</span></div>'
             '<div class="mid">Start Your Research on ResearchMind</div>'
             '<a class="zbtn" href="#start-research" target="_self">Get started now &rarr;</a></div>')

    # --- technology
    with band("gray"):
        left, right = st.columns([1, 1.5], gap="large", vertical_alignment="center")
        with left:
            html('<div class="left-kicker">Trusted technology</div>'
                 '<div class="left-title">Technology That Powers <span class="uline">ResearchMind</span></div>'
                 '<div class="left-text">From search to scoring — open, modern tools that turn questions into answers '
                 'without borders.</div>')
        with right:
            tiles = "".join(f'<div><i style="background:{c}"></i>{n}</div>' for n, c in TECH)
            html(f'<div class="tech-grid">{tiles}</div>')

    # --- faq preview
    with band("white"):
        section_head("FAQ", 'Frequently Asked <span class="uline">Questions</span>',
                     "Quick answers about how ResearchMind works.")
        for _cat, question, answer in FAQS[:5]:
            with st.expander(question):
                st.write(answer)
        st.page_link(PAGE_FAQ, label="See all questions →")


def page_title(kicker, title_html, sub):
    with band("gray"):
        section_head(kicker, title_html, sub)


# ============================================================
# FOOTER
# ============================================================

SOC_GITHUB = ('<svg viewBox="0 0 24 24" width="26" height="26" fill="#1c2030"><path d="M12 .5a11.5 11.5 0 0 0-3.64 22.41c.58.1.79-.25.79-.56v-2c-3.2.7-3.88-1.37-3.88-1.37-.52-1.33-1.28-1.69-1.28-1.69-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.69 0-1.26.45-2.28 1.19-3.09-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.78 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.81 1.19 1.83 1.19 3.09 0 4.42-2.7 5.4-5.27 5.68.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 12 .5Z"/></svg>')
SOC_LINKEDIN = ('<svg viewBox="0 0 24 24" width="26" height="26" fill="#0a66c2"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.34V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28ZM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12ZM7.12 20.45H3.56V9h3.56v11.45ZM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0Z"/></svg>')
SOC_MAIL = ('<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="#e8601c" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>')


def render_footer():
    with st.container(key="zfooter"):
        html(
            '<div class="foot-grid">'
            f'<div>{BRAND.replace("1.55rem", "1.4rem")}'
            '<p style="margin-top:1.1rem">ResearchMind — Where Questions Meet Answers. The future of research is here. '
            'Search. Read. Write. Critique.</p>'
            '<p><b>Built by:</b> Aanya Verma</p><p><b>Based in:</b> Lucknow, India</p>'
            f'<p><b>Email:</b> {CONTACT_EMAIL}</p></div>'
            '<div><h5>ResearchMind Platform</h5><ul><li><a href="About_Us" target="_self">About Us</a></li>'
            '<li><a href="./" target="_self">Start Research</a></li><li><a href="How_It_Works" target="_self">How It Works</a></li>'
            '<li><a href="About" target="_self">About the Project</a></li></ul></div>'
            '<div><h5>Links</h5><ul><li><a href="Contact" target="_self">Contact Us</a></li>'
            '<li><a href="FAQ" target="_self">FAQ\'s</a></li>'
            f'<li><a href="{GITHUB_URL}" target="_blank">GitHub Repository</a></li>'
            f'<li><a href="{DEMO_URL}" target="_blank">Live Demo</a></li></ul></div>'
            '<div><h5>Contacts</h5><p>Questions, ideas or feedback? Send us a message and we will get back to you.</p>'
            '<a class="zbtn" href="Contact" target="_self" style="padding:12px 24px">Contact Us &rarr;</a>'
            f'<div class="soc"><a href="{GITHUB_URL}" target="_blank">{SOC_GITHUB}</a>'
            f'<a href="{LINKEDIN_URL}" target="_blank">{SOC_LINKEDIN}</a>'
            f'<a href="mailto:{CONTACT_EMAIL}">{SOC_MAIL}</a></div></div></div>'
            f'<div class="foot-bottom">Copyright {datetime.now().year} <b>ResearchMind</b> — Search. Read. Write. Critique. All Rights Reserved'
            '<a class="totop" href="#top" target="_self">'
            '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#c95a6b" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="m6 15 6-6 6 6"/></svg></a></div>'
        )
