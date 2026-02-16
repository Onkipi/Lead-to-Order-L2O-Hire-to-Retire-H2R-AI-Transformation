import streamlit as st
import requests

st.title("Enterprise AI Copilot")

user_query = st.text_input("Ask your question")

if st.button("Submit"):
    if user_query:
        response = requests.post(
            "http://backend:8000/l2o/query",
            json={"query": user_query}
        )
        st.write(response.json())
    else:
        st.warning("Please enter a question")
