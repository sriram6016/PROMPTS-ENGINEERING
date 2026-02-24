"""
Prompt Engineering Templates for Email Spam Detection
Implements Zero-shot, One-shot, Few-shot, and Chain-of-Thought approaches
"""

from spam_detection_dataset import get_training_examples


def zero_shot_prompt(email):
    """
    Zero-shot: No examples provided, relies on model's pre-trained knowledge
    """
    return f"""Classify the following email as either "Spam" or "Not Spam".

Subject: {email['subject']}
Body: {email['body']}

Provide your classification and briefly explain why.

Classification:"""


def one_shot_prompt(email):
    """
    One-shot: Provides one example to guide the model
    """
    example = get_training_examples()[0]
    
    return f"""Classify emails as either "Spam" or "Not Spam".

Example:
Subject: {example['subject']}
Body: {example['body']}
Classification: {example['label']}
Reason: {example['reason']}

Now classify this email:
Subject: {email['subject']}
Body: {email['body']}

Classification:"""


def few_shot_prompt(email):
    """
    Few-shot: Provides multiple examples (3) to establish pattern
    """
    examples = get_training_examples()
    
    prompt = "Classify emails as either \"Spam\" or \"Not Spam\".\n\n"
    
    for i, ex in enumerate(examples, 1):
        prompt += f"Example {i}:\n"
        prompt += f"Subject: {ex['subject']}\n"
        prompt += f"Body: {ex['body']}\n"
        prompt += f"Classification: {ex['label']}\n"
        prompt += f"Reason: {ex['reason']}\n\n"
    
    prompt += f"Now classify this email:\n"
    prompt += f"Subject: {email['subject']}\n"
    prompt += f"Body: {email['body']}\n\n"
    prompt += "Classification:"
    
    return prompt


def chain_of_thought_prompt(email):
    """
    Chain-of-Thought: Guides model through step-by-step reasoning process
    """
    return f"""Classify the following email as "Spam" or "Not Spam" by following these steps:

Email to analyze:
Subject: {email['subject']}
Body: {email['body']}

Step 1: Identify spam indicators
- Check for urgency words (NOW, URGENT, LIMITED TIME, etc.)
- Look for unrealistic offers (free money, prizes, etc.)
- Identify suspicious links or requests for personal information
- Note any pressure tactics or threats

Step 2: Identify legitimate indicators
- Professional tone and grammar
- Expected communication (work, services you use)
- No requests for money or sensitive information
- Legitimate sender domain

Step 3: Weigh the evidence
- Count spam indicators vs legitimate indicators
- Consider context and likelihood

Step 4: Make final classification

Please provide your analysis following these steps, then give your final classification.

Analysis:"""


# Mapping for easy access
PROMPT_TEMPLATES = {
    "zero_shot": zero_shot_prompt,
    "one_shot": one_shot_prompt,
    "few_shot": few_shot_prompt,
    "chain_of_thought": chain_of_thought_prompt
}
