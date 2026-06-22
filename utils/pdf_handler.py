import os
import shutil
from pathlib import Path

UPLOAD_DIR = "data/uploads"

def ensure_upload_dir():
    """Pastikan folder uploads tersedia."""
    Path(UPLOAD_DIR).mkdir(parents=True, exist_ok=True)

def save_uploaded_file(uploaded_file, filename: str) -> str:
    """
    Simpan file upload dari Streamlit ke disk.
    Return path file yang disimpan.
    """
    ensure_upload_dir()
    file_path = os.path.join(UPLOAD_DIR, filename)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return file_path

def validate_pdf(uploaded_file) -> bool:
    """Validasi apakah file adalah PDF."""
    return uploaded_file.name.endswith(".pdf")

def clear_uploads():
    """Hapus semua file di folder uploads (opsional, untuk cleanup)."""
    if os.path.exists(UPLOAD_DIR):
        shutil.rmtree(UPLOAD_DIR)
        ensure_upload_dir()