import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from flask import Flask, request, render_template, jsonify
import joblib
import pandas as pd
from utils.retrieval import retrieve_answer
from utils.code_analyzer import analyze_java_code

app = Flask(__name__, template_folder="templates")

BASE_DIR = Path(__file__).resolve().parent
MODELS_DIR = BASE_DIR.parent / "models"
DATA_DIR = BASE_DIR.parent / "data"

# Load corpus and vectorizer
corpus = pd.read_csv(DATA_DIR / "corpus_java.csv")
vectorizer = joblib.load(MODELS_DIR / "tfidf_vectorizer.pkl")
tfidf_matrix = vectorizer.transform(corpus["question"].fillna("").tolist())

def looks_like_code(text):
    """Detect if input is Java code"""
    patterns = ["public class", "static void main", "class ", "{", "}", ";"]
    return len(text) > 30 and any(p in text for p in patterns)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/query", methods=["POST"])
def api_query():
    payload = request.json or {}
    text = payload.get("text", "").strip()
    
    if not text:
        return jsonify({
            "status": "no_answer", 
            "answer": "Please enter a question or paste your code."
        })

    if looks_like_code(text):
        # Analyze Java code (compile + runtime + code smells)
        analysis = analyze_java_code(text)
        
        # ←←← UPDATED LOGIC: Handle code smells + best practices ←←←
        if analysis["success"]:
            if analysis["errors"]:  # Code smells/best practices found!
                return jsonify({
                    "status": "code_analysis",
                    "success": False,  # Show warnings!
                    "message": f"⚠️ Code runs but has {len(analysis['errors'])} issue(s):",
                    "compile_output": analysis.get("compile_output", ""),
                    "runtime_output": analysis.get("runtime_output", ""),
                    "suggestions": analysis["errors"]  # Code smells here!
                })
            else:
                return jsonify({
                    "status": "code_analysis",
                    "success": True,
                    "message": "✅ Perfect! Code compiled and ran successfully!",
                    "compile_output": analysis.get("compile_output", ""),
                    "runtime_output": analysis.get("runtime_output", ""),
                    "suggestions": []
                })
        else:
            # Compile/runtime errors
            return jsonify({
                "status": "code_analysis",
                "success": False,
                "message": f"❌ {len(analysis['errors'])} error(s) found:",
                "compile_output": analysis.get("compile_output", ""),
                "runtime_output": analysis.get("runtime_output", ""),
                "suggestions": analysis["errors"]
            })
    else:
        # Use retriever for Q&A
        results = retrieve_answer(vectorizer, tfidf_matrix, corpus, text, k=1)
        if results and results[0]["score"] > 0.3:
            return jsonify({
                "status": "qa", 
                "answer": results[0]["answer"]
            })
        else:
            return jsonify({
                "status": "no_answer", 
                "answer": "Sorry, I couldn't find an answer. Try rephrasing your question or ask something else about Java programming."
            })

if __name__ == "__main__":
    app.run(debug=True, port=5000)
