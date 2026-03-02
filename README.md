# Python Code Reviewer

## What is this?

Structured Python Code Review Agent is a tool that analyzes Python files using deterministic software metrics and enhances the results with AI-generated feedback.

Instead of relying only on an LLM for subjective code review, this project:

- Extracts real static metrics (complexity, maintainability, size)
- Calculates a structured maintainability score (1–10,000)
- Uses Gemini AI to generate human-readable improvement suggestions
- Produces measurable, reproducible results

---

## Why?

Most developers paste code into AI tools and receive:

- Unstructured feedback  
- No measurable score  
- No deterministic evaluation  
- Inconsistent results  

This project solves that by:

- Applying static analysis first (AST + Radon)
- Computing transparent quality metrics
- Generating a maintainability score
- Enhancing the result with AI explanation

This makes the review process structured, measurable, and engineering-focused.

---

## How to install?

<<<<<<< HEAD
### 1. Clone the repository

```bash
git clone https://github.com/your-username/code-review-agent.git
cd code-review-agent
```
=======
### 1️. Clone the repository
'''bash'''
git clone https://github.com/Saiyyam24/python_code_reviewer.git
>>>>>>> 6e1e7838dd0d2d7f70e69e1ec0fa7f9a7db185fe

### 2. Create python environment

```bash
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
.venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create .env file

```bash
GEMINI_API_KEY=your_api_key_here
```

## How to use?

```bash
python main.py path/to/your/code.py
```

## Example Output 
Code Analysis Feedback:
Function Count: 5
Average Complexity: 4.2
Maintainability Index: 78.5
Total Lines: 120

Calculated Metric Score: 8120 / 10000

Code Review Feedback:
- Functions are moderately complex.
- Consider reducing nested conditions.
- Add docstrings for clarity.
- Break large functions into smaller units.
