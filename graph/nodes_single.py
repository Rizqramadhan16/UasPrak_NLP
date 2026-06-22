import os
from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from core.ingestor import load_pdf, split_text
from core.embedder import create_vectorstore, get_embeddings
from core.retriever import get_retriever, retrieve_context
from core.prompts import ANALYZE_PROMPT, SUMMARIZE_PROMPT, ANSWER_PROMPT
from graph.state import GraphState



# ── Inisialisasi LLM ──────────────────────────────────────
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)

def extract_node(state: GraphState) -> GraphState:
    """
    Node 1: Load dan ekstrak teks dari PDF A.
    Input  : pdf_a (path)
    Output : text_a (string teks mentah)
    """
    print("[SingleMode] extract_node: Memuat PDF...")
    text = load_pdf(state["pdf_a"])
    print(f"[SingleMode] extract_node: Berhasil ekstrak {len(text)} karakter.")
    return {**state, "text_a": text}


def analyze_node(state: GraphState) -> GraphState:
    """
    Node 2: Analisis klausa dan risiko dari teks kontrak.
    Input  : text_a
    Output : analysis
    """
    print("[SingleMode] analyze_node: Menganalisis kontrak...")
    chain = ANALYZE_PROMPT | llm
    result = chain.invoke({"text": state["text_a"]})
    print("[SingleMode] analyze_node: Analisis selesai.")
    return {**state, "analysis": result.content}


def summarize_node(state: GraphState) -> GraphState:
    """
    Node 3: Ringkas hasil analisis jadi poin mudah dipahami.
    Input  : analysis
    Output : summary
    """
    print("[SingleMode] summarize_node: Membuat ringkasan...")
    chain = SUMMARIZE_PROMPT | llm
    result = chain.invoke({"analysis": state["analysis"]})
    print("[SingleMode] summarize_node: Ringkasan selesai.")
    return {**state, "summary": result.content}


def answer_node(state: GraphState) -> GraphState:
    """
    Node 4: Jawab pertanyaan user berdasarkan isi kontrak (RAG).
    Input  : text_a, question
    Output : answer
    """
    print("[SingleMode] answer_node: Memproses pertanyaan...")

    if not state.get("question"):
        print("[SingleMode] answer_node: Tidak ada pertanyaan, dilewati.")
        return {**state, "answer": None}

    chunks = split_text(state["text_a"])
    vectorstore = create_vectorstore(chunks)
    retriever = get_retriever(vectorstore)
    context = retrieve_context(retriever, state["question"])

    chain = ANSWER_PROMPT | llm
    result = chain.invoke({
        "context": context,
        "question": state["question"]
    })

    print("[SingleMode] answer_node: Jawaban selesai.")
    return {**state, "answer": result.content}