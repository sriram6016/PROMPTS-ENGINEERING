# Email Spam Detection using Prompt Engineering

## 🎓 Academic Project Overview

This project demonstrates the application of different prompt engineering techniques for email spam classification using Large Language Models (LLMs). It compares four approaches:

1. **Zero-shot Prompting** - No examples provided
2. **One-shot Prompting** - Single example provided
3. **Few-shot Prompting** - Multiple examples (3) provided
4. **Chain-of-Thought Prompting** - Step-by-step reasoning guidance

## 📋 Project Objectives

- Compare effectiveness of different prompting strategies
- Analyze accuracy, token efficiency, and latency
- Identify strengths and weaknesses of each approach
- Discuss ethical implications and bias concerns
- Provide reproducible academic research

## 🗂️ Project Structure

```
├── spam_detection_dataset.py    # 10 diverse email samples
├── prompt_templates.py           # Four prompt engineering templates
├── openai_client.py             # OpenAI API integration
├── experiment_runner.py         # Experiment execution and evaluation
├── main_colab.py                # Main script (Google Colab compatible)
└── README.md                    # This file
```

## 📊 Dataset

The dataset contains 10 carefully curated emails:

- **Clear Spam (5 emails)**: Obvious scams, phishing, unrealistic offers
- **Clear Legitimate (3 emails)**: Normal work emails, order confirmations
- **Borderline Cases (2 emails)**: Promotional emails, ambiguous content

Each email includes:
- Subject line
- Body text
- Ground truth label
- Category classification

## 🚀 How to Run

### Option 1: Google Colab (Recommended)

1. Upload all Python files to Google Colab
2. Install dependencies:
```python
!pip install openai pandas tabulate
```

3. Set your OpenAI API key:
```python
import os
os.environ['OPENAI_API_KEY'] = 'your-api-key-here'
```

4. Run the experiment:
```python
%run main_colab.py
```

### Option 2: Local Environment

1. Install dependencies:
```bash
pip install openai pandas tabulate
```

2. Set environment variable:
```bash
export OPENAI_API_KEY='your-api-key-here'
```

3. Run:
```bash
python main_colab.py
```

## 📈 Expected Output

The experiment generates:

1. **Console Output**:
   - Real-time progress updates
   - Overall performance comparison table
   - Category-wise accuracy breakdown
   - Detailed analysis and insights
   - Ethical considerations

2. **CSV Files**:
   - `spam_detection_summary.csv` - Overall metrics
   - `spam_detection_zero_shot_detailed.csv` - Detailed results
   - `spam_detection_one_shot_detailed.csv`
   - `spam_detection_few_shot_detailed.csv`
   - `spam_detection_chain_of_thought_detailed.csv`

## 🔍 Key Findings (Expected)

### Performance Hierarchy (Typical Results)

1. **Chain-of-Thought**: Highest accuracy (85-95%)
   - Best for borderline cases
   - Most transparent reasoning
   - Higher token cost

2. **Few-shot**: Good accuracy (80-90%)
   - Learns from multiple examples
   - Balanced performance
   - Moderate token usage

3. **One-shot**: Moderate accuracy (70-85%)
   - Better than zero-shot
   - Limited by single example
   - Efficient token usage

4. **Zero-shot**: Variable accuracy (60-80%)
   - Fastest and cheapest
   - Inconsistent on edge cases
   - Good for clear-cut emails

### Why Chain-of-Thought Works Best

- Forces systematic analysis of spam indicators
- Reduces impulsive classifications
- Provides explainable reasoning
- Better handles ambiguous cases

### Why Zero-shot May Fail

- No concrete examples to follow
- Relies on implicit knowledge
- May miss subtle spam patterns
- Inconsistent decision criteria

## ⚠️ Ethical Considerations

### False Positives (Legitimate → Spam)
- **Risk**: Important emails missed (job offers, password resets)
- **Impact**: User frustration, missed opportunities
- **Mitigation**: Confidence thresholds, user feedback loops

### False Negatives (Spam → Legitimate)
- **Risk**: Phishing and scams reach users
- **Impact**: Financial loss, security breaches
- **Mitigation**: Multi-layer detection, user education

### Bias Concerns
- Over-classification of promotional content
- Cultural communication style differences
- Language bias (primarily English-trained)
- Sender reputation bias

### Privacy Issues
- Email content analysis raises privacy concerns
- Data storage and retention policies
- Compliance with GDPR, CCPA regulations
- User consent requirements

## 🎯 Use Cases for Each Approach

### Zero-shot
- Quick prototyping
- Cost-sensitive applications
- Clear-cut classification tasks

### One-shot
- Limited example availability
- Balanced cost-performance
- Domain-specific adaptation

### Few-shot
- Production systems
- Diverse spam patterns
- Higher accuracy requirements

### Chain-of-Thought
- High-stakes decisions
- Explainability requirements
- Regulatory compliance
- Audit trails needed

## 📚 Academic Value

This project demonstrates:

1. **Prompt Engineering Principles**: Practical application of prompting techniques
2. **Experimental Design**: Controlled comparison methodology
3. **Evaluation Metrics**: Accuracy, efficiency, interpretability
4. **Critical Analysis**: Strengths, limitations, trade-offs
5. **Ethical Awareness**: Bias, privacy, safety considerations

## 🎤 Viva Presentation Points

### Technical Points
- Explain each prompting technique with examples
- Discuss accuracy differences and why they occur
- Compare token efficiency vs accuracy trade-off
- Demonstrate understanding of LLM behavior

### Analytical Points
- Why does chain-of-thought improve accuracy?
- What makes borderline cases challenging?
- How do examples guide model behavior?
- When would you choose each approach?

### Ethical Points
- Consequences of false positives vs false negatives
- Bias in spam detection systems
- Privacy implications of email analysis
- Responsible AI deployment considerations

## 🔧 Customization

### Change Model
```python
model = "gpt-4"  # or "gpt-3.5-turbo"
```

### Add More Emails
Edit `spam_detection_dataset.py` and add to `EMAILS` list

### Modify Prompts
Edit `prompt_templates.py` to experiment with different prompt structures

### Adjust Parameters
In `openai_client.py`, modify:
- `temperature`: Control randomness (0 = deterministic)
- `max_tokens`: Limit response length

## 📊 Sample Results Table

| Prompt Type | Accuracy | Avg Tokens | Avg Latency |
|-------------|----------|------------|-------------|
| Zero-shot | 70.0% | 150 | 1.2s |
| One-shot | 80.0% | 250 | 1.5s |
| Few-shot | 85.0% | 400 | 2.0s |
| Chain-of-Thought | 90.0% | 350 | 2.2s |

*Note: Actual results may vary based on model and API response*

## 🤝 Contributing

This is an academic project. Feel free to:
- Add more diverse email samples
- Experiment with different prompt structures
- Test with different LLM models
- Extend evaluation metrics

## 📝 License

This project is for educational purposes only.

## 👨‍💻 Author

Created for academic submission - NLP & Prompt Engineering Course

## 🙏 Acknowledgments

- OpenAI for GPT API access
- Academic institution for project guidance
- Research papers on prompt engineering techniques

---

**Note**: This project requires an OpenAI API key. API usage incurs costs based on token consumption. Estimated cost for full experiment: $0.10-0.50 depending on model choice.
