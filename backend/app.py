from flask import Flask, request, jsonify
from flask_cors import CORS
import time

from experiment import run_experiment

app = Flask(__name__)
CORS(app)  # Enable cross-origin requests


# --------------------------------------
# HEALTH CHECK
# --------------------------------------

@app.route("/")
def home():
    return jsonify({
        "status": "running",
        "message": "Prompt Engineering Backend is running successfully"
    })


# --------------------------------------
# RUN EXPERIMENT
# --------------------------------------

@app.route("/run_experiment", methods=["POST"])
def run_full_experiment():
    """
    Run prompt comparison experiment.

    Expected JSON input:
    {
        "num_questions": 5
    }
    """

    try:
        data = request.get_json(force=True) or {}

        # Validate num_questions
        num_questions = data.get("num_questions", 5)

        if not isinstance(num_questions, int) or num_questions <= 0:
            return jsonify({
                "status": "error",
                "message": "num_questions must be a positive integer"
            }), 400

        start_time = time.time()

        grouped_results, summary_metrics = run_experiment(num_questions)

        total_runtime = round(time.time() - start_time, 3)

        return jsonify({
            "status": "success",
            "num_questions": num_questions,
            "summary": summary_metrics,
            "details": grouped_results,
            "total_runtime_seconds": total_runtime
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# --------------------------------------
# START SERVER
# --------------------------------------

if __name__ == "__main__":
    app.run(debug=True, port=5000)
