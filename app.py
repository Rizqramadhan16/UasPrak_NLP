import streamlit as st
import os
import time
from dotenv import load_dotenv
from graph.workflow import contract_graph
from utils.pdf_handler import save_uploaded_file, validate_pdf, clear_uploads
from utils.formatter import (
    format_single_result,
    format_comparison_result,
    format_answer
)
from utils.langsmith_logger import log_mode, get_project_url

# ── Load environment variables ────────────────────────────
load_dotenv()

# ── Page Config ───────────────────────────────────────────
st.set_page_config(
    page_title="ContractSense AI",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ────────────────────────────────────────────
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    * { font-family: 'Inter', sans-serif; }

    /* Background utama */
    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        min-height: 100vh;
    }

    /* Header utama */
    .main-header {
        background: linear-gradient(90deg, #667eea, #764ba2, #f64f59);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 700;
        text-align: center;
        padding: 1rem 0 0.2rem 0;
    }

    .sub-header {
        text-align: center;
        color: #a0aec0;
        font-size: 1rem;
        margin-bottom: 2rem;
    }

    /* Card container */
    .card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
    }

    /* Result card */
    .result-card {
        background: linear-gradient(135deg,
            rgba(102, 126, 234, 0.15),
            rgba(118, 75, 162, 0.15));
        border: 1px solid rgba(102, 126, 234, 0.3);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
    }

    /* Success card */
    .success-card {
        background: linear-gradient(135deg,
            rgba(56, 239, 125, 0.15),
            rgba(17, 153, 142, 0.15));
        border: 1px solid rgba(56, 239, 125, 0.3);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
    }

    /* Warning card */
    .warning-card {
        background: linear-gradient(135deg,
            rgba(246, 79, 89, 0.15),
            rgba(255, 154, 68, 0.15));
        border: 1px solid rgba(246, 79, 89, 0.3);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
    }

    /* Mode selector */
    .stRadio > div {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 1rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* Button styling */
    .stButton > button {
        background: linear-gradient(90deg, #667eea, #764ba2) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.6rem 2rem !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        width: 100% !important;
        transition: all 0.3s ease !important;
    }

    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4) !important;
    }

    /* File uploader */
    .stFileUploader {
        background: rgba(255, 255, 255, 0.03) !important;
        border: 2px dashed rgba(102, 126, 234, 0.4) !important;
        border-radius: 12px !important;
    }

    /* Sidebar */
    .css-1d391kg, [data-testid="stSidebar"] {
        background: rgba(15, 12, 41, 0.95) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.1) !important;
    }

    /* Text input */
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(102, 126, 234, 0.4) !important;
        border-radius: 10px !important;
        color: white !important;
    }

    /* Divider */
    hr {
        border-color: rgba(255, 255, 255, 0.1) !important;
    }

    /* Metric cards */
    .metric-box {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 1rem;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }

    .metric-value {
        font-size: 1.8rem;
        font-weight: 700;
        background: linear-gradient(90deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .metric-label {
        font-size: 0.8rem;
        color: #a0aec0;
        margin-top: 0.2rem;
    }

    /* Badge */
    .badge {
        display: inline-block;
        padding: 0.2rem 0.8rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        margin: 0.2rem;
    }

    .badge-blue {
        background: rgba(102, 126, 234, 0.2);
        border: 1px solid rgba(102, 126, 234, 0.5);
        color: #667eea;
    }

    .badge-green {
        background: rgba(56, 239, 125, 0.2);
        border: 1px solid rgba(56, 239, 125, 0.5);
        color: #38ef7d;
    }

    .badge-purple {
        background: rgba(118, 75, 162, 0.2);
        border: 1px solid rgba(118, 75, 162, 0.5);
        color: #764ba2;
    }

    /* Scrollbar */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: rgba(255,255,255,0.05); }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(#667eea, #764ba2);
        border-radius: 3px;
    }
    
        /* Label section header */
    h3, h2, h1 {
        color: white !important;
    }

    /* "Pilih Mode Analisis" */
    .stMarkdown h3 {
        color: white !important;
        text-shadow: 0 0 20px rgba(102, 126, 234, 0.5);
    }

    /* Radio button label teks */
    .stRadio label {
        color: white !important;
        font-weight: 500 !important;
    }

    /* Radio button option teks */
    .stRadio > div > label > div > p {
        color: white !important;
        font-size: 1rem !important;
    }

    /* Semua teks paragraf */
    p, span, div, label {
        color: #e2e8f0 !important;
    }

    /* File uploader teks */
    .stFileUploader label {
        color: white !important;
        font-weight: 600 !important;
    }

    .stFileUploader > div {
        color: #a0aec0 !important;
    }

    /* Text input label */
    .stTextInput label {
        color: white !important;
        font-weight: 500 !important;
    }

    /* Tab label */
    .stTabs [data-baseweb="tab"] {
        color: #a0aec0 !important;
        font-weight: 500 !important;
    }

    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        color: white !important;
        border-bottom: 2px solid #667eea !important;
    }

    /* Metric label & value di stats row */
    [data-testid="stMetricLabel"] {
        color: #a0aec0 !important;
    }

    [data-testid="stMetricValue"] {
        color: white !important;
    }

    /* Caption & small text */
    .stCaption, small {
        color: #a0aec0 !important;
    }

    /* Info/warning/success box teks */
    .stAlert p {
        color: white !important;
    }

    /* Sidebar teks */
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] div {
        color: #e2e8f0 !important;
    }

    /* Divider sidebar */
    [data-testid="stSidebar"] hr {
        border-color: rgba(255,255,255,0.15) !important;
    }

    /* Progress bar text */
    .stProgress > div > div {
        background: linear-gradient(90deg, #667eea, #764ba2) !important;
    }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1rem 0;'>
        <div style='font-size:2.5rem;'>⚖️</div>
        <div style='font-size:1.2rem; font-weight:700; color:white;'>ContractSense</div>
        <div style='font-size:0.75rem; color:#a0aec0;'>AI Contract Analyzer</div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # Tech Stack badges
    st.markdown("**🛠️ Powered By**")
    st.markdown("""
    <div>
        <span class='badge badge-blue'>🦜 LangChain</span>
        <span class='badge badge-green'>🔗 LangGraph</span>
        <span class='badge badge-purple'>🔍 LangSmith</span>
    </div>
    <div style='margin-top:0.3rem'>
        <span class='badge badge-blue'>🤖 Groq LLaMA</span>
        <span class='badge badge-green'>📊 FAISS</span>
        <span class='badge badge-purple'>🤗 HuggingFace</span>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # LangSmith monitoring
    st.markdown("**🔍 LangSmith Monitoring**")
    project_name = os.getenv("LANGCHAIN_PROJECT", "contractsense")
    tracing = os.getenv("LANGCHAIN_TRACING_V2", "false")

    col_s1, col_s2 = st.columns(2)
    with col_s1:
        st.markdown(f"""
        <div class='metric-box'>
            <div class='metric-value'>{'ON' if tracing == 'true' else 'OFF'}</div>
            <div class='metric-label'>Tracing</div>
        </div>
        """, unsafe_allow_html=True)
    with col_s2:
        st.markdown(f"""
        <div class='metric-box'>
            <div class='metric-value'>AI</div>
            <div class='metric-label'>Mode</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(f"📁 Project: `{project_name}`")
    st.link_button(
        "🚀 Buka Dashboard LangSmith",
        get_project_url(),
        use_container_width=True
    )

    st.divider()

    # Info
    st.markdown("""
    **📖 Cara Penggunaan**

    1. Pilih mode analisis
    2. Upload file PDF kontrak
    3. (Opsional) Tulis pertanyaan
    4. Klik tombol analisis
    5. Lihat hasil & cek LangSmith
    """)

    st.divider()
    st.markdown("""
    <div style='text-align:center; color:#a0aec0; font-size:0.75rem;'>
        ⚠️ Selalu konsultasikan dengan<br>ahli hukum untuk keputusan final.
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════
# MAIN HEADER
# ══════════════════════════════════════════════════════════
st.markdown("<div class='main-header'>⚖️ ContractSense AI</div>",
            unsafe_allow_html=True)
st.markdown("<div class='sub-header'>Analisis & Perbandingan Dokumen Kontrak Bisnis Berbasis AI</div>",
            unsafe_allow_html=True)

# Stats row
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
    <div class='metric-box'>
        <div class='metric-value'>RAG</div>
        <div class='metric-label'>Teknologi</div>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class='metric-box'>
        <div class='metric-value'>2</div>
        <div class='metric-label'>Mode Analisis</div>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class='metric-box'>
        <div class='metric-value'>70B</div>
        <div class='metric-label'>Parameter LLM</div>
    </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown("""
    <div class='metric-box'>
        <div class='metric-value'>PDF</div>
        <div class='metric-label'>Format Input</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()


# ══════════════════════════════════════════════════════════
# MODE SELECTION
# ══════════════════════════════════════════════════════════
st.markdown("### 📌 Pilih Mode Analisis")
mode = st.radio(
    label="Mode:",
    options=["📄 Analisis 1 Kontrak", "⚖️ Bandingkan 2 Kontrak"],
    horizontal=True,
    label_visibility="collapsed"
)

st.divider()


# ══════════════════════════════════════════════════════════
# MODE SINGLE
# ══════════════════════════════════════════════════════════
if mode == "📄 Analisis 1 Kontrak":

    st.markdown("""
    <div class='card'>
        <h3 style='color:white; margin:0'>📄 Analisis Kontrak Tunggal</h3>
        <p style='color:#a0aec0; margin:0.5rem 0 0 0; font-size:0.9rem'>
            Upload satu dokumen kontrak untuk mendapatkan ringkasan,
            analisis klausa risiko, dan tanya-jawab interaktif.
        </p>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "📎 Upload file PDF kontrak",
        type=["pdf"],
        key="single_pdf",
        help="Format yang didukung: PDF"
    )

    if uploaded_file:
        st.markdown(f"""
        <div class='success-card'>
            ✅ <strong style='color:white'>{uploaded_file.name}</strong>
            <span style='color:#a0aec0; font-size:0.85rem'>
            — {round(uploaded_file.size / 1024, 1)} KB
            </span>
        </div>
        """, unsafe_allow_html=True)

    question = st.text_input(
        "❓ Pertanyaan tentang kontrak (opsional)",
        placeholder="Contoh: Kapan kontrak ini berakhir? Apa kewajiban pihak A?"
    )

    if st.button("🔍 Analisis Kontrak Sekarang", type="primary"):
        if uploaded_file is None:
            st.markdown("""
            <div class='warning-card'>
                ⚠️ <strong style='color:white'>Harap upload file PDF terlebih dahulu.</strong>
            </div>
            """, unsafe_allow_html=True)
        elif not validate_pdf(uploaded_file):
            st.markdown("""
            <div class='warning-card'>
                ⚠️ <strong style='color:white'>File harus berformat PDF.</strong>
            </div>
            """, unsafe_allow_html=True)
        else:
            # Progress bar
            progress = st.progress(0, text="Memulai analisis...")
            status = st.empty()

            status.markdown("📂 **Memuat dokumen PDF...**")
            progress.progress(10, text="Memuat PDF...")
            pdf_path = save_uploaded_file(uploaded_file, "contract_a.pdf")
            time.sleep(0.3)

            status.markdown("🔍 **Mengekstrak teks dari kontrak...**")
            progress.progress(25, text="Mengekstrak teks...")
            log_mode("single", pdf_count=1)
            time.sleep(0.3)

            status.markdown("🧠 **AI sedang menganalisis klausa kontrak...**")
            progress.progress(50, text="Menganalisis kontrak...")

            initial_state = {
                "mode": "single",
                "pdf_a": pdf_path,
                "pdf_b": None,
                "text_a": None,
                "text_b": None,
                "analysis": None,
                "summary": None,
                "verdict": None,
                "recommendation": None,
                "question": question if question else "Apa poin utama kontrak ini?",
                "answer": None
            }

            result = contract_graph.invoke(initial_state)

            status.markdown("✍️ **Menyusun ringkasan...**")
            progress.progress(80, text="Menyusun ringkasan...")
            time.sleep(0.3)

            status.markdown("✅ **Analisis selesai!**")
            progress.progress(100, text="Selesai!")
            time.sleep(0.5)

            progress.empty()
            status.empty()

            # Tampilkan hasil
            st.markdown("""
            <div class='result-card'>
                <h3 style='color:white; margin-top:0'>
                    ✅ Analisis Selesai
                </h3>
            </div>
            """, unsafe_allow_html=True)

            tab1, tab2, tab3 = st.tabs(
                ["📝 Ringkasan", "🔍 Analisis Detail", "💬 Jawaban Q&A"]
            )

            with tab1:
                st.markdown(f"""
                <div class='result-card'>
                {result['summary']}
                </div>
                """, unsafe_allow_html=True)

            with tab2:
                st.markdown(f"""
                <div class='result-card'>
                {result['analysis']}
                </div>
                """, unsafe_allow_html=True)

            with tab3:
                if question:
                    st.markdown(f"""
                    <div class='card'>
                        <strong style='color:#667eea'>❓ Pertanyaan:</strong>
                        <p style='color:white'>{question}</p>
                    </div>
                    <div class='result-card'>
                        <strong style='color:#38ef7d'>💬 Jawaban:</strong>
                        <p style='color:white'>{result['answer']}</p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.info("Tidak ada pertanyaan yang diajukan.")


# ══════════════════════════════════════════════════════════
# MODE COMPARE
# ══════════════════════════════════════════════════════════
elif mode == "⚖️ Bandingkan 2 Kontrak":

    st.markdown("""
    <div class='card'>
        <h3 style='color:white; margin:0'>⚖️ Perbandingan Dua Kontrak</h3>
        <p style='color:#a0aec0; margin:0.5rem 0 0 0; font-size:0.9rem'>
            Upload dua dokumen kontrak untuk dibandingkan secara otomatis.
            Sistem akan menentukan kontrak mana yang lebih menguntungkan.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div style='text-align:center; padding:0.5rem;
             background:rgba(102,126,234,0.1);
             border-radius:10px; margin-bottom:0.5rem;
             border:1px solid rgba(102,126,234,0.3)'>
            <span style='color:#667eea; font-weight:600'>📄 Kontrak A</span>
        </div>
        """, unsafe_allow_html=True)
        uploaded_a = st.file_uploader(
            "Upload Kontrak A",
            type=["pdf"],
            key="compare_pdf_a",
            label_visibility="collapsed"
        )
        if uploaded_a:
            st.markdown(f"""
            <div class='success-card' style='padding:0.8rem'>
                ✅ <strong style='color:white; font-size:0.85rem'>{uploaded_a.name}</strong><br>
                <span style='color:#a0aec0; font-size:0.75rem'>{round(uploaded_a.size/1024, 1)} KB</span>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style='text-align:center; padding:0.5rem;
             background:rgba(118,75,162,0.1);
             border-radius:10px; margin-bottom:0.5rem;
             border:1px solid rgba(118,75,162,0.3)'>
            <span style='color:#764ba2; font-weight:600'>📄 Kontrak B</span>
        </div>
        """, unsafe_allow_html=True)
        uploaded_b = st.file_uploader(
            "Upload Kontrak B",
            type=["pdf"],
            key="compare_pdf_b",
            label_visibility="collapsed"
        )
        if uploaded_b:
            st.markdown(f"""
            <div class='success-card' style='padding:0.8rem'>
                ✅ <strong style='color:white; font-size:0.85rem'>{uploaded_b.name}</strong><br>
                <span style='color:#a0aec0; font-size:0.75rem'>{round(uploaded_b.size/1024, 1)} KB</span>
            </div>
            """, unsafe_allow_html=True)

    if st.button("⚖️ Bandingkan Kontrak Sekarang", type="primary"):
        if uploaded_a is None or uploaded_b is None:
            st.markdown("""
            <div class='warning-card'>
                ⚠️ <strong style='color:white'>
                Harap upload kedua file PDF terlebih dahulu.
                </strong>
            </div>
            """, unsafe_allow_html=True)
        elif not validate_pdf(uploaded_a) or not validate_pdf(uploaded_b):
            st.markdown("""
            <div class='warning-card'>
                ⚠️ <strong style='color:white'>
                Kedua file harus berformat PDF.
                </strong>
            </div>
            """, unsafe_allow_html=True)
        else:
            # Progress bar
            progress = st.progress(0, text="Memulai perbandingan...")
            status = st.empty()

            status.markdown("📂 **Memuat kedua dokumen PDF...**")
            progress.progress(10, text="Memuat PDF...")
            pdf_path_a = save_uploaded_file(uploaded_a, "contract_a.pdf")
            pdf_path_b = save_uploaded_file(uploaded_b, "contract_b.pdf")
            time.sleep(0.3)

            status.markdown("🔍 **Mengekstrak teks dari kedua kontrak...**")
            progress.progress(25, text="Mengekstrak teks...")
            log_mode("compare", pdf_count=2)
            time.sleep(0.3)

            status.markdown("🧠 **AI sedang membandingkan kontrak...**")
            progress.progress(50, text="Membandingkan kontrak...")

            initial_state = {
                "mode": "compare",
                "pdf_a": pdf_path_a,
                "pdf_b": pdf_path_b,
                "text_a": None,
                "text_b": None,
                "analysis": None,
                "summary": None,
                "verdict": None,
                "recommendation": None,
                "question": None,
                "answer": None
            }

            result = contract_graph.invoke(initial_state)

            status.markdown("⚖️ **Menentukan kontrak terbaik...**")
            progress.progress(80, text="Menyusun rekomendasi...")
            time.sleep(0.3)

            status.markdown("✅ **Perbandingan selesai!**")
            progress.progress(100, text="Selesai!")
            time.sleep(0.5)

            progress.empty()
            status.empty()

            # Tampilkan hasil
            st.markdown("""
            <div class='result-card'>
                <h3 style='color:white; margin-top:0'>
                    ✅ Perbandingan Selesai
                </h3>
            </div>
            """, unsafe_allow_html=True)

            tab1, tab2 = st.tabs(
                ["📊 Tabel Perbandingan", "✅ Rekomendasi Final"]
            )

            with tab1:
                st.markdown(f"""
                <div class='result-card'>
                {result['analysis']}
                </div>
                """, unsafe_allow_html=True)

            with tab2:
                st.markdown(f"""
                <div class='success-card'>
                {result['recommendation']}
                </div>
                """, unsafe_allow_html=True)
        


# ── Footer ────────────────────────────────────────────────
st.divider()
st.markdown("""
<div style='text-align:center; color:#a0aec0; font-size:0.8rem; padding:1rem'>
    ⚖️ <strong style='color:white'>ContractSense AI</strong> •
    Dibangun dengan LangChain, LangGraph & LangSmith •
    ⚠️ Selalu konsultasikan dengan ahli hukum untuk keputusan final
</div>
""", unsafe_allow_html=True)