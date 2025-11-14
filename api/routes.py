# api/routes.py
import os
from flask import Blueprint, request, jsonify, current_app
from services.config_store import ConfigStore
from services.ingestion import ingest_file
from services.agent import ChatAgent

api_bp = Blueprint("api", __name__)

# configure
@api_bp.route("/configure", methods=["POST"])
def configure():
    data = request.get_json() or {}
    required = ["llmProvider", "llmApiKey", "vectorStore"]
    missing = [r for r in required if not data.get(r)]
    if missing:
        return jsonify({"error": f"Missing fields: {missing}"}), 400

    # attempt minimal validation later in LLM/embedding initialization (agent will validate too)
    ConfigStore.save_config(data)
    return jsonify({"message": "Configuration saved"}), 200

# upload + ingest
@api_bp.route("/upload", methods=["POST"])
def upload():
    if ConfigStore.get_config() is None:
        return jsonify({"error": "Please configure first"}), 400

    if "file" not in request.files:
        return jsonify({"error": "No file"}), 400

    f = request.files["file"]
    if f.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    # persist temporarily
    upload_dir = os.path.join(os.path.dirname(__file__), "..", "uploads")
    os.makedirs(upload_dir, exist_ok=True)
    filepath = os.path.join(upload_dir, f"{os.urandom(8).hex()}_{f.filename}")
    f.save(filepath)

    try:
        index_name = ingest_file(filepath)  # returns index/collection name
        return jsonify({"indexName": index_name}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# chat
@api_bp.route("/chat", methods=["POST"])
def chat():
    body = request.get_json() or {}
    index_name = body.get("indexName")
    query = body.get("query")
    if not index_name or not query:
        return jsonify({"error": "indexName and query required"}), 400

    try:
        agent = ChatAgent()
        answer = agent.run_query(index_name=index_name, query=query)
        return jsonify({"answer": answer}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500