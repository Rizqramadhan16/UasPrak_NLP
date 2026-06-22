def format_single_result(summary: str, analysis: str) -> str:
    """Format output mode single jadi markdown yang rapi."""
    return f"""
# 📄 Hasil Analisis Kontrak

## 📝 Ringkasan Eksekutif
{summary}

---

## 🔍 Analisis Detail
{analysis}
"""

def format_comparison_result(analysis: str, recommendation: str) -> str:
    """Format output mode compare jadi markdown yang rapi."""
    return f"""
# ⚖️ Hasil Perbandingan Kontrak

## 📊 Tabel Perbandingan
{analysis}

---

## ✅ Rekomendasi
{recommendation}
"""

def format_answer(question: str, answer: str) -> str:
    """Format hasil Q&A."""
    return f"""
## ❓ Pertanyaan
{question}

## 💬 Jawaban
{answer}
"""