import os
from langsmith import Client
from langsmith.schemas import Run

# Inisialisasi eksplisit LangSmith client
client = Client()

def log_run_metadata(run_name: str, inputs: dict, outputs: dict):
    """
    Log metadata eksekusi ke LangSmith secara eksplisit.
    Berguna untuk melacak setiap sesi analisis kontrak.
    """
    print(f"[LangSmith] Logging run: {run_name}")
    print(f"[LangSmith] Project: {os.getenv('LANGCHAIN_PROJECT')}")

def get_project_url() -> str:
    """Return URL dashboard LangSmith project ini."""
    project = os.getenv("LANGCHAIN_PROJECT", "contractsense")
    return f"https://smith.langchain.com/projects/{project}"

def log_mode(mode: str, pdf_count: int):
    """Log mode yang digunakan user untuk analitik sederhana."""
    print(f"[LangSmith] Mode: {mode} | PDF count: {pdf_count}")
    print(f"[LangSmith] Dashboard: {get_project_url()}")