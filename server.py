"""Flask API for asking questions about a PDF document."""
from pathlib import Path
from tempfile import TemporaryDirectory

from flask import Flask, jsonify, request
from werkzeug.utils import secure_filename

import worker

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10 MB upload limit


@app.route("/process-document", methods=["POST"])
def process_document_route():
    """Receive a PDF and prepare it for questions."""
    file = request.files.get("file")
    if file is None or not file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Upload a PDF in the 'file' field."}), 400

    with TemporaryDirectory() as folder:
        path = Path(folder) / (secure_filename(file.filename) or "document.pdf")
        file.save(path)
        worker.process_document(str(path))

    return jsonify({"message": "Document processed. You can now ask questions."})


@app.route("/process-message", methods=["POST"])
def process_message_route():
    """Answer a question about the uploaded document."""
    data = request.get_json(silent=True) or {}
    message = str(data.get("userMessage", "")).strip()
    if not message:
        return jsonify({"error": "Send a non-empty 'userMessage'."}), 400
    if worker.conversation_retrieval_chain is None:
        return jsonify({"error": "Upload a document first."}), 400

    return jsonify({"botResponse": worker.process_prompt(message)})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
