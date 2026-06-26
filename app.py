import streamlit as st
from PIL import Image
import tempfile, os, time
from graph import ocr_graph

# ─────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="OCR AI Workspace",
    page_icon="✨",
    layout="wide",
)

# ─────────────────────────────────────────────────────────────
# MODERN UI CSS
# ─────────────────────────────────────────────────────────────
# ─────────────────────────────────────────────────────────────
# COLORFUL MODERN OCR UI
# Replace ONLY your CSS block with this one
# ─────────────────────────────────────────────────────────────

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Outfit', sans-serif;
}

/* ---------------------------------------------------
BACKGROUND
--------------------------------------------------- */
.stApp {
    background:
        radial-gradient(circle at 10% 20%, rgba(255,0,128,0.18), transparent 25%),
        radial-gradient(circle at 90% 10%, rgba(0,200,255,0.18), transparent 25%),
        radial-gradient(circle at 50% 90%, rgba(140,82,255,0.18), transparent 30%),
        linear-gradient(135deg, #0f172a 0%, #111827 45%, #1e1b4b 100%);
    color: white;
}

/* Hide Streamlit branding */
#MainMenu, footer, header {
    visibility: hidden;
}

/* Main spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

/* ---------------------------------------------------
SIDEBAR
--------------------------------------------------- */
section[data-testid="stSidebar"] {
    background: rgba(15,23,42,0.75);
    backdrop-filter: blur(18px);
    border-right: 1px solid rgba(255,255,255,0.08);
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

/* ---------------------------------------------------
GLASS CARD
--------------------------------------------------- */
.glass {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.12);
    backdrop-filter: blur(18px);
    border-radius: 28px;
    padding: 26px;
    box-shadow:
        0 8px 40px rgba(0,0,0,0.25),
        inset 0 1px 0 rgba(255,255,255,0.08);
}

/* ---------------------------------------------------
HERO
--------------------------------------------------- */
.hero-title {
    font-size: 72px;
    line-height: 0.92;
    font-weight: 800;
    letter-spacing: -4px;
    margin-bottom: 12px;
}

.gradient-text {
    background: linear-gradient(
        90deg,
        #ff4ecd,
        #7c5cff,
        #00d4ff
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-sub {
    color: rgba(255,255,255,0.72);
    font-size: 18px;
    line-height: 1.7;
    max-width: 520px;
    margin-bottom: 28px;
}

/* ---------------------------------------------------
UPLOAD BOX
--------------------------------------------------- */
[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.05);
    border: 2px dashed rgba(255,255,255,0.15);
    border-radius: 24px;
    padding: 18px;
}

/* ---------------------------------------------------
INPUTS
--------------------------------------------------- */
.stTextInput input {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    color: white !important;
    border-radius: 16px !important;
    padding: 14px !important;
}

/* ---------------------------------------------------
BUTTON
--------------------------------------------------- */
.stButton > button {
    width: 100%;
    border: none;
    border-radius: 18px;
    padding: 15px;
    font-size: 16px;
    font-weight: 700;
    color: white;

    background: linear-gradient(
        135deg,
        #ff4ecd,
        #7c5cff,
        #00c2ff
    );

    transition: all 0.25s ease;

    box-shadow:
        0 10px 30px rgba(124,92,255,0.35);
}

.stButton > button:hover {
    transform: translateY(-3px) scale(1.01);

    box-shadow:
        0 16px 40px rgba(124,92,255,0.45);
}

/* ---------------------------------------------------
METRIC CARDS
--------------------------------------------------- */
.metric-card {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 22px;
    padding: 22px;
    text-align: center;
    backdrop-filter: blur(14px);
    transition: 0.3s ease;
}

.metric-card:hover {
    transform: translateY(-4px);
    background: rgba(255,255,255,0.09);
}

.metric-number {
    font-size: 34px;
    font-weight: 800;

    background: linear-gradient(
        90deg,
        #ff4ecd,
        #00d4ff
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.metric-label {
    margin-top: 4px;
    font-size: 13px;
    color: rgba(255,255,255,0.7);
}

/* ---------------------------------------------------
PIPELINE CARDS
--------------------------------------------------- */
.pipeline-card {
    position: relative;
    overflow: hidden;

    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.08);

    border-radius: 24px;
    padding: 22px;
    margin-bottom: 16px;

    backdrop-filter: blur(18px);

    transition: all 0.3s ease;
}

/* Glow effect */
.pipeline-card::before {
    content: "";

    position: absolute;
    top: 0;
    left: -100%;

    width: 100%;
    height: 100%;

    background: linear-gradient(
        90deg,
        transparent,
        rgba(255,255,255,0.08),
        transparent
    );

    transition: 0.8s;
}

.pipeline-card:hover::before {
    left: 100%;
}

/* ACTIVE */
.pipeline-active {
    border-color: rgba(255,255,255,0.2);

    box-shadow:
        0 0 30px rgba(124,92,255,0.3);

    background:
        linear-gradient(
            135deg,
            rgba(124,92,255,0.18),
            rgba(0,194,255,0.12)
        );
}

/* DONE */
.pipeline-done {
    border-color: rgba(34,197,94,0.3);

    background:
        linear-gradient(
            135deg,
            rgba(34,197,94,0.15),
            rgba(0,255,170,0.08)
        );
}

/* WAITING */
.pipeline-wait {
    opacity: 0.65;
}

/* ---------------------------------------------------
AGENT TEXT
--------------------------------------------------- */
.agent-title {
    font-size: 18px;
    font-weight: 700;
    color: white;
}

.agent-sub {
    font-size: 14px;
    color: rgba(255,255,255,0.7);
    margin-top: 8px;
}

/* ---------------------------------------------------
BADGES
--------------------------------------------------- */
.badge {
    float: right;
    padding: 7px 12px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.5px;
}

/* ACTIVE */
.badge-active {
    background: rgba(124,92,255,0.18);
    color: #d6c6ff;
}

/* DONE */
.badge-done {
    background: rgba(34,197,94,0.18);
    color: #9ff5b7;
}

/* WAIT */
.badge-wait {
    background: rgba(255,255,255,0.08);
    color: rgba(255,255,255,0.65);
}

/* ---------------------------------------------------
LOGS
--------------------------------------------------- */
.log-container {
    background: rgba(0,0,0,0.28);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 24px;
    padding: 22px;

    backdrop-filter: blur(16px);

    max-height: 300px;
    overflow-y: auto;
}

.log-line {
    padding: 10px 14px;
    margin-bottom: 10px;

    border-radius: 14px;

    background: rgba(255,255,255,0.04);

    font-family: monospace;
    font-size: 13px;

    color: rgba(255,255,255,0.82);
}

/* ---------------------------------------------------
HEADINGS
--------------------------------------------------- */
h1, h2, h3 {
    color: white !important;
    letter-spacing: -1px;
}

/* ---------------------------------------------------
DOWNLOAD BUTTON
--------------------------------------------------- */
.stDownloadButton > button {
    width: 100%;

    border-radius: 18px !important;
    border: none !important;

    background: linear-gradient(
        135deg,
        #00c2ff,
        #7c5cff
    ) !important;

    color: white !important;

    font-weight: 700 !important;
    padding: 15px !important;

    box-shadow:
        0 10px 30px rgba(0,194,255,0.28);
}

/* ---------------------------------------------------
SCROLLBAR
--------------------------------------------------- */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-thumb {
    background: rgba(255,255,255,0.12);
    border-radius: 999px;
}

::-webkit-scrollbar-track {
    background: transparent;
}

</style>
""", unsafe_allow_html=True)
# ─────────────────────────────────────────────────────────────
# AGENTS
# ─────────────────────────────────────────────────────────────
AGENTS = [
    ("Preprocessor", "Image enhancement & thresholding"),
    ("OCR", "Text extraction with EasyOCR"),
    ("Formatter", "Structure reconstruction"),
    ("DOCX Writer", "Generate Word document")
]

# ─────────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────────
def render_pipeline(active_index=0):

    for i, (title, subtitle) in enumerate(AGENTS):

        if i < active_index:
            cls = "pipeline-done"
            badge = '<span class="badge badge-done">DONE</span>'
        elif i == active_index:
            cls = "pipeline-active"
            badge = '<span class="badge badge-active">RUNNING</span>'
        else:
            cls = "pipeline-wait"
            badge = '<span class="badge badge-wait">WAITING</span>'

        st.markdown(f"""
        <div class="pipeline-card {cls}">
            {badge}
            <div class="agent-title">{title}</div>
            <div class="agent-sub">{subtitle}</div>
        </div>
        """, unsafe_allow_html=True)


def render_logs(logs):
    html = "".join(
        [f'<div class="log-line">› {x}</div>' for x in logs]
    )

    st.markdown(
        f'<div class="log-container">{html}</div>',
        unsafe_allow_html=True
    )

# ─────────────────────────────────────────────────────────────
# LAYOUT
# ─────────────────────────────────────────────────────────────
left, right = st.columns([1, 1.5])

# LEFT PANEL
with left:

    st.markdown("""
    <div class="hero-title">
        OCR <span class="gradient-text">AI Workspace</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="hero-sub">
        Multi-agent document intelligence powered by LangGraph.
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="glass">', unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Upload document image",
        type=["png", "jpg", "jpeg"]
    )

    output_filename = st.text_input(
        "Export filename",
        "output.docx"
    )

    run_btn = st.button("Run AI Pipeline")

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    m1, m2, m3 = st.columns(3)

    with m1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-number">4</div>
            <div class="metric-label">Agents</div>
        </div>
        """, unsafe_allow_html=True)

    with m2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-number">AI</div>
            <div class="metric-label">OCR Engine</div>
        </div>
        """, unsafe_allow_html=True)

    with m3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-number">DOCX</div>
            <div class="metric-label">Output</div>
        </div>
        """, unsafe_allow_html=True)

# RIGHT PANEL
with right:

    st.markdown("## Pipeline Activity")

    pipeline_placeholder = st.empty()

    st.markdown("### System Logs")
    log_placeholder = st.empty()

    result_placeholder = st.empty()

    with pipeline_placeholder.container():
        render_pipeline(-1)

# ─────────────────────────────────────────────────────────────
# PIPELINE EXECUTION
# ─────────────────────────────────────────────────────────────
if run_btn and uploaded_file:

    image = Image.open(uploaded_file)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
        image.save(tmp.name)
        temp_img_path = tmp.name

    save_path = os.path.join(tempfile.gettempdir(), output_filename)

    initial_state = {
        "image_path": temp_img_path,
        "output_path": save_path,
        "mode": "printed",
        "preprocessed_image": None,
        "page_width": None,
        "ocr_results": None,
        "paragraphs": None,
        "docx_saved": None,
        "agent_log": [],
        "error": None,
    }

    logs = []

    for idx, event in enumerate(ocr_graph.stream(initial_state)):

        for _, state in event.items():

            logs = state.get("agent_log", [])

            with pipeline_placeholder.container():
                render_pipeline(idx)

            with log_placeholder.container():
                render_logs(logs)

            time.sleep(0.5)

            final_state = state

    with result_placeholder.container():

        st.markdown("<br>", unsafe_allow_html=True)

        if final_state.get("docx_saved"):

            st.success("Pipeline completed successfully")

            with open(save_path, "rb") as f:
                st.download_button(
                    "Download DOCX",
                    data=f,
                    file_name=output_filename,
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    use_container_width=True,
                )

        else:
            st.error("Pipeline failed.")

# ─────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────
with st.sidebar:

    st.markdown("## System Architecture")

    st.markdown("""
    ### Workflow

    1. Image preprocessing  
    2. OCR extraction  
    3. Paragraph reconstruction  
    4. DOCX generation  

    ---

    ### Stack

    - Streamlit
    - LangGraph
    - EasyOCR
    - python-docx
    - PIL
    """)

    st.markdown("---")

    st.caption("OCR Multi-Agent System v2")