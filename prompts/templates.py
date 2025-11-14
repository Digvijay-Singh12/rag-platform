# prompts/templates.py
from langchain_core.prompts import PromptTemplate

DEFAULT_RAG_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template=(
        "You are a helpful assistant. Use the provided context to answer the question. "
        "If the context does not contain the answer, say you don't know and provide a helpful suggestion.\n\n"
        "Context:\n{context}\n\nQuestion: {question}\nAnswer concisely."
    ),
)
