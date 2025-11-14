# services/agent.py
from services.vectorstore_mgr import VectorStoreManager
from services.llm_provider import get_llm_instance
from prompts.templates import DEFAULT_RAG_PROMPT
from langchain_classic.chains import RetrievalQA

class ChatAgent:
    def __init__(self, temperature: float = 0.0):
        self.llm = get_llm_instance(temperature=temperature)

    def run_query(self, index_name: str, query: str) -> str:
        # load vectorstore for that index
        vs_mgr = VectorStoreManager()
        vectordb = vs_mgr.load_collection(collection_name=index_name)
        retriever = vectordb.as_retriever(search_kwargs={"k": 4})

        # build a RetrievalQA chain using our prompt
        chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=retriever,
            chain_type_kwargs={"prompt": DEFAULT_RAG_PROMPT},
        )
        result = chain.run(query)
        return result
