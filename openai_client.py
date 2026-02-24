"""
OpenAI API Client for Email Spam Detection
Handles API calls and response parsing
"""

import os
import time
from openai import OpenAI


class SpamDetectionClient:
    """
    Client for interacting with OpenAI API for spam detection
    """
    
    def __init__(self, api_key=None, model="gpt-3.5-turbo"):
        """
        Initialize OpenAI client
        
        Args:
            api_key: OpenAI API key (if None, reads from environment)
            model: Model to use for classification
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key not provided")
        
        self.client = OpenAI(api_key=self.api_key)
        self.model = model
    
    def classify_email(self, prompt, temperature=0.0):
        """
        Send prompt to OpenAI and get classification
        
        Args:
            prompt: The formatted prompt string
            temperature: Sampling temperature (0 = deterministic)
        
        Returns:
            dict: Contains response text, tokens used, and latency
        """
        start_time = time.time()
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert email security analyst specializing in spam detection."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=temperature,
                max_tokens=500
            )
            
            latency = time.time() - start_time
            
            return {
                "response": response.choices[0].message.content.strip(),
                "tokens": response.usage.total_tokens,
                "latency": round(latency, 3),
                "model": self.model
            }
        
        except Exception as e:
            return {
                "response": f"Error: {str(e)}",
                "tokens": 0,
                "latency": 0,
                "model": self.model,
                "error": True
            }
    
    def extract_classification(self, response_text):
        """
        Extract classification label from model response
        
        Args:
            response_text: Raw response from model
        
        Returns:
            str: "Spam" or "Not Spam" or "Unknown"
        """
        response_lower = response_text.lower()
        
        # Check for explicit classification
        if "classification: spam" in response_lower or "classification:spam" in response_lower:
            return "Spam"
        if "classification: not spam" in response_lower or "classification:not spam" in response_lower:
            return "Not Spam"
        
        # Check for spam indicators in response
        spam_keywords = ["spam", "malicious", "phishing", "scam", "fraudulent"]
        not_spam_keywords = ["not spam", "legitimate", "genuine", "safe", "authentic"]
        
        # Count occurrences
        spam_count = sum(1 for keyword in spam_keywords if keyword in response_lower)
        not_spam_count = sum(1 for keyword in not_spam_keywords if keyword in response_lower)
        
        if spam_count > not_spam_count:
            return "Spam"
        elif not_spam_count > spam_count:
            return "Not Spam"
        else:
            return "Unknown"
