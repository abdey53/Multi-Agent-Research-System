import html
import streamlit as st
from src.pipelines.pipelines import research_pipeline

st.set_page_config(
    page_title="ResearcherAgent — Multi-Agent AI System",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- Custom CSS (Dark Glass Theme matching ResearcherAgent UI) ---
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    --bg-base: #060b16;
    --card-bg: rgba(15, 23, 42, 0.72);
    --card-border: rgba(148, 163, 184, 0.14);
    --text-main: #e5edf8;
    --text-muted: #94a3b8;
    --accent-cyan: #38bdf8;
    --accent-purple: #8b5cf6;
    --accent-violet: #a78bfa;
}

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* Full-bleed dark gradient background */
.stApp {
    background:
        radial-gradient(ellipse 80% 55% at 15% 10%, rgba(14, 116, 144, 0.24) 0%, transparent 60%),
        radial-gradient(ellipse 70% 50% at 88% 12%, rgba(91, 33, 182, 0.24) 0%, transparent 60%),
        radial-gradient(ellipse 90% 60% at 50% 100%, rgba(30, 58, 138, 0.18) 0%, transparent 65%),
        #060b16 !important;
    color: var(--text-main);
}

/* Hide default Streamlit chrome */
#MainMenu, footer, header[data-testid="stHeader"] {
    visibility: hidden;
    height: 0;
}

.block-container {
    max-width: 1180px;
    padding-top: 2.8rem;
    padding-bottom: 4rem;
}

/* Hero Section */
.hero-wrap {
    text-align: center;
    padding: 0.5rem 1rem 2.2rem 1rem;
    border-bottom: 1px solid rgba(148, 163, 184, 0.14);
    margin-bottom: 2.4rem;
}

.hero-badge {
    display: inline-block;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #93c5fd;
    background: rgba(30, 64, 175, 0.28);
    border: 1px solid rgba(96, 165, 250, 0.28);
    padding: 0.36rem 0.9rem;
    border-radius: 6px;
    margin-bottom: 1.2rem;
}

.hero-title {
    font-size: clamp(2.6rem, 6.2vw, 4.9rem);
    font-weight: 800;
    line-height: 1.06;
    letter-spacing: -0.035em;
    margin: 0 0 1rem 0;
    background: linear-gradient(90deg, #38bdf8 0%, #60a5fa 42%, #8b5cf6 76%, #a78bfa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-subtitle {
    max-width: 540px;
    margin: 0 auto;
    font-size: 1rem;
    line-height: 1.65;
    color: #94a3b8;
    font-weight: 400;
}

/* Left Panel Label */
.input-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #60a5fa;
    margin: 0.2rem 0 0.5rem 0;
}

.try-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #64748b;
    margin: 1.5rem 0 0.65rem 0;
}

/* Text Input Styling */
div[data-testid="stTextInput"] > div > div > input {
    background: rgba(30, 41, 59, 0.72) !important;
    border: 1px solid rgba(148, 163, 184, 0.24) !important;
    border-radius: 10px !important;
    color: #f1f5f9 !important;
    padding: 0.85rem 1rem !important;
    font-size: 0.95rem !important;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

div[data-testid="stTextInput"] > div > div > input::placeholder {
    color: #94a3b8 !important;
}

div[data-testid="stTextInput"] > div > div > input:focus {
    border-color: rgba(56, 189, 248, 0.7) !important;
    box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.14) !important;
}

/* Primary Gradient Button */
button[kind="primary"],
button[data-testid="stBaseButton-primary"],
button[data-testid="baseButton-primary"] {
    background: linear-gradient(90deg, #38bdf8 0%, #6366f1 55%, #8b5cf6 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.72rem 1.25rem !important;
    font-weight: 600 !important;
    font-size: 0.96rem !important;
    letter-spacing: 0.01em !important;
    box-shadow: 0 10px 28px -8px rgba(56, 189, 248, 0.45), 0 6px 20px -10px rgba(139, 92, 246, 0.5) !important;
    transition: transform 0.15s ease, box-shadow 0.2s ease, filter 0.2s ease !important;
}

button[kind="primary"]:hover,
button[data-testid="stBaseButton-primary"]:hover,
button[data-testid="baseButton-primary"]:hover {
    filter: brightness(1.08);
    transform: translateY(-1px);
    box-shadow: 0 14px 32px -8px rgba(56, 189, 248, 0.55), 0 8px 24px -10px rgba(139, 92, 246, 0.65) !important;
}

/* Secondary Pill Buttons (TRY ->) */
button[kind="secondary"],
button[data-testid="stBaseButton-secondary"],
button[data-testid="baseButton-secondary"] {
    background: rgba(15, 23, 42, 0.72) !important;
    color: #cbd5e1 !important;
    border: 1px solid rgba(148, 163, 184, 0.2) !important;
    border-radius: 8px !important;
    padding: 0.45rem 0.9rem !important;
    font-size: 0.84rem !important;
    font-weight: 500 !important;
    justify-content: flex-start !important;
    text-align: left !important;
    transition: border-color 0.2s ease, color 0.2s ease, background 0.2s ease !important;
}

button[kind="secondary"]:hover,
button[data-testid="stBaseButton-secondary"]:hover,
button[data-testid="baseButton-secondary"]:hover {
    border-color: rgba(56, 189, 248, 0.55) !important;
    color: #f8fafc !important;
    background: rgba(30, 41, 59, 0.9) !important;
}

/* Pipeline Header & Cards */
.pipeline-title {
    font-size: 1.5rem;
    font-weight: 700;
    color: #f8fafc;
    margin: 0 0 1rem 0;
    letter-spacing: -0.02em;
}

.pipeline-card {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    background: var(--card-bg);
    border: 1px solid var(--card-border);
    border-radius: 14px;
    padding: 1.1rem 1.35rem;
    margin-bottom: 0.85rem;
    backdrop-filter: blur(12px);
    transition: border-color 0.25s ease, box-shadow 0.25s ease, background 0.25s ease;
}

.pipeline-card.running {
    border-color: rgba(56, 189, 248, 0.65);
    background: rgba(14, 30, 56, 0.88);
    box-shadow: 0 0 24px -6px rgba(56, 189, 248, 0.35);
}

.pipeline-card.done {
    border-color: rgba(52, 211, 153, 0.42);
    background: rgba(12, 28, 38, 0.82);
}

.pipeline-card.error {
    border-color: rgba(248, 113, 113, 0.55);
    background: rgba(42, 18, 28, 0.82);
}

.pipeline-card-left {
    display: flex;
    flex-direction: column;
    gap: 0.22rem;
}

.pipeline-step-row {
    display: flex;
    align-items: baseline;
    gap: 0.7rem;
}

.pipeline-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
    font-weight: 600;
    color: #38bdf8;
    letter-spacing: 0.06em;
}

.pipeline-name {
    font-size: 1rem;
    font-weight: 700;
    color: #f1f5f9;
}

.pipeline-desc {
    font-size: 0.84rem;
    color: #94a3b8;
}

.status-pill {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    white-space: nowrap;
    padding: 0.28rem 0.62rem;
    border-radius: 999px;
}

.status-waiting {
    color: #64748b;
    background: rgba(100, 116, 139, 0.12);
    border: 1px solid rgba(100, 116, 139, 0.2);
}

.status-running {
    color: #38bdf8;
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.4);
    animation: pulseGlow 1.4s ease-in-out infinite;
}

.status-done {
    color: #34d399;
    background: rgba(52, 211, 153, 0.14);
    border: 1px solid rgba(52, 211, 153, 0.35);
}

.status-error {
    color: #f87171;
    background: rgba(248, 113, 113, 0.14);
    border: 1px solid rgba(248, 113, 113, 0.35);
}

@keyframes pulseGlow {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.55; }
}

/* Results Section */
.results-header {
    margin-top: 2.2rem;
    padding-top: 1.8rem;
    border-top: 1px solid rgba(148, 163, 184, 0.14);
    margin-bottom: 0.8rem;
}

.results-eyebrow {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: #38bdf8;
    margin-bottom: 0.25rem;
}

.results-topic {
    font-size: 1.45rem;
    font-weight: 700;
    color: #f8fafc;
    margin: 0;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.4rem;
    border-bottom: 1px solid rgba(148, 163, 184, 0.16);
}

.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: #94a3b8 !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    padding: 0.65rem 1.05rem !important;
    border-radius: 8px 8px 0 0 !important;
}

.stTabs [aria-selected="true"] {
    color: #38bdf8 !important;
    border-bottom: 2px solid #38bdf8 !important;
}

/* Output Card */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(15, 23, 42, 0.72) !important;
    border: 1px solid rgba(148, 163, 184, 0.14) !important;
    border-radius: 14px !important;
    padding: 0.6rem 0.9rem !important;
}

/* Download Button */
div[data-testid="stDownloadButton"] > button {
    background: rgba(56, 189, 248, 0.12) !important;
    color: #7dd3fc !important;
    border: 1px solid rgba(56, 189, 248, 0.35) !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}

div[data-testid="stDownloadButton"] > button:hover {
    background: rgba(56, 189, 248, 0.22) !important;
    color: #e0f2fe !important;
}
</style>
""",
    unsafe_allow_html=True,
)

# --- Constants ---
PIPELINE_STEPS = [
    (1, "01", "Search Agent", "Gathers recent web information"),
    (2, "02", "Reader Agent", "Scrapes & extracts deep content"),
    (3, "03", "Writer Chain", "Drafts the full research report"),
    (4, "04", "Critic Chain", "Reviews & scores the report"),
]

EXAMPLE_TOPICS = [
    "Future of LLM in Tech Industry",
    "Latest AI Agents in 2026",
    "Roadmap for AGI development in next 5 years",
]

# --- Session State Defaults ---
if "topic_input" not in st.session_state:
    st.session_state["topic_input"] = ""
if "step_statuses" not in st.session_state:
    st.session_state["step_statuses"] = {1: "waiting", 2: "waiting", 3: "waiting", 4: "waiting"}


def set_example_topic(text: str):
    st.session_state["topic_input"] = text


def render_pipeline_cards(container, statuses: dict):
    cards_html = ['<div class="pipeline-title">Pipeline</div>']
    for step_id, num, name, desc in PIPELINE_STEPS:
        status = statuses.get(step_id, "waiting")
        label = status.upper()
        cards_html.append(
            f'<div class="pipeline-card {status}">'
            f'<div class="pipeline-card-left">'
            f'<div class="pipeline-step-row">'
            f'<span class="pipeline-num">{num}</span>'
            f'<span class="pipeline-name">{name}</span>'
            f'</div>'
            f'<div class="pipeline-desc">{desc}</div>'
            f'</div>'
            f'<span class="status-pill status-{status}">{label}</span>'
            f'</div>'
        )
    container.markdown("\n".join(cards_html), unsafe_allow_html=True)


# --- Hero Header ---
st.markdown(
    """
<div class="hero-wrap">
<div class="hero-badge">MULTI-AGENT AI SYSTEM</div>
<h1 class="hero-title">ResearcherAgent</h1>
<p class="hero-subtitle">
Four specialized AI agents collaborate — searching, scraping, writing, and
critiquing — to deliver a polished research report on any topic.
</p>
</div>
""",
    unsafe_allow_html=True,
)

# --- Two-Column Main Layout ---
col_left, col_gap, col_right = st.columns([1.05, 0.12, 1.0])

with col_left:
    st.markdown('<div class="input-label">RESEARCH TOPIC</div>', unsafe_allow_html=True)
    topic = st.text_input(
        "Research Topic",
        key="topic_input",
        label_visibility="collapsed",
        placeholder="e.g. Roadmap for AGI development in next 5 years",
    )

    run_clicked = st.button(
        "⚡ Run Research Pipeline",
        type="primary",
        use_container_width=True,
    )

    st.markdown('<div class="try-label">TRY →</div>', unsafe_allow_html=True)
    for idx, example in enumerate(EXAMPLE_TOPICS):
        st.button(
            example,
            key=f"example_{idx}",
            on_click=set_example_topic,
            args=(example,),
        )

with col_right:
    pipeline_placeholder = st.empty()
    render_pipeline_cards(pipeline_placeholder, st.session_state["step_statuses"])

# --- Run Pipeline with Live Card Updates ---
if run_clicked:
    cleaned_topic = topic.strip()
    if not cleaned_topic:
        st.warning("Please enter a research topic first.")
    else:
        statuses = {1: "waiting", 2: "waiting", 3: "waiting", 4: "waiting"}
        st.session_state["step_statuses"] = statuses
        render_pipeline_cards(pipeline_placeholder, statuses)

        current_step = {"id": 1}

        def on_step(step: int, status: str):
            current_step["id"] = step
            statuses[step] = status
            st.session_state["step_statuses"] = dict(statuses)
            render_pipeline_cards(pipeline_placeholder, statuses)

        try:
            result = research_pipeline(cleaned_topic, on_step=on_step)
            st.session_state["last_topic"] = cleaned_topic
            st.session_state["last_result"] = result
            st.session_state["step_statuses"] = {1: "done", 2: "done", 3: "done", 4: "done"}
            render_pipeline_cards(pipeline_placeholder, st.session_state["step_statuses"])
        except Exception as e:
            statuses[current_step["id"]] = "error"
            st.session_state["step_statuses"] = dict(statuses)
            render_pipeline_cards(pipeline_placeholder, statuses)
            st.error(f"Pipeline stopped at step 0{current_step['id']}: {e}")

# --- Results Section ---
if "last_result" in st.session_state:
    state = st.session_state["last_result"]
    last_topic = st.session_state.get("last_topic", "Research")
    safe_topic_html = html.escape(last_topic)

    st.markdown(
        f'<div class="results-header">'
        f'<div class="results-eyebrow">COMPLETED REPORT</div>'
        f'<h2 class="results-topic">{safe_topic_html}</h2>'
        f'</div>',
        unsafe_allow_html=True,
    )

    tab_report, tab_critic, tab_search, tab_scraped = st.tabs([
        "📄 Final Report",
        "🧐 Critic Feedback",
        "🌐 Search Results",
        "📰 Scraped Content",
    ])

    with tab_report:
        with st.container(border=True):
            report = state.get("report", "No report generated.")
            st.markdown(report)
        safe_filename = "".join(
            c if c.isalnum() or c in ("-", "_") else "_" for c in last_topic.lower()
        ).strip("_")
        st.download_button(
            label="⬇️ Download Report (.md)",
            data=report,
            file_name=f"{safe_filename or 'research'}_report.md",
            mime="text/markdown",
        )

    with tab_critic:
        with st.container(border=True):
            st.markdown(state.get("feedback", "No critic feedback generated."))

    with tab_search:
        with st.container(border=True):
            st.markdown(state.get("search_results", "No search results available."))

    with tab_scraped:
        with st.container(border=True):
            st.markdown(state.get("scraped_content", "No scraped content available."))
