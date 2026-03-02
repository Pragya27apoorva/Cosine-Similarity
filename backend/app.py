from flask import Flask, request, jsonify
from flask_cors import CORS

from pdf_reader import read_documents
from preprocess import preprocess_text
from vectorizer import vectorize
from similarity import compute_similarity
from visualization import plot_similarity

app = Flask(__name__)
CORS(app)

documents = read_documents()
processed_docs = [preprocess_text(doc) for doc in documents]
doc_vectors, vectorizer = vectorize(processed_docs)

@app.route("/query", methods=["POST"])
def query():
    data = request.json
    query_text = preprocess_text(data["query"])
    query_vector = vectorizer.transform([query_text])

    scores = compute_similarity(query_vector, doc_vectors)
    plot_similarity(scores.tolist())

    return jsonify({"scores": scores.tolist()})

if __name__ == "__main__":
    app.run(debug=True)
