# services/vectorstore_mgr.py
import os
from typing import List, Optional

from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma  # Changed import
from langchain_core.documents import Document

from services.config_store import ConfigStore

BASE_DIR = os.path.join(os.path.dirname(__file__), "..", "chroma_db")
os.makedirs(BASE_DIR, exist_ok=True)


class VectorStoreManager:
    def __init__(self, cfg: Optional[dict] = None):
        self.cfg = cfg or ConfigStore.get_config()
        if not self.cfg:
            raise RuntimeError("Missing configuration for vectorstore manager.")

    def _init_embeddings(self):
        return OpenAIEmbeddings(
            api_key=self.cfg["llmApiKey"],
            model=self.cfg.get("embeddingModel")
        )

    def create_collection(self, collection_name: str, docs: List[Document]):
        embeddings = self._init_embeddings()
        vectordb = Chroma.from_documents(
            documents=docs,
            embedding=embeddings,
            persist_directory=BASE_DIR,
            collection_name=collection_name,
        )
        return vectordb

    def load_collection(self, collection_name: str):
        embeddings = self._init_embeddings()
        vectordb = Chroma(
            collection_name=collection_name,
            persist_directory=BASE_DIR,
            embedding_function=embeddings,
        )
        return vectordb