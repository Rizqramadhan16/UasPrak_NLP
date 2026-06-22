# ⚖️ ContractSense AI
> Sistem Analisis dan Perbandingan Dokumen Kontrak Bisnis Berbasis AI

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![LangChain](https://img.shields.io/badge/LangChain-latest-green?style=for-the-badge)
![LangGraph](https://img.shields.io/badge/LangGraph-latest-purple?style=for-the-badge)
![LangSmith](https://img.shields.io/badge/LangSmith-latest-orange?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-latest-red?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3.3_70B-black?style=for-the-badge)

---

## 📌 Deskripsi Proyek

**ContractSense AI** adalah sistem berbasis NLP/LLM yang membantu pengguna
memahami, menganalisis, dan membandingkan dokumen kontrak bisnis secara
otomatis menggunakan teknologi Retrieval-Augmented Generation (RAG).

Proyek ini dibangun sebagai bagian dari UAS Mata Kuliah Natural Language
Processing (NLP) dengan mengintegrasikan tiga library utama:
**LangChain**, **LangGraph**, dan **LangSmith**.

---

## ✨ Fitur Utama

### 📄 Mode Analisis Tunggal
- Upload 1 dokumen kontrak PDF
- Analisis otomatis klausa dan risiko kontrak
- Ringkasan eksekutif poin-poin penting
- Tanya-jawab interaktif berbasis isi kontrak (RAG)

### ⚖️ Mode Perbandingan Dua Kontrak
- Upload 2 dokumen kontrak PDF sekaligus
- Perbandingan poin per poin dalam format tabel
- Rekomendasi kontrak terbaik beserta alasannya
- Saran negosiasi untuk poin yang bisa diperbaiki

### 🔍 Monitoring & Tracing
- Semua eksekusi ter-trace otomatis di LangSmith
- Setiap node LangGraph tercatat sebagai run terpisah
- Latency dan token usage termonitor real-time

---

## 🛠️ Tech Stack

| Library | Versi | Kegunaan |
|---|---|---|
| **LangChain** | Latest | PDF loader, text splitter, embedding, retriever, prompt template |
| **LangGraph** | Latest | Multi-step workflow dengan conditional routing antar node |
| **LangSmith** | Latest | Tracing, monitoring, dan evaluasi eksekusi agent |
| **Streamlit** | Latest | User interface modern berbasis web |
| **Groq** | Latest | LLM inference cepat (LLaMA 3.3 70B) |
| **FAISS** | Latest | Vector store untuk similarity search |
| **HuggingFace** | Latest | Embedding model gratis (all-MiniLM-L6-v2) |

---

## 🏗️ Arsitektur Sistem

### Alur LangGraph

```
User Upload PDF
      ↓
Pilih Mode (Single / Compare)
      ↓
[workflow.py → conditional_entry_point]
      ↙                     ↘
Single Mode            Compare Mode
─────────────          ─────────────
extract_node           extract_both_node
      ↓                      ↓
analyze_node           compare_node
      ↓                      ↓
summarize_node         verdict_node
      ↓                      ↓
answer_node            recommendation_node
      ↓                      ↓
      └──────────┬───────────┘
                 ↓
          Output di UI
                 ↓
     LangSmith Dashboard (Trace)
```

### Peran Setiap Library

```
LangChain                    LangGraph                  LangSmith
─────────                    ─────────                  ─────────
PyPDFLoader                  StateGraph                 Client()
RecursiveCharacterSplitter   GraphState (TypedDict)     Tracing
HuggingFaceEmbeddings        Node Functions             Monitoring
FAISS VectorStore            Conditional Routing        Dashboard
PromptTemplate               Edge Definitions           Run Logs
ChatGroq (via langchain)     compile()
```

---

## 📁 Struktur Project

```
contractsense/
│
├── app.py                      # Entry point - Streamlit UI
├── requirements.txt            # Semua dependencies
├── .env                        # API keys (tidak di-commit)
├── .gitignore
├── README.md
│
├── core/
│   ├── __init__.py
│   ├── ingestor.py             # Load & split PDF
│   ├── embedder.py             # Embedding + FAISS vector store
│   ├── retriever.py            # Retriever untuk RAG
│   └── prompts.py              # Prompt template (single & compare)
│
├── graph/
│   ├── __init__.py
│   ├── state.py                # GraphState TypedDict
│   ├── nodes_single.py         # 4 node untuk mode single
│   ├── nodes_compare.py        # 4 node untuk mode compare
│   └── workflow.py             # StateGraph + conditional routing
│
├── utils/
│   ├── __init__.py
│   ├── pdf_handler.py          # Upload, simpan, validasi PDF
│   ├── formatter.py            # Format output ke markdown
│   └── langsmith_logger.py     # LangSmith client & logging
│
└── data/
    └── uploads/                # Temporary PDF storage
```

---

## 🚀 Cara Menjalankan

### Prasyarat
- Python 3.10+
- API Key Groq (gratis): [console.groq.com](https://console.groq.com)
- API Key LangSmith (gratis): [smith.langchain.com](https://smith.langchain.com)

### 1. Clone Repository
```bash
git clone https://github.com/username/contractsense.git
cd contractsense
```

### 2. Buat Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

> ⚠️ Proses ini membutuhkan waktu 5-10 menit karena
> `sentence-transformers` perlu didownload (~500MB).

### 4. Konfigurasi Environment
Buat file `.env` di root folder:
```env
GROQ_API_KEY=gsk_...
LANGCHAIN_API_KEY=ls__...
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=contractsense
```

### 5. Jalankan Aplikasi
```bash
streamlit run app.py
```

Buka browser di: **http://localhost:8501**

---

## 📖 Cara Penggunaan

### Mode Analisis Tunggal
1. Pilih **"📄 Analisis 1 Kontrak"**
2. Upload file PDF kontrak
3. (Opsional) Tulis pertanyaan spesifik tentang kontrak
4. Klik **"🔍 Analisis Kontrak Sekarang"**
5. Lihat hasil di tab Ringkasan, Analisis Detail, dan Q&A

### Mode Perbandingan
1. Pilih **"⚖️ Bandingkan 2 Kontrak"**
2. Upload **Kontrak A** dan **Kontrak B**
3. Klik **"⚖️ Bandingkan Kontrak Sekarang"**
4. Lihat tabel perbandingan dan rekomendasi final

---

## 📦 Dependencies

```txt
langchain
langchain-groq
langchain-community
langchain-core
langchain-text-splitters
langgraph
langsmith
faiss-cpu
sentence-transformers
pypdf
streamlit
python-dotenv
```

---

## ⚠️ Troubleshooting

| Error | Solusi |
|---|---|
| `ModuleNotFoundError` | Jalankan ulang `pip install -r requirements.txt` |
| `GROQ_API_KEY not found` | Pastikan file `.env` sudah diisi dengan benar |
| `model_decommissioned` | Ganti model ke `llama-3.3-70b-versatile` |
| `langchain.prompts not found` | Ganti ke `langchain_core.prompts` |
| `langchain.text_splitter not found` | Ganti ke `langchain_text_splitters` |
| PDF tidak terbaca | Pastikan file PDF tidak terenkripsi/password |

---

## 📸 Screenshots

### Halaman Utama
![Main Page](assets/screenshots/main_page.png)

### Mode Analisis Tunggal
![Single Mode](assets/screenshots/single_mode.png)

### Hasil Analisis
![Analysis Result](assets/screenshots/analysis_result.png)

### Mode Perbandingan
![Compare Mode](assets/screenshots/compare_mode.png)

### Rekomendasi Final
![Recommendation](assets/screenshots/recommendation.png)

### LangSmith Dashboard
![LangSmith](assets/screenshots/langsmith_dashboard.png)

---

## 👤 Informasi Mahasiswa

| | |
|---|---|
| **Nama** | Rizqi Ramadhan |
| **NIM** | 233510156 |
| **Mata Kuliah** | Natural Language Processing (NLP) |
| **Program Studi** | Teknik Informatika |
| **Universitas** | Universitas Islam Riau |
| **Tahun** | 2025/2026 |

---

## 📄 Lisensi

Project ini dibuat untuk keperluan akademik UAS Mata Kuliah NLP.

---

<div align="center">
  Dibangun dengan menggunakan LangChain, LangGraph & LangSmith
</div>