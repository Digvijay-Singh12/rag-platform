# services/ingestion.py
import os
import uuid
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from services.vectorstore_mgr import VectorStoreManager
from services.config_store import ConfigStore

ALLOWED_EXT = {"pdf", "txt", "md"}

def _choose_loader(filepath: str):
    ext = Path(filepath).suffix.lower().lstrip(".")
    if ext == "pdf":
        return PyPDFLoader(filepath)
    elif ext in ("txt", "md"):
        return TextLoader(filepath, encoding="utf-8")
    else:
        raise ValueError("Unsupported file type: " + ext)

def ingest_file(filepath: str) -> str:
    cfg = ConfigStore.get_config()
    if not cfg:
        raise RuntimeError("RAG not configured")

    loader = _choose_loader(filepath)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = splitter.split_documents(docs)

    # initialize embeddings and vectorstore (manager chooses provider)
    index_name = uuid.uuid4().hex
    vs_mgr = VectorStoreManager(cfg)
    vs_mgr.create_collection(collection_name=index_name, docs=splits)

    # optional: delete the uploaded file to keep storage clean
    try:
        os.remove(filepath)
    except Exception:
        pass

    return index_name
