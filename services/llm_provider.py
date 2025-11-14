# services/llm_provider.py
from typing import Any, Dict, Optional
from services.config_store import ConfigStore

# NEW import as you indicated
from langchain_openai import ChatOpenAI

def _pick_kwargs_from_cfg(cfg: Dict[str, Any]) -> Dict[str, Any]:
    """
    Map allowed config fields to ChatOpenAI constructor kwargs.
    Only include keys that are present in cfg to avoid passing None where not desired.
    """
    mapping = {
        "model": "model",
        "temperature": "temperature",
        "max_tokens": "max_tokens",
        "timeout": "timeout",
        "reasoning_effort": "reasoning_effort",
        "max_retries": "max_retries",
        "base_url": "base_url",
        "organization": "organization",
        # if you prefer to pass api_key explicitly rather than relying on env,
        # we'll set it below from cfg["llmApiKey"].
    }

    kwargs: Dict[str, Any] = {}
    for cfg_key, arg_name in mapping.items():
        if cfg_key in cfg and cfg[cfg_key] is not None:
            kwargs[arg_name] = cfg[cfg_key]
    return kwargs

def get_llm_instance(temperature: Optional[float] = None, **override_kwargs) -> ChatOpenAI:
    """
    Create and return a ChatOpenAI instance using values from ConfigStore.
    - If ConfigStore contains explicit settings (model, api key, base_url, etc.) they will be used.
    - You can override any parameter by passing it as a keyword argument to this function.
    """

    cfg = ConfigStore.get_config()
    if not cfg:
        raise RuntimeError("LLM config not set. Please call ConfigStore.save_config(...) first.")

    provider = cfg.get("llmProvider", "openai").lower()
    if provider != "openai":
        raise NotImplementedError(f"Provider '{provider}' not implemented in this helper. Add support as needed.")

    # Build kwargs from config and optional overrides
    kwargs = _pick_kwargs_from_cfg(cfg)

    # Use explicit api key if present in config (key name kept as llmApiKey for backwards compatibility)
    api_key = cfg.get("llmApiKey") or cfg.get("apiKey") or cfg.get("openai_api_key")
    if api_key:
        kwargs["api_key"] = api_key

    # sensible default model if not provided
    if "model" not in kwargs:
        kwargs["model"] = cfg.get("model", "gpt-5-nano")

    # allow caller to override or set temperature
    if temperature is not None:
        kwargs["temperature"] = temperature
    elif "temperature" not in kwargs:
        # do not set temperature if not present; ChatOpenAI will handle defaults.
        pass

    # override with any direct kwargs passed to this function
    kwargs.update(override_kwargs)

    try:
        llm = ChatOpenAI(**kwargs)
    except TypeError as e:
        # Helpful error if constructor arguments mismatch (e.g., older/newer langchain_openai API)
        raise RuntimeError(f"Failed to initialize ChatOpenAI - check available init args. Details: {e}")

    return llm
