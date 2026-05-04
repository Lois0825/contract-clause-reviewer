import streamlit as st
from openai import OpenAI

client = OpenAI()

st.title("Contract Clause Reviewer")

st.write("Paste a contract clause and get risk analysis.")

clause = st.text_area("Contract Clause:")

if st.button("Review"):
    if clause.strip() == "":
        st.warning("Please enter a clause.")
    else:
        prompt = f"""
You are a legal assistant reviewing contract clauses.

Analyze the clause and return:
1. Risk Level (Low / Medium / High)
2. Explanation
3. Suggested improvement

Clause:
{clause}
"""

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[{"role": "user", "content": prompt}],
        )

        st.write(response.choices[0].message.content)