import streamlit as st
import os
from agents.planner import planner_agent
from agents.researcher import researcher_agent
from agents.summarizer import summarizer_agent
from agents.critic import critic_agent
from agents.writer import writer_agent
from agents.logger import agent_log, clear_log

st.set_page_config(
    page_title="Multi-Agent Research Orchestrator",
    page_icon="🔬",
    layout="wide"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    * { font-family: 'Inter', sans-serif; }

    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #0d1117 0%, #0f1923 50%, #0d1117 100%);
        color: #e0e0e0;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1117 0%, #161b22 100%);
        border-right: 1px solid #21262d;
    }

    /* Pipeline step in sidebar */
    .pipeline-step {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 8px 12px;
        border-radius: 8px;
        margin-bottom: 6px;
        background: #161b22;
        border: 1px solid #21262d;
        font-size: 13px;
        color: #c9d1d9;
    }

    /* Cards */
    .card {
        background: linear-gradient(135deg, #161b22 0%, #1c2128 100%);
        border: 1px solid #21262d;
        border-left: 3px solid #1f6feb;
        border-radius: 12px;
        padding: 20px 24px;
        margin-bottom: 16px;
        box-shadow: 0 4px 24px rgba(0,0,0,0.4);
        transition: box-shadow 0.2s ease;
    }
    .card:hover { box-shadow: 0 6px 32px rgba(31,111,235,0.15); }

    /* Card accent colors per step */
    .card-planner   { border-left-color: #1f6feb; }
    .card-researcher{ border-left-color: #a371f7; }
    .card-summarizer{ border-left-color: #3fb950; }
    .card-critic    { border-left-color: #d29922; }
    .card-writer    { border-left-color: #f78166; }

    /* Agent step badge */
    .step-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        font-size: 11px;
        font-weight: 700;
        padding: 3px 12px;
        border-radius: 20px;
        margin-bottom: 10px;
        letter-spacing: 0.8px;
        text-transform: uppercase;
    }
    .badge-planner    { background: rgba(31,111,235,0.15); color: #58a6ff; border: 1px solid rgba(31,111,235,0.3); }
    .badge-researcher { background: rgba(163,113,247,0.15); color: #d2a8ff; border: 1px solid rgba(163,113,247,0.3); }
    .badge-summarizer { background: rgba(63,185,80,0.15);  color: #3fb950; border: 1px solid rgba(63,185,80,0.3); }
    .badge-critic     { background: rgba(210,153,34,0.15);  color: #d29922; border: 1px solid rgba(210,153,34,0.3); }
    .badge-writer     { background: rgba(247,129,102,0.15); color: #f78166; border: 1px solid rgba(247,129,102,0.3); }

    /* Verdict pills */
    .verdict-approved {
        background: rgba(63,185,80,0.1);
        color: #3fb950;
        border: 1px solid rgba(63,185,80,0.4);
        padding: 5px 16px;
        border-radius: 20px;
        font-weight: 600;
        display: inline-block;
        margin-bottom: 10px;
        font-size: 13px;
    }
    .verdict-revision {
        background: rgba(210,153,34,0.1);
        color: #d29922;
        border: 1px solid rgba(210,153,34,0.4);
        padding: 5px 16px;
        border-radius: 20px;
        font-weight: 600;
        display: inline-block;
        margin-bottom: 10px;
        font-size: 13px;
    }

    /* Final report glass card */
    .report-card {
        background: linear-gradient(135deg, rgba(31,111,235,0.05) 0%, rgba(163,113,247,0.05) 100%);
        border: 1px solid rgba(31,111,235,0.3);
        border-radius: 16px;
        padding: 28px 32px;
        margin-bottom: 20px;
        box-shadow: 0 0 40px rgba(31,111,235,0.08), 0 4px 24px rgba(0,0,0,0.4);
    }

    /* Metric cards */
    [data-testid="metric-container"] {
        background: linear-gradient(135deg, #161b22 0%, #1c2128 100%);
        border: 1px solid #21262d;
        border-radius: 10px;
        padding: 14px;
        box-shadow: 0 2px 12px rgba(0,0,0,0.3);
    }
    [data-testid="metric-container"]:hover { border-color: #1f6feb; }

    /* Run button */
    .stButton > button {
        background: linear-gradient(135deg, #1f6feb 0%, #388bfd 100%);
        color: white;
        border: none;
        border-radius: 10px;
        font-weight: 700;
        font-size: 15px;
        padding: 12px 24px;
        width: 100%;
        letter-spacing: 0.3px;
        box-shadow: 0 4px 16px rgba(31,111,235,0.35);
        transition: all 0.2s ease;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #388bfd 0%, #58a6ff 100%);
        box-shadow: 0 6px 20px rgba(31,111,235,0.5);
        transform: translateY(-1px);
    }

    /* Download button */
    .stDownloadButton > button {
        background: linear-gradient(135deg, #238636 0%, #2ea043 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
        font-size: 14px !important;
        box-shadow: 0 4px 16px rgba(35,134,54,0.35) !important;
    }
    .stDownloadButton > button:hover {
        background: linear-gradient(135deg, #2ea043 0%, #3fb950 100%) !important;
        box-shadow: 0 6px 20px rgba(35,134,54,0.5) !important;
        transform: translateY(-1px);
    }

    /* Text input */
    .stTextInput > div > div > input {
        background: #161b22 !important;
        border: 1px solid #30363d !important;
        border-radius: 10px !important;
        color: #e0e0e0 !important;
        font-size: 15px !important;
        padding: 12px 16px !important;
    }
    .stTextInput > div > div > input:focus {
        border-color: #1f6feb !important;
        box-shadow: 0 0 0 3px rgba(31,111,235,0.15) !important;
    }

    /* Selectbox */
    .stSelectbox > div > div {
        background: #161b22 !important;
        border: 1px solid #30363d !important;
        border-radius: 8px !important;
        color: #e0e0e0 !important;
    }

    /* Expander */
    .streamlit-expanderHeader {
        background: #1c2128 !important;
        border-radius: 8px !important;
        color: #c9d1d9 !important;
    }

    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] { background: #161b22; border-radius: 8px; padding: 4px; }
    .stTabs [data-baseweb="tab"] { color: #8b949e; border-radius: 6px; }
    .stTabs [aria-selected="true"] {
        color: #e0e0e0 !important;
        background: #21262d !important;
        border-bottom: 2px solid #1f6feb !important;
    }

    /* Divider */
    hr { border-color: #21262d; margin: 1.5rem 0; }

    /* Scrollbar */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: #0d1117; }
    ::-webkit-scrollbar-thumb { background: #30363d; border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: #1f6feb; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    st.divider()

    language = st.selectbox(
        "Report Language",
        ["English", "Arabic", "Hindi", "French", "Spanish",
         "German", "Portuguese", "Chinese", "Japanese", "Turkish"],
        index=0
    )

    st.divider()
    st.markdown("## 🤖 Pipeline")
    st.markdown("""
    <div class='pipeline-step'>🗺️ <span><b>Planner</b> — breaks topic into subtasks</span></div>
    <div class='pipeline-step'>🔍 <span><b>Researcher</b> — searches the web</span></div>
    <div class='pipeline-step'>📝 <span><b>Summarizer</b> — extracts key findings</span></div>
    <div class='pipeline-step'>🛡️ <span><b>Critic</b> — reviews for quality</span></div>
    <div class='pipeline-step'>✍️ <span><b>Writer</b> — writes the final report</span></div>
    """, unsafe_allow_html=True)

    st.divider()
    show_log = st.toggle("Show Agent Log", value=True)

# ── Header ────────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center; padding: 2rem 0 1rem 0;'>
    <h1 style='font-size:2.4rem; font-weight:800; color:#e0e0e0;'>
        🔬 Multi-Agent Research Orchestrator
    </h1>
    <p style='color:#8b949e; font-size:1rem;'>
        Powered by LLM agents — Plan · Research · Summarize · Critique · Write
    </p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ── Input ─────────────────────────────────────────────────────
col1, col2, col3 = st.columns([1, 4, 1])
with col2:
    query = st.text_input(
        "",
        placeholder="🔎  Enter a research topic, e.g. 'How does quantum computing work?'",
        label_visibility="collapsed"
    )
    run = st.button("🚀 Run Research Pipeline", use_container_width=True)

st.divider()

# ── Pipeline ──────────────────────────────────────────────────
if run:
    if not query.strip():
        st.warning("Please enter a research topic.")
        st.stop()

    clear_log()

    left, right = st.columns([3, 2]) if show_log else (st.container(), None)

    with left:

        # Step 1
        with st.status("🗺️  Step 1 — Planning subtasks...", expanded=False) as s:
            plan = planner_agent(query, language)
            s.update(label="✅  Step 1 — Plan ready", state="complete")

        st.markdown('<div class="card card-planner"><span class="step-badge badge-planner">🗺️ STEP 1 · PLANNER</span>', unsafe_allow_html=True)
        with st.expander("Research Plan", expanded=True):
            st.write(plan)
        st.markdown('</div>', unsafe_allow_html=True)

        # Step 2
        with st.status("🔍  Step 2 — Searching the web...", expanded=False) as s:
            research = researcher_agent(query)
            s.update(label="✅  Step 2 — Research complete", state="complete")

        st.markdown('<div class="card card-researcher"><span class="step-badge badge-researcher">🔍 STEP 2 · RESEARCHER</span>', unsafe_allow_html=True)
        with st.expander("Web Research Results"):
            st.write(research)
        st.markdown('</div>', unsafe_allow_html=True)

        # Step 3
        with st.status("📝  Step 3 — Summarizing findings...", expanded=False) as s:
            summary = summarizer_agent(research)
            s.update(label="✅  Step 3 — Summary ready", state="complete")

        st.markdown('<div class="card card-summarizer"><span class="step-badge badge-summarizer">📝 STEP 3 · SUMMARIZER</span>', unsafe_allow_html=True)
        with st.expander("Key Summary"):
            st.write(summary)
        st.markdown('</div>', unsafe_allow_html=True)

        # Step 4
        with st.status("🛡️  Step 4 — Running critic review...", expanded=False) as s:
            critique = critic_agent(summary)
            s.update(label="✅  Step 4 — Critic done", state="complete")

        st.markdown('<div class="card card-critic"><span class="step-badge badge-critic">🛡️ STEP 4 · CRITIC</span>', unsafe_allow_html=True)
        if "APPROVED" in critique:
            st.markdown('<span class="verdict-approved">✅ VERDICT: APPROVED</span>', unsafe_allow_html=True)
        else:
            st.markdown('<span class="verdict-revision">⚠️ VERDICT: NEEDS REVISION</span>', unsafe_allow_html=True)
        with st.expander("Critic Review"):
            st.write(critique)
        st.markdown('</div>', unsafe_allow_html=True)

        # Step 5
        with st.status(f"✍️  Step 5 — Writing report in {language}...", expanded=False) as s:
            report = writer_agent(summary, critique, language)
            s.update(label=f"✅  Step 5 — Report ready in {language}!", state="complete")

        st.markdown('<div class="report-card"><span class="step-badge badge-writer">✍️ STEP 5 · WRITER</span>', unsafe_allow_html=True)
        st.markdown(f"### 📄 Final Report — {language}")
        st.write(report)
        st.markdown('</div>', unsafe_allow_html=True)

        # Download
        os.makedirs("outputs", exist_ok=True)
        full_output = (
            f"QUERY: {query}\nLANGUAGE: {language}\n\n"
            f"PLAN:\n{plan}\n\n"
            f"RESEARCH:\n{research}\n\n"
            f"SUMMARY:\n{summary}\n\n"
            f"CRITIQUE:\n{critique}\n\n"
            f"FINAL REPORT:\n{report}"
        )
        with open("outputs/report.txt", "w", encoding="utf-8") as f:
            f.write(full_output)

        st.download_button(
            "⬇️  Download Full Report",
            full_output,
            file_name=f"research_report_{language.lower()}.txt",
            use_container_width=True
        )

    # ── Agent Log ─────────────────────────────────────────────
    if show_log and right:
        with right:
            st.markdown("### 🧠 Agent Transparency Log")
            st.caption("Live view of every agent's reasoning and timing")

            total_time = sum(a["time"] for a in agent_log)
            m1, m2, m3 = st.columns(3)
            m1.metric("Agents Run", len(agent_log))
            m2.metric("Total Time", f"{total_time}s")
            m3.metric("Language", language)

            st.divider()

            icons = {"Planner": "🗺️", "Researcher": "🔍", "Summarizer": "📝", "Critic": "🛡️", "Writer": "✍️"}

            for entry in agent_log:
                icon = icons.get(entry["agent"], "🤖")
                with st.expander(f"{icon} {entry['agent']} Agent — ⏱ {entry['time']}s"):
                    tab1, tab2 = st.tabs(["Input", "Output"])
                    with tab1:
                        st.code(entry["input"], language=None)
                    with tab2:
                        st.code(entry["output"], language=None)

            st.divider()
            st.caption("⏱ Time per agent (seconds)")
            st.bar_chart({e["agent"]: e["time"] for e in agent_log})
+