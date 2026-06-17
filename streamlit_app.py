import os
import re
import streamlit as st
from datetime import datetime
from fpdf import FPDF
from langchain_core.messages import HumanMessage
from main import get_app

st.set_page_config(
    page_title="AI Travel Booking",
    page_icon="✈️",
    layout="wide"
)

# Initialize the app lazily to prevent module-level crash
@st.cache_resource
def load_langgraph_app():
    return get_app()

app = load_langgraph_app()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

html, body, .stApp {
    font-family: 'Outfit', sans-serif;
    background-color: #05020a; /* Deepest black-purple */
}

/* ── Hero ── */
.hero-wrapper {
    position: relative;
    border-radius: 24px;
    overflow: hidden;
    margin-bottom: 2rem;
    height: 300px;
    background-image: linear-gradient(rgba(5, 2, 10, 0.4), rgba(5, 2, 10, 0.8)), url('https://images.unsplash.com/photo-1436491865332-7a61a109cc05?w=1600&q=80');
    background-size: cover;
    background-position: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 2rem;
    border: 1px solid rgba(157, 78, 221, 0.2);
    box-shadow: 0 10px 30px rgba(0,0,0,0.5);
}
.hero-badge {
    background: rgba(157, 78, 221, 0.2);
    border: 1px solid rgba(157, 78, 221, 0.4);
    color: #e0aaff;
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    padding: 0.4rem 1.2rem;
    border-radius: 30px;
    margin-bottom: 1rem;
    backdrop-filter: blur(5px);
}
.hero-title {
    font-size: 3rem;
    font-weight: 700;
    color: #ffffff;
    margin: 0 0 0.8rem;
    line-height: 1.1;
    text-shadow: 0 2px 10px rgba(0,0,0,0.5);
}
.hero-sub {
    color: #d0b3f5;
    font-size: 1.1rem;
    max-width: 600px;
    font-weight: 300;
}

/* ── Inputs & Labels ── */
.input-label {
    color: #c77dff;
    font-size: 0.85rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}

/* ── Generate Button (Targeted) ── */
.generate-btn-wrapper div[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #7b2cbf 0%, #5a189a 50%, #3c096c 100%) !important;
    color: #ffffff !important;
    border: 1px solid #9d4edd !important;
    border-radius: 16px !important;
    padding: 1rem 2.5rem !important;
    font-size: 1.15rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.05em !important;
    width: 100% !important;
    box-shadow: 0 0 20px rgba(123, 44, 191, 0.4), 0 4px 15px rgba(0,0,0,0.5) !important;
    transition: all 0.3s ease !important;
}
.generate-btn-wrapper div[data-testid="stButton"] > button:hover {
    box-shadow: 0 0 35px rgba(157, 78, 221, 0.6), 0 6px 20px rgba(0,0,0,0.6) !important;
    transform: translateY(-2px) !important;
    background: linear-gradient(135deg, #9d4edd 0%, #7b2cbf 50%, #5a189a 100%) !important;
}

/* ── Normal Buttons (Quick Destinations) ── */
.quick-btn-wrapper div[data-testid="stButton"] > button {
    background: #0d0617 !important;
    color: #d0b3f5 !important;
    border: 1px solid #3c096c !important;
    border-radius: 20px !important;
    padding: 0.4rem 1rem !important;
    font-size: 0.85rem !important;
    transition: all 0.2s !important;
}
.quick-btn-wrapper div[data-testid="stButton"] > button:hover {
    background: #240a40 !important;
    border-color: #9d4edd !important;
    color: #ffffff !important;
}

/* ── Agent status cards ── */
[data-testid="stStatusWidget"] {
    background: #0e071c !important;
    border: 1px solid #271442 !important;
    border-radius: 12px !important;
}
[data-testid="stStatusWidget"] > div:first-child {
    background: #0e071c !important;
    border-radius: 12px 12px 0 0 !important;
}
[data-testid="stStatusWidget"] details,
[data-testid="stStatusWidget"] details > div,
[data-testid="stStatusWidget"] [data-testid="stVerticalBlock"] {
    background: #080312 !important;
    color: #e2ccff !important;
    padding: 0.25rem 0.5rem !important;
}
[data-testid="stStatusWidget"] * { color: #e2ccff !important; }
[data-testid="stStatusWidget"] a { color: #c77dff !important; }
[data-testid="stStatusWidget"] hr { border-color: #271442 !important; }

/* ── Section headers ── */
.sec-head {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    margin: 2rem 0 1rem;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid #231238;
}
.sec-head span { font-size: 1.25rem; font-weight: 600; color: #eeddff; }

/* ── Metric bar ── */
.metric-row {
    display: flex;
    gap: 1rem;
    margin: 1.5rem 0;
}
.metric-box {
    flex: 1;
    background: #0d0617;
    border: 1px solid #231238;
    border-radius: 16px;
    padding: 1.2rem;
    text-align: center;
}
.metric-val { font-size: 2rem; font-weight: 700; color: #c77dff; }
.metric-lbl { font-size: 0.8rem; color: #9d4edd; margin-top: 0.2rem; text-transform: uppercase; letter-spacing: 0.1em; }

/* ── Final plan Output ── */
.final-plan-container {
    background: linear-gradient(160deg, #0b0417 0%, #05020a 100%);
    border: 1px solid #2a144c;
    border-top: 4px solid #9d4edd;
    border-radius: 16px;
    padding: 2rem;
    box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    margin-bottom: 2rem;
}
/* Style markdown elements inside the container */
.final-plan-container h1, .final-plan-container h2, .final-plan-container h3 {
    color: #eeddff !important;
    margin-top: 1.5rem;
    margin-bottom: 1rem;
}
.final-plan-container p, .final-plan-container li {
    color: #d0b3f5 !important;
    line-height: 1.7;
    font-size: 1.05rem;
}
.final-plan-container strong {
    color: #ffffff !important;
}

/* ── Save bar ── */
.save-bar {
    background: #0d0617;
    border: 1px solid #231238;
    border-radius: 12px;
    padding: 1rem;
    color: #a482cc;
    font-size: 0.9rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: #080412 !important;
    border-right: 1px solid #160a26 !important;
}
.sidebar-chip {
    background: #100621;
    border: 1px solid #200f38;
    border-radius: 8px;
    padding: 0.5rem 0.8rem;
    margin-bottom: 0.5rem;
    font-size: 0.85rem;
    color: #b08be8;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.sidebar-title { color: #eeddff; font-size: 1.05rem; font-weight: 600; margin: 1.5rem 0 0.8rem; text-transform: uppercase; letter-spacing: 0.05em; }

/* Hide branding */
#MainMenu, footer, header { visibility: hidden; }

/* Textarea */
.stTextArea textarea {
    background: #080312 !important;
    border: 1px solid #231238 !important;
    border-radius: 12px !important;
    color: #f4ecff !important;
    font-size: 1.05rem !important;
    padding: 1rem !important;
    resize: none !important;
}
.stTextArea textarea:focus {
    border-color: #9d4edd !important;
    box-shadow: 0 0 0 2px rgba(157, 78, 221, 0.2) !important;
}
.stTextArea textarea::placeholder { color: #4e3570 !important; }

/* Text input (sidebar User ID field) */
input[type="text"], .stTextInput input {
    background: #100621 !important;
    border: 1px solid #200f38 !important;
    border-radius: 8px !important;
    color: #eeddff !important;
}
input[type="text"]:focus, .stTextInput input:focus {
    border-color: #9d4edd !important;
}

/* Download button */
div[data-testid="stDownloadButton"] > button {
    background: #1e0b3b !important;
    color: #f4ecff !important;
    border: 1px solid #361466 !important;
    border-radius: 12px !important;
    padding: 0.8rem !important;
    font-weight: 600 !important;
}
div[data-testid="stDownloadButton"] > button:hover {
    border-color: #9d4edd !important;
    background: #2a144c !important;
    color: #ffffff !important;
}
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("<div class='sidebar-title'>🌍 AI Travel Planner</div>", unsafe_allow_html=True)
    
    thread_id = st.text_input("👤 User ID", value="aarohi_user",
                              help="Your session ID — keeps travel history across queries")

    st.markdown("<div class='sidebar-title'>Powered by</div>", unsafe_allow_html=True)
    for tech in ["🔗 LangGraph", "🧠 Groq · LLaMA 3.3", "🐘 PostgreSQL", "🔍 Tavily Search", "✈️ AviationStack"]:
        st.markdown(f"<div class='sidebar-chip'>{tech}</div>", unsafe_allow_html=True)

    st.markdown("<div class='sidebar-title'>Agent Pipeline</div>", unsafe_allow_html=True)
    for step in ["① Flight Agent", "② Hotel Agent", "③ Itinerary Agent", "④ Final Agent"]:
        st.markdown(f"<div class='sidebar-chip'>{step}</div>", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrapper">
    <div class="hero-badge">✦ Multi-Agent AI System</div>
    <div class="hero-title">✈️ AI Travel Booking</div>
    <div class="hero-sub">Four specialized agents work together — searching flights, hotels, building an itinerary, and delivering your perfect trip plan.</div>
</div>
""", unsafe_allow_html=True)

# ── Destination image strip ───────────────────────────────────────────────────
DESTINATIONS = [
    ("🇯🇵 Tokyo",     "https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?w=400&q=80"),
    ("🇫🇷 Paris",     "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?w=400&q=80"),
    ("🇹🇭 Bangkok",   "https://images.unsplash.com/photo-1508009603885-50cf7c579365?w=400&q=80"),
    ("🇮🇹 Rome",      "https://images.unsplash.com/photo-1552832230-c0197dd311b5?w=400&q=80"),
    ("🇦🇪 Dubai",     "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=400&q=80"),
]

cols = st.columns(5)
for col, (name, img_url) in zip(cols, DESTINATIONS):
    with col:
        st.markdown(f"""
        <div style="border-radius:16px;overflow:hidden;position:relative;height:120px;cursor:pointer;box-shadow:0 4px 15px rgba(0,0,0,0.4);border:1px solid rgba(157,78,221,0.2);">
            <img src="{img_url}" style="width:100%;height:100%;object-fit:cover;filter:brightness(0.6);" />
            <div style="position:absolute;bottom:10px;left:0;right:0;text-align:center;
                        color:#fff;font-size:0.9rem;font-weight:700;letter-spacing:0.05em;text-shadow:0 2px 4px rgba(0,0,0,0.8);">{name}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# ── Input ─────────────────────────────────────────────────────────────────────
st.markdown("<div class='input-label'>🗺️ Describe your trip</div>", unsafe_allow_html=True)

QUICK = ["7-day Japan under ₹2L", "Paris trip for 5 days", "Dubai weekend trip", "Bali backpacking 10 days"]
qcols = st.columns(len(QUICK))
quick_fill = ""

st.markdown('<div class="quick-btn-wrapper">', unsafe_allow_html=True)
for qc, label in zip(qcols, QUICK):
    with qc:
        if st.button(label, key=f"q_{label}", use_container_width=True):
            quick_fill = label
st.markdown('</div>', unsafe_allow_html=True)

user_query = st.text_area(
    "",
    value=quick_fill,
    placeholder="e.g. Plan a complete 7-day Japan trip including flights, hotels and sightseeing under ₹2 lakhs",
    height=120,
    label_visibility="collapsed",
)

st.markdown('<div class="generate-btn-wrapper">', unsafe_allow_html=True)
generate = st.button("🚀  Generate My Travel Plan", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── Agent pipeline ────────────────────────────────────────────────────────────
AGENT_META = {
    "flight_agent":    ("✈️", "Flight Agent"),
    "hotel_agent":     ("🏨", "Hotel Agent"),
    "itinerary_agent": ("🗓️", "Itinerary Agent"),
    "final_agent":     ("🧠", "Final Agent"),
}

if generate:
    if not user_query.strip():
        st.warning("Please describe your trip first.")
    else:
        config = {"configurable": {"thread_id": thread_id}}
        collected = {"flight_results": "", "hotel_results": "",
                     "itinerary": "", "final_response": "", "llm_calls": 0}

        st.markdown("---")
        st.markdown("<div class='sec-head'><span>🤖 Agent Pipeline — Live</span></div>",
                    unsafe_allow_html=True)

        for chunk in app.stream(
            {
                "messages": [HumanMessage(content=user_query)],
                "user_query": user_query,
                "flight_results": "",
                "hotel_results": "",
                "itinerary": "",
                "llm_calls": 0,
            },
            config=config,
            stream_mode="updates",
        ):
            for node_name, state_update in chunk.items():
                icon, label = AGENT_META.get(node_name, ("🔧", node_name))

                with st.status(f"{icon}  {label}", state="complete", expanded=True):
                    if node_name == "flight_agent":
                        text = state_update.get("flight_results", "")
                        collected["flight_results"] = text
                        st.markdown(text or "_No flight data returned._")

                    elif node_name == "hotel_agent":
                        text = state_update.get("hotel_results", "")
                        collected["hotel_results"] = text
                        st.markdown(text or "_No hotel data returned._")

                    elif node_name == "itinerary_agent":
                        text = state_update.get("itinerary", "")
                        collected["itinerary"] = text
                        st.markdown(text or "_No itinerary generated._")

                    elif node_name == "final_agent":
                        msgs = state_update.get("messages", [])
                        if msgs:
                            last_msg = msgs[-1]
                            text = last_msg.content if isinstance(last_msg.content, str) else str(last_msg.content)
                        else:
                            text = ""
                        collected["final_response"] = text
                        st.markdown(text or "_No final response._")

                    collected["llm_calls"] = state_update.get("llm_calls", collected["llm_calls"])

        # Metrics
        st.markdown(f"""
        <div class="metric-row">
            <div class="metric-box"><div class="metric-val">4</div><div class="metric-lbl">Agents Run</div></div>
            <div class="metric-box"><div class="metric-val">{collected['llm_calls']}</div><div class="metric-lbl">LLM Calls</div></div>
            <div class="metric-box"><div class="metric-val">✅</div><div class="metric-lbl">Status</div></div>
        </div>
        """, unsafe_allow_html=True)

        # Final plan card
        if collected["final_response"]:
            st.markdown("<div class='sec-head'><span>🧠 Final Travel Plan</span></div>",
                        unsafe_allow_html=True)
            
            # Using a native container wrapper so markdown renders perfectly
            st.markdown('<div class="final-plan-container">', unsafe_allow_html=True)
            st.markdown(collected['final_response'])
            st.markdown('</div>', unsafe_allow_html=True)

        # Save
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename_pdf = f"travel_plan_{timestamp}.pdf"
        save_dir = os.path.join(os.path.dirname(__file__), "travel_plans")
        os.makedirs(save_dir, exist_ok=True)

        # 1. Clean the text for PDF (remove emojis to prevent fpdf font errors)
        # fpdf2 default fonts don't support complex unicode/emojis easily
        clean_flight = re.sub(r'[^\x00-\x7F]+', '', collected['flight_results'] or 'N/A')
        clean_hotel = re.sub(r'[^\x00-\x7F]+', '', collected['hotel_results'] or 'N/A')
        clean_itin = re.sub(r'[^\x00-\x7F]+', '', collected['itinerary'] or 'N/A')
        clean_final = re.sub(r'[^\x00-\x7F]+', '', collected['final_response'] or 'N/A')
        
        pdf_text = f"""Travel Plan
Query: {user_query}
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
User ID: {thread_id}

--------------------------------------------------
FLIGHT INFORMATION
{clean_flight}

--------------------------------------------------
HOTEL INFORMATION
{clean_hotel}

--------------------------------------------------
ITINERARY
{clean_itin}

--------------------------------------------------
FINAL TRAVEL PLAN
{clean_final}

--------------------------------------------------
LLM Calls: {collected['llm_calls']}
"""
        
        # 2. Generate PDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Helvetica", size=11)
        pdf.multi_cell(0, 6, text=pdf_text)
        
        # 3. Save to disk & get bytes for download
        file_path = os.path.join(save_dir, filename_pdf)
        pdf.output(file_path)
        
        with open(file_path, "rb") as f:
            pdf_bytes = f.read()

        dl_col, info_col = st.columns([1, 3])
        with dl_col:
            st.download_button("⬇️ Download Plan (PDF)", data=pdf_bytes,
                               file_name=filename_pdf, mime="application/pdf",
                               use_container_width=True)
        with info_col:
            st.markdown(f"<div class='save-bar'>📁 Auto-saved to <code>travel_plans/{filename_pdf}</code></div>",
                        unsafe_allow_html=True)
