{\rtf1\ansi\ansicpg936\cocoartf2820
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 # Contract Clause Reviewer\
\
## 1. Context, User, Problem\
\
This project is designed for business analysts or junior legal staff who need to quickly review contract clauses.\
\
Manual contract review is time-consuming and requires legal expertise. Small risks or vague language can be easily missed.\
\
---\
\
## 2. Solution and Design\
\
We built a simple AI-powered contract clause reviewer.\
\
Workflow:\
User input \uc0\u8594  Prompt \u8594  LLM \u8594  Structured output\
\
Input:\
- A contract clause\
\
Output:\
- Risk Level (Low / Medium / High)\
- Explanation\
- Suggested improvement\
\
We use a prompt-based approach with a single LLM call.\
\
---\
\
## 3. Evaluation and Results\
\
We tested the system on several sample clauses and compared it to a simple baseline.\
\
Baseline:\
- Manual reading or keyword-based judgment\
\
Test Cases:\
\
1. Liability clause with unclear responsibility  \
\uc0\u8594  AI flagged as High risk  \
\
2. Termination clause with one-sided rights  \
\uc0\u8594  AI flagged as Medium/High risk  \
\
3. Standard payment clause  \
\uc0\u8594  AI correctly labeled as Low risk  \
\
Findings:\
- The AI performs better at identifying vague or risky language\
- The AI sometimes overestimates risk in safe clauses\
\
---\
\
## 4. Artifact Snapshot\
\
Example Input:\
"The company is not responsible for any damages."\
\
Example Output:\
- Risk Level: High  \
- Explanation: This clause removes liability entirely...  \
- Suggestion: Add reasonable limitations instead of full exclusion  \
\
(Add screenshot here if needed)\
\
---\
\
## 5. Setup\
\
```bash\
pip install -r requirements.txt}