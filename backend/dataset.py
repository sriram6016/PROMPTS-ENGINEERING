from datasets import load_dataset
import re

def clean_answer(answer_text):
    """
    Extract final numeric answer from GSM8K format.
    GSM8K answers look like:
    '.... #### 105'
    """
    match = re.search(r"####\s*(-?\d+\.?\d*)", answer_text)
    if match:
        return match.group(1)
    return None


def load_full_gsm8k():
    """
    Load and clean entire GSM8K test dataset.
    Returns list of dict:
    {
        "question": str,
        "answer": str
    }
    """
    dataset = load_dataset("gsm8k", "main", split="test")

    cleaned_data = []

    for item in dataset:
        question = item["question"]
        raw_answer = item["answer"]
        cleaned_answer = clean_answer(raw_answer)

        if cleaned_answer:
            cleaned_data.append({
                "question": question,
                "answer": cleaned_answer
            })

    return cleaned_data


if __name__ == "__main__":
    data = load_full_gsm8k()
    print("Total cleaned samples:", len(data))
    print("\nSample Question:")
    print(data[0]["question"])
    print("Answer:", data[0]["answer"])
