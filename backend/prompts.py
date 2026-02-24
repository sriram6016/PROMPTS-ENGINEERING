"""
Prompt Templates Module
-----------------------

This module builds structured prompts for different
prompt engineering strategies:

- zero-shot
- one-shot
- few-shot
- chain-of-thought (cot)

Only the prompt structure changes.
The model and dataset remain constant.
"""


def build_prompt(question: str, prompt_type: str) -> str:
    """
    Build formatted prompt based on selected prompt type.

    Parameters:
        question (str): Math question
        prompt_type (str): One of ["zero", "one", "few", "cot"]

    Returns:
        str: Fully formatted prompt
    """

    if prompt_type == "zero":
        return f"""
You are a helpful math reasoning assistant.

Solve the following problem.

At the end, write exactly:
Final Answer: <number only>

Do NOT include currency symbols, units, words, or extra text.

Question:
{question}

Answer:
"""

    elif prompt_type == "one":
        return f"""
You are a helpful math reasoning assistant.

Example:
Q: If 2 apples cost $4, how much do 5 apples cost?
A:
2 apples cost $4.
So 1 apple costs $2.
5 apples cost 5 × 2 = 10.
Final Answer: 10

Now solve the following problem.

At the end, write exactly:
Final Answer: <number only>

Do NOT include currency symbols, units, or extra text.

Question:
{question}

Answer:
"""

    elif prompt_type == "few":
        return f"""
You are a helpful math reasoning assistant.

Example 1:
Q: If 3 pens cost $9, how much do 6 pens cost?
A:
1 pen costs 3 dollars.
6 pens cost 6 × 3 = 18.
Final Answer: 18

Example 2:
Q: A book costs $12. If you buy 3 books, how much do you pay?
A:
3 × 12 = 36.
Final Answer: 36

Example 3:
Q: A train travels 60 km in 1 hour. How far in 3 hours?
A:
3 × 60 = 180.
Final Answer: 180

Now solve the following problem.

At the end, write exactly:
Final Answer: <number only>

Do NOT include currency symbols, units, or extra text.

Question:
{question}

Answer:
"""

    elif prompt_type == "cot":
        return f"""
You are a careful mathematical reasoning assistant.

Solve the problem step by step.
Explain each step clearly and logically.

After completing the reasoning, write exactly:
Final Answer: <number only>

Do NOT include currency symbols, units, words, or commentary after the final answer.

Question:
{question}

Let's think step by step.
"""

    else:
        raise ValueError("Invalid prompt type. Choose from: zero, one, few, cot")


# Quick test
if __name__ == "__main__":
    sample_question = "If 4 notebooks cost $20, how much do 7 notebooks cost?"
    print(build_prompt(sample_question, "cot"))
