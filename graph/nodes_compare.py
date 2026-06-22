import os
from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from core.ingestor import load_pdf, split_text
from core.embedder import create_dual_vectorstore
from core.retriever import get_retriever, retrieve_context
from core.prompts import COMPARE_PROMPT, VERDICT_PROMPT, ANSWER_PROMPT
from graph.state import GraphState

# ── Inisialisasi LLM ──────────────────────────────────────
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)

def extract_both_node(state: GraphState) -> GraphState:
    """
    Node 1: Load dan ekstrak teks dari PDF A dan PDF B.
    Input  : pdf_a, pdf_b (path)
    Output : text_a, text_b
    """
    print("[CompareMode] extract_both_node: Memuat dua PDF...")
    text_a = load_pdf(state["pdf_a"])
    text_b = load_pdf(state["pdf_b"])
    print(f"[CompareMode] extract_both_node: PDF A = {len(text_a)} karakter")
    print(f"[CompareMode] extract_both_node: PDF B = {len(text_b)} karakter")
    return {**state, "text_a": text_a, "text_b": text_b}


def compare_node(state: GraphState) -> GraphState:
    """
    Node 2: Bandingkan dua kontrak poin per poin.
    Input  : text_a, text_b
    Output : analysis (tabel perbandingan)
    """
    print("[CompareMode] compare_node: Membandingkan dua kontrak...")
    chain = COMPARE_PROMPT | llm
    result = chain.invoke({
        "text_a": state["text_a"],
        "text_b": state["text_b"]
    })
    print("[CompareMode] compare_node: Perbandingan selesai.")
    return {**state, "analysis": result.content}


def verdict_node(state: GraphState) -> GraphState:
    """
    Node 3: Tentukan kontrak mana yang lebih baik beserta alasannya.
    Input  : analysis
    Output : verdict
    """
    print("[CompareMode] verdict_node: Menentukan kontrak terbaik...")
    chain = VERDICT_PROMPT | llm
    result = chain.invoke({"comparison": state["analysis"]})
    print("[CompareMode] verdict_node: Verdict selesai.")
    return {**state, "verdict": result.content}


def recommendation_node(state: GraphState) -> GraphState:
    """
    Node 4: Format rekomendasi final dengan disclaimer.
    Input  : verdict
    Output : recommendation
    """
    print("[CompareMode] recommendation_node: Menyusun rekomendasi final...")
    recommendation = f"""
## ✅ Rekomendasi Final

{state["verdict"]}

---
*Analisis ini dihasilkan oleh ContractSense AI.*
*Selalu konsultasikan dengan ahli hukum untuk keputusan final.*
"""
    print("[CompareMode] recommendation_node: Rekomendasi selesai.")
    return {**state, "recommendation": recommendation}


def answer_compare_node(state: GraphState) -> GraphState:
    """
    Node Tambahan: Jawab pertanyaan user dari kedua kontrak (RAG).
    Input  : text_a, text_b, question
    Output : answer
    """
    print("[CompareMode] answer_compare_node: Memproses pertanyaan...")

    if not state.get("question"):
        print("[CompareMode] answer_compare_node: Tidak ada pertanyaan, dilewati.")
        return {**state, "answer": None}

    chunks_a = split_text(state["text_a"])
    chunks_b = split_text(state["text_b"])

    vectorstore = create_dual_vectorstore(chunks_a, chunks_b)
    retriever = get_retriever(vectorstore)
    context = retrieve_context(retriever, state["question"])

    chain = ANSWER_PROMPT | llm
    result = chain.invoke({
        "context": context,
        "question": state["question"]
    })

    print("[CompareMode] answer_compare_node: Jawaban selesai.")
    return {**state, "answer": result.content}