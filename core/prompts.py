from langchain_core.prompts import PromptTemplate

# ── Single Mode ──────────────────────────────────────────

ANALYZE_PROMPT = PromptTemplate(
    input_variables=["text"],
    template="""
Kamu adalah analis kontrak bisnis profesional.
Analisis kontrak berikut dan identifikasi:
1. Pihak yang terlibat
2. Kewajiban utama masing-masing pihak
3. Klausa berisiko (denda, penalti, eksklusivitas, dll)
4. Durasi dan ketentuan terminasi

Kontrak:
{text}

Berikan analisis dalam format yang jelas dan terstruktur.
"""
)

SUMMARIZE_PROMPT = PromptTemplate(
    input_variables=["analysis"],
    template="""
Berdasarkan analisis kontrak berikut:
{analysis}

Buat ringkasan singkat (maksimal 5 poin) yang mudah dipahami
oleh pebisnis non-hukum.
"""
)

ANSWER_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""
Gunakan konteks kontrak berikut untuk menjawab pertanyaan user.
Jika jawaban tidak ada di konteks, katakan "Informasi tidak ditemukan di kontrak."

Konteks:
{context}

Pertanyaan: {question}

Jawaban:
"""
)

# ── Comparison Mode ───────────────────────────────────────

COMPARE_PROMPT = PromptTemplate(
    input_variables=["text_a", "text_b"],
    template="""
Kamu adalah analis kontrak bisnis profesional.
Bandingkan dua kontrak berikut secara objektif:

KONTRAK A:
{text_a}

KONTRAK B:
{text_b}

Bandingkan berdasarkan aspek:
1. Kewajiban dan hak masing-masing pihak
2. Klausa risiko dan perlindungan
3. Durasi dan fleksibilitas terminasi
4. Ketentuan pembayaran / denda
5. Klausul eksklusivitas

Berikan perbandingan dalam format tabel markdown.
"""
)

VERDICT_PROMPT = PromptTemplate(
    input_variables=["comparison"],
    template="""
Berdasarkan perbandingan kontrak berikut:
{comparison}

Tentukan:
1. Kontrak mana yang lebih menguntungkan secara bisnis (A atau B)?
2. Alasan utama pemilihan tersebut (3-5 poin)
3. Risiko yang tetap perlu diwaspadai dari kontrak yang dipilih
4. Saran negosiasi jika ada poin yang bisa diperbaiki

Berikan rekomendasi yang actionable dan jelas.
"""
)