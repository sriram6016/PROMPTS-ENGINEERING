"""
Experiment Runner for Prompt Engineering Comparison
Runs all prompt types and evaluates performance
"""

from spam_detection_dataset import EMAILS
from prompt_templates import PROMPT_TEMPLATES
from openai_client import SpamDetectionClient
import time


def run_experiment(api_key, model="gpt-3.5-turbo"):
    """
    Run complete experiment comparing all prompt types
    
    Args:
        api_key: OpenAI API key
        model: Model to use
    
    Returns:
        tuple: (detailed_results, summary_metrics)
    """
    client = SpamDetectionClient(api_key=api_key, model=model)
    
    results = {
        "zero_shot": [],
        "one_shot": [],
        "few_shot": [],
        "chain_of_thought": []
    }
    
    print("=" * 80)
    print("STARTING EMAIL SPAM DETECTION EXPERIMENT")
    print("=" * 80)
    print(f"Model: {model}")
    print(f"Total Emails: {len(EMAILS)}")
    print(f"Prompt Types: {len(PROMPT_TEMPLATES)}")
    print("=" * 80)
    
    # Run each prompt type on all emails
    for prompt_type, prompt_func in PROMPT_TEMPLATES.items():
        print(f"\n🔄 Running {prompt_type.upper()} prompts...")
        
        for email in EMAILS:
            print(f"  Processing Email #{email['id']}: {email['subject'][:50]}...")
            
            # Generate prompt
            prompt = prompt_func(email)
            
            # Get classification
            result = client.classify_email(prompt)
            
            # Extract classification
            predicted_label = client.extract_classification(result['response'])
            
            # Check if correct
            is_correct = (predicted_label == email['ground_truth'])
            
            # Store result
            results[prompt_type].append({
                "email_id": email['id'],
                "subject": email['subject'],
                "ground_truth": email['ground_truth'],
                "predicted": predicted_label,
                "correct": is_correct,
                "response": result['response'],
                "tokens": result['tokens'],
                "latency": result['latency'],
                "category": email['category']
            })
            
            # Small delay to avoid rate limits
            time.sleep(0.5)
    
    # Calculate summary metrics
    summary = calculate_summary(results)
    
    return results, summary


def calculate_summary(results):
    """
    Calculate accuracy and performance metrics for each prompt type
    
    Args:
        results: Dictionary of results by prompt type
    
    Returns:
        dict: Summary metrics
    """
    summary = {}
    
    for prompt_type, prompt_results in results.items():
        total = len(prompt_results)
        correct = sum(1 for r in prompt_results if r['correct'])
        accuracy = (correct / total * 100) if total > 0 else 0
        
        avg_tokens = sum(r['tokens'] for r in prompt_results) / total if total > 0 else 0
        avg_latency = sum(r['latency'] for r in prompt_results) / total if total > 0 else 0
        
        # Category-wise accuracy
        categories = {}
        for category in ['clear_spam', 'clear_legitimate', 'borderline']:
            cat_results = [r for r in prompt_results if r['category'] == category]
            if cat_results:
                cat_correct = sum(1 for r in cat_results if r['correct'])
                categories[category] = round(cat_correct / len(cat_results) * 100, 1)
        
        summary[prompt_type] = {
            "accuracy": round(accuracy, 1),
            "correct": correct,
            "total": total,
            "avg_tokens": round(avg_tokens, 1),
            "avg_latency": round(avg_latency, 3),
            "category_accuracy": categories
        }
    
    return summary


def print_results(results, summary):
    """
    Print formatted results and analysis
    """
    print("\n" + "=" * 80)
    print("EXPERIMENT RESULTS")
    print("=" * 80)
    
    # Summary table
    print("\n📊 OVERALL PERFORMANCE COMPARISON")
    print("-" * 80)
    print(f"{'Prompt Type':<20} {'Accuracy':<12} {'Avg Tokens':<15} {'Avg Latency (s)':<15}")
    print("-" * 80)
    
    for prompt_type, metrics in summary.items():
        print(f"{prompt_type:<20} {metrics['accuracy']:>6.1f}%     "
              f"{metrics['avg_tokens']:>8.1f}        {metrics['avg_latency']:>8.3f}")
    
    print("-" * 80)
    
    # Category-wise performance
    print("\n📈 CATEGORY-WISE ACCURACY")
    print("-" * 80)
    print(f"{'Prompt Type':<20} {'Clear Spam':<15} {'Legitimate':<15} {'Borderline':<15}")
    print("-" * 80)
    
    for prompt_type, metrics in summary.items():
        cat_acc = metrics['category_accuracy']
        print(f"{prompt_type:<20} "
              f"{cat_acc.get('clear_spam', 0):>8.1f}%      "
              f"{cat_acc.get('clear_legitimate', 0):>8.1f}%      "
              f"{cat_acc.get('borderline', 0):>8.1f}%")
    
    print("-" * 80)
