import random
import statistics
import time
import re

from dataset import load_full_gsm8k
from prompts import build_prompt
from groq_client import call_groq

PROMPT_TYPES = ["zero", "one", "few", "cot"]


# ----------------------------------------
# HELPERS
# ----------------------------------------

def normalize_number(text):
    if text is None:
        return None
    match = re.search(r"-?\d+\.?\d*", str(text))
    return match.group(0) if match else None


def compute_reasoning_depth(text):
    if not text:
        return 0
    return len(text.split())


def classify_error(model_answer, ground_truth):
    if model_answer is None:
        return "no_answer"
    elif model_answer == ground_truth:
        return "correct"
    else:
        return "numeric_mismatch"


# ----------------------------------------
# MAIN EXPERIMENT
# ----------------------------------------

def run_experiment(num_questions=5):

    full_data = load_full_gsm8k()
    selected_data = random.sample(full_data, num_questions)

    detailed_results = []

    for question_item in selected_data:
        question = question_item["question"]
        ground_truth = normalize_number(question_item["answer"])

        for prompt_type in PROMPT_TYPES:

            prompt = build_prompt(question, prompt_type)

            # 🔥 Proper token allocation
            if prompt_type == "cot":
                result = call_groq(prompt, max_tokens=1200)
            elif prompt_type == "few":
                result = call_groq(prompt, max_tokens=700)
            elif prompt_type == "one":
                result = call_groq(prompt, max_tokens=500)
            else:
                result = call_groq(prompt, max_tokens=400)

            time.sleep(0.3)

            model_answer = normalize_number(result["final_answer"])
            error_type = classify_error(model_answer, ground_truth)
            correct = 1 if error_type == "correct" else 0
            reasoning_depth = compute_reasoning_depth(result["output"])

            detailed_results.append({
                "question": question,
                "prompt_type": prompt_type,
                "ground_truth": ground_truth,
                "model_answer": model_answer,
                "correct": correct,
                "error_type": error_type,
                "reasoning_depth": reasoning_depth,
                "latency": result["latency"],
                "tokens": result["tokens"],
                "full_output": result["output"]
            })

    return group_results(detailed_results), compute_metrics(detailed_results)


# ----------------------------------------
# QUALITATIVE CATEGORIES
# ----------------------------------------

def categorize_reasoning_depth(value):
    if value < 120:
        return "Low"
    elif value < 250:
        return "Medium"
    else:
        return "High"


def categorize_tokens(value):
    if value < 400:
        return "Low"
    elif value < 800:
        return "Medium"
    else:
        return "High"


def categorize_latency(value):
    if value < 0.6:
        return "Fast"
    elif value < 1.5:
        return "Moderate"
    else:
        return "Slow"


def categorize_error_pattern(error_counts, total):
    errors = error_counts["numeric_mismatch"] + error_counts["no_answer"]
    if errors == 0:
        return "Mostly Correct"
    elif errors <= total * 0.4:
        return "Moderate Errors"
    else:
        return "High Errors"


# ----------------------------------------
# METRICS
# ----------------------------------------

def compute_metrics(results):

    summary = {}

    for prompt in PROMPT_TYPES:
        prompt_results = [r for r in results if r["prompt_type"] == prompt]
        if not prompt_results:
            continue

        total = len(prompt_results)
        accuracy = sum(r["correct"] for r in prompt_results) / total
        latencies = [r["latency"] for r in prompt_results]
        tokens = [r["tokens"] for r in prompt_results]
        reasoning_depths = [r["reasoning_depth"] for r in prompt_results]

        avg_latency = statistics.mean(latencies)
        avg_tokens = statistics.mean(tokens)
        avg_reasoning_depth = statistics.mean(reasoning_depths)

        error_counts = {
            "correct": sum(1 for r in prompt_results if r["error_type"] == "correct"),
            "numeric_mismatch": sum(1 for r in prompt_results if r["error_type"] == "numeric_mismatch"),
            "no_answer": sum(1 for r in prompt_results if r["error_type"] == "no_answer")
        }

        summary[prompt] = {
            "accuracy": round(accuracy, 3),
            "latency": categorize_latency(avg_latency),
            "token_usage": categorize_tokens(avg_tokens),
            "reasoning_depth": categorize_reasoning_depth(avg_reasoning_depth),
            "error_pattern": categorize_error_pattern(error_counts, total)
        }

    return summary


# ----------------------------------------
# GROUP RESULTS
# ----------------------------------------

def group_results(results):

    grouped = {}

    for r in results:
        q = r["question"]

        if q not in grouped:
            grouped[q] = {
                "ground_truth": r["ground_truth"],
                "prompts": {}
            }

        grouped[q]["prompts"][r["prompt_type"]] = {
            "model_answer": r["model_answer"],
            "correct": r["correct"],
            "error_type": r["error_type"],
            "full_output": r["full_output"]
        }

    return grouped
