# Contract Clause Reviewer

## 1. Context, User, Problem

This project is designed for business analysts or junior legal staff who need to quickly review contract clauses.

Manual contract review is time-consuming and requires legal expertise. Small risks or vague language can be easily missed.

---

## 2. Solution and Design

We built a simple AI-powered contract clause reviewer.

Workflow:
User input → Prompt → LLM → Structured output

Input:
- A contract clause

Output:
- Risk Level (Low / Medium / High)
- Explanation
- Suggested improvement

We use a prompt-based approach with a single LLM call.

---

## 3. Evaluation and Results

We tested the system on several sample clauses and compared it to a simple baseline.

Baseline:
- Manual reading or keyword-based judgment

Test Cases:

1. Liability clause with unclear responsibility  
→ AI flagged as High risk  

2. Termination clause with one-sided rights  
→ AI flagged as Medium/High risk  

3. Standard payment clause  
→ AI correctly labeled as Low risk  

Findings:
- The AI performs better at identifying vague or risky language
- The AI sometimes overestimates risk in safe clauses

---

## 4. Artifact Snapshot

Example Input:
"The company is not responsible for any damages."

Example Output:
- Risk Level: High  
- Explanation: This clause removes liability entirely  
- Suggestion: Add reasonable limitations instead of full exclusion  

(You can add a screenshot here if needed)

---

## 5. Setup

```bash
pip install -r requirements.txt

---

## 6. Usage

```bash
streamlit run app.py
