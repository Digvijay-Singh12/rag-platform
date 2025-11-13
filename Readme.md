🤖 **Flexible RAG Chatbot Platform (Configurable AI Stack)**

Project Summary

This project provides a highly customizable Retrieval-Augmented Generation (RAG) web application. Unlike fixed RAG solutions, this platform allows users to define their entire AI stack—including the LLM Provider, API Keys, and Vector Store—directly through the frontend UI at runtime.

The architecture is split into two main views: a Knowledge Base View for configuration and ingestion, and a dedicated Chatbot View for interaction.

✨ **Features**

•	Dynamic Configuration: Configure LLM (OpenAI, Anthropic placeholder) and Vector Store (Chroma, Pinecone placeholder) via a dedicated UI form.

•	Document Ingestion: Upload and process documents (PDF, TXT, Markdown) into a vector store (Chroma is default and implemented).

•	Two-View Interface: Clean separation between Configuration/Data Ingestion and Chatbot Interface using a persistent sidebar navigation.

•	Real-time RAG: Chat with the ingested knowledge base immediately after processing.

•	Python/Flask Backend: Handles all API calls, LangChain processing, and state management.

•	Modern Frontend: Responsive Single Page Application (SPA) built with vanilla JavaScript and Tailwind CSS.

🚀 **Getting Started**

Prerequisites

You need Python 3.9+ installed on your system.

Installation

1\.	Clone the repository:

2\.	git clone \[https://github.com/your-username/flexible-rag-platform.git](https://github.com/your-username/flexible-rag-platform.git)

3\.	cd flexible-rag-platform

4\.	Create a virtual environment (recommended):

5\.	python -m venv venv

6\.	source venv/bin/activate  # On Windows, use `venv\\Scripts\\activate`

7\.	Install dependencies: The project relies on Flask for the server and several key LangChain packages.

8\.	pip install Flask python-dotenv

9\.	pip install langchain langchain-community langchain-openai

10\.	pip install pypdf chromadb tiktoken

11\.	# Note: If implementing Anthropic or Pinecone, install those packages too.

12\.	Run the Flask Server:

13\.	python app.py

The server will start, typically running on http://127.0.0.1:5000.

🛠️ **Usage**

1\. Access the Application

Open your web browser and navigate to the address provided by the Flask server (e.g., http://127.0.0.1:5000).

2\. Configure the RAG Stack (Knowledge Base View)

•	The application defaults to the Knowledge Base View.

•	In the RAG Configuration section:

o	Select OpenAI as the LLM Provider and OpenAI Text Embeddings.

o	Select Chroma as the Vector Store Provider.

o	Enter your OpenAI API Key (required for both LLM and Embeddings).

o	Click "Save Configuration". A success notification will appear, and the Upload Documents section will become active.

3\. Ingest Documents

•	In the Upload Documents section:

o	Select a supported file (.pdf, .txt, or .md).

o	Click "Process and Ingest Data".

•	The backend will process the file, split the text, embed the chunks, and save them to a new, unique collection in the local Chroma store (./chroma\_stores/).

•	A notification will confirm completion, and the unique Index Name will be displayed.

4\. Chat with Your Data (Chatbot View)

•	Click the Chat Icon in the fixed left navigation bar to switch views.

•	The Chatbot input field will now be enabled.

•	Type your question related to the uploaded document and hit Send. The RAG chain will retrieve relevant context from the index and generate an answer using the configured LLM.

📁 **Project Structure**

.

├── app.py                  # Flask Backend: Configuration, Upload, Chat APIs

├── index.html              # Frontend: UI, Logic, Tailwind CSS

├── README.md               # This file

├── config\_template.py      # Dependency reference file

└── chroma\_stores/          # Local directory for persistent Chroma vector stores



