# services/config_store.py
from typing import Optional, Dict

# Minimal in-memory config store. For production, replace with secure vault or DB.
class ConfigStore:
    _cfg: Optional[Dict] = None

    @classmethod
    def save_config(cls, cfg: Dict):
        # sanitize/keep only expected keys
        allowed = ["llmProvider", "llmApiKey", "vectorStore", "embeddingModel"]
        cls._cfg = {k: v for k, v in cfg.items() if k in allowed}
        # defaults
        if "embeddingModel" not in cls._cfg:
            cls._cfg["embeddingModel"] = cls._cfg.get("embeddingModel", "text-embedding-3-small")
        return cls._cfg

    @classmethod
    def get_config(cls) -> Optional[Dict]:
        return cls._cfg