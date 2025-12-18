import streamlit as st
import requests

st.title("AI SQL AGENT", help ="Write your query in natural language and App will fetch the data from the database")
st.badge("Made using LangChain", color="blue")

query = st.text_input("Enter your Query")

if st.button("Ask"):
    response = requests.post("http://127.0.0.1:5000/query",json={"query": query})
    if response.status_code == 200:
        answer = response.json()["response"]
        st.success("Answer")
        st.write(answer)
    else:
        st.error("Error")