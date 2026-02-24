"""
Main Script for Google Colab - Email Spam Detection with Prompt Engineering
Complete academic project for comparing prompt engineering techniques
"""

# Installation cell (run first in Colab)
# !pip install openai pandas tabulate

import os
import pandas as pd
from tabulate import tabulate
from experiment_runner import run_experiment, print_results
from spam_detection_dataset import EMAILS


def main():
    """
    Main execution function for the experiment
    """
    print("""
    ╔══════════════════════════════════════════════════════════════════════════╗
    ║                                                                          ║
    ║        EMAIL SPAM DETECTION USING PROMPT ENGINEERING                    ║
    ║        Academic Project - NLP & Prompt Engineering                      ║
    ║                                                                          ║
    ╚══════════════════════════════════════════════════════════════════════════╝
    """)
    
    # Get API key
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        print("⚠️  OpenAI API key not found in environment variables.")
        print("Please set it using: os.environ['OPENAI_API_KEY'] = 'your-key-here'")
        api_key = input("Enter your OpenAI API key: ").strip()
        os.environ["OPENAI_API_KEY"] = api_key
    
    # Choose model
    model = "gpt-3.5-turbo"  # Can change to "gpt-4" for better results
    
    print(f"\n✅ Using model: {model}")
    print(f"✅ Dataset size: {len(EMAILS)} emails")
    
    # Run experiment
    results, summary = run_experiment(api_key, model)
    
    # Print results
    print_results(results, summary)
    
    # Generate detailed analysis
    print_detailed_analysis(results, summary)
    
    # Export results
    export_results(results, summary)
    
    print("\n✅ Experiment completed successfully!")
    print("📁 Results exported to CSV files")
    
    return results, summary


def print_detailed_analysis(results, summary):
    """
    Print detailed analysis and insights
    """
    print("\n" + "=" * 80)
    print("DETAILED ANALYSIS & INSIGHTS")
    print("=" * 80)
    
    print("\n🔍 KEY FINDINGS:\n")
    
    # Find best performing prompt
    best_prompt = max(summary.items(), key=lambda x: x[1]['accuracy'])
    worst_prompt = min(summary.items(), key=lambda x: x[1]['accuracy'])
    
    print(f"1. Best Performing: {best_prompt[0].upper()}")
    print(f"   - Accuracy: {best_prompt[1]['accuracy']}%")
    print(f"   - This approach works best because it provides {get_prompt_explanation(best_prompt[0])}")
    
    print(f"\n2. Lowest Performing: {worst_prompt[0].upper()}")
    print(f"   - Accuracy: {worst_prompt[1]['accuracy']}%")
    print(f"   - Limitations: {get_limitation_explanation(worst_prompt[0])}")
    
    print("\n3. Borderline Cases Analysis:")
    print("   - These are the most challenging emails to classify")
    print("   - Include promotional emails and legitimate requests with urgency")
    print("   - Chain-of-thought typically performs best on these cases")
    
    print("\n4. Token Efficiency:")
    most_efficient = min(summary.items(), key=lambda x: x[1]['avg_tokens'])
    print(f"   - Most efficient: {most_efficient[0]} ({most_efficient[1]['avg_tokens']} tokens avg)")
    print(f"   - Trade-off between accuracy and cost must be considered")
    
    print("\n" + "=" * 80)
    print("ETHICAL CONSIDERATIONS & RISKS")
    print("=" * 80)
    
    print("""
⚠️  FALSE POSITIVES (Legitimate emails marked as spam):
   - Risk: Important emails (job offers, password resets) may be missed
   - Impact: User frustration, missed opportunities
   - Mitigation: Use higher confidence thresholds, allow user feedback

⚠️  FALSE NEGATIVES (Spam emails marked as legitimate):
   - Risk: Phishing attacks, scams reach users
   - Impact: Financial loss, data breaches, security compromises
   - Mitigation: Multi-layer detection, user education

⚠️  BIAS CONCERNS:
   - Promotional emails from legitimate businesses may be over-classified as spam
   - Cultural differences in communication style may affect classification
   - Model trained primarily on English may perform poorly on other languages

⚠️  PRIVACY:
   - Email content analysis raises privacy concerns
   - Must ensure data is not stored or used for training without consent
   - Compliance with GDPR, CCPA, and other regulations required
    """)


def get_prompt_explanation(prompt_type):
    """Get explanation for why a prompt type works well"""
    explanations = {
        "zero_shot": "clear task definition and leverages pre-trained knowledge",
        "one_shot": "a concrete example that guides the model's reasoning",
        "few_shot": "multiple examples that establish clear patterns",
        "chain_of_thought": "step-by-step reasoning that improves transparency and accuracy"
    }
    return explanations.get(prompt_type, "structured approach")


def get_limitation_explanation(prompt_type):
    """Get explanation for prompt type limitations"""
    limitations = {
        "zero_shot": "No examples provided, relies solely on pre-trained knowledge which may be inconsistent",
        "one_shot": "Single example may not cover diverse spam patterns",
        "few_shot": "Requires more tokens and may still miss edge cases",
        "chain_of_thought": "More verbose, higher token cost, slower response time"
    }
    return limitations.get(prompt_type, "May not handle all edge cases")


def export_results(results, summary):
    """
    Export results to CSV files for further analysis
    """
    # Summary DataFrame
    summary_df = pd.DataFrame(summary).T
    summary_df.to_csv("spam_detection_summary.csv")
    print("\n📊 Summary exported to: spam_detection_summary.csv")
    
    # Detailed results
    for prompt_type, prompt_results in results.items():
        df = pd.DataFrame(prompt_results)
        filename = f"spam_detection_{prompt_type}_detailed.csv"
        df.to_csv(filename, index=False)
        print(f"📊 {prompt_type} details exported to: {filename}")


# For Google Colab execution
if __name__ == "__main__":
    results, summary = main()
