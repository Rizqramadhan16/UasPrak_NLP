def get_retriever(vectorstore, k: int = 4):
    """
    Buat retriever dari vector store.
    k = jumlah chunk yang diambil per query
    """
    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k}
    )
    return retriever

def retrieve_context(retriever, query: str) -> str:
    """Ambil konteks relevan berdasarkan query user."""
    docs = retriever.invoke(query)
    context = "\n\n".join([doc.page_content for doc in docs])
    return context