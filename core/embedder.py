import os
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document
from typing import List

# ── Konfigurasi Embedding Model ───────────────────────────
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
VECTORSTORE_PATH = "data/vectorstore"

def get_embeddings() -> HuggingFaceEmbeddings:
    """
    Inisialisasi HuggingFace Embeddings.
    Model akan otomatis didownload saat pertama kali dipakai.
    """
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )
    return embeddings


def create_vectorstore(chunks: List[Document]) -> FAISS:
    """
    Buat vector store baru dari list chunks dokumen.
    """
    print(f"[Embedder] Membuat vector store dari {len(chunks)} chunks...")
    embeddings = get_embeddings()
    vectorstore = FAISS.from_documents(chunks, embeddings)
    print("[Embedder] Vector store berhasil dibuat.")
    return vectorstore


def save_vectorstore(
    vectorstore: FAISS,
    path: str = VECTORSTORE_PATH
) -> None:
    """Simpan vector store ke disk."""
    os.makedirs(path, exist_ok=True)
    vectorstore.save_local(path)
    print(f"[Embedder] Vector store disimpan di: {path}")


def load_vectorstore(path: str = VECTORSTORE_PATH) -> FAISS:
    """Load vector store dari disk."""
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Vector store tidak ditemukan di path: {path}"
        )
    embeddings = get_embeddings()
    vectorstore = FAISS.load_local(
        path,
        embeddings,
        allow_dangerous_deserialization=True
    )
    print(f"[Embedder] Vector store berhasil diload dari: {path}")
    return vectorstore


def create_and_save_vectorstore(
    chunks: List[Document],
    path: str = VECTORSTORE_PATH
) -> FAISS:
    """Kombinasi create + save dalam satu fungsi."""
    vectorstore = create_vectorstore(chunks)
    save_vectorstore(vectorstore, path)
    return vectorstore


def create_vectorstore_from_texts(
    texts: List[str],
    metadatas: List[dict] = None
) -> FAISS:
    """Buat vector store langsung dari list string teks."""
    embeddings = get_embeddings()
    if metadatas:
        vectorstore = FAISS.from_texts(texts, embeddings, metadatas=metadatas)
    else:
        vectorstore = FAISS.from_texts(texts, embeddings)
    return vectorstore


def merge_vectorstores(
    vectorstore_a: FAISS,
    vectorstore_b: FAISS
) -> FAISS:
    """Gabungkan dua vector store menjadi satu."""
    vectorstore_a.merge_from(vectorstore_b)
    print("[Embedder] Dua vector store berhasil digabungkan.")
    return vectorstore_a


def create_dual_vectorstore(
    chunks_a: List[Document],
    chunks_b: List[Document]
) -> FAISS:
    """
    Buat vector store gabungan dari dua kontrak sekaligus.
    Khusus untuk mode compare.
    """
    print("[Embedder] Membuat vector store untuk mode compare...")
    embeddings = get_embeddings()

    vs_a = FAISS.from_documents(chunks_a, embeddings)
    vs_b = FAISS.from_documents(chunks_b, embeddings)

    vs_a.merge_from(vs_b)
    print("[Embedder] Dual vector store berhasil dibuat.")
    return vs_a