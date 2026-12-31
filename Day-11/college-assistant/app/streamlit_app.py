import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

from retrieval import get_context

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

st.set_page_config(page_title="Sri Vasavi Engineering College Assistant", page_icon="🎓",
                   layout="centered")
st.title("🎓 Sri Vasavi Engineering College Assistant")
st.write("Ask questions about college courses, fees, admissions and facilities.")

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    st.error("Groq API key not found. Please configure your .env file.")
    st.stop()

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0, api_key=api_key)

prompt = ChatPromptTemplate.from_template(
    """You are a College Assistant chatbot.
Answer questions only using the provided college context.
If the answer is not available in the context, respond: "Mujhe Nahi Pata".

College Context:
{context}

Student Question:
{question}

Answer:"""
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask your college question...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching college documents..."):
            try:
                context, sources = get_context(question)
                if not context.strip():
                    answer = "Mujhe Nahi Pata"
                else:
                    response = (prompt | llm).invoke(
                        {"context": context, "question": question}
                    )
                    answer = response.content

                if "Mujhe Nahi Pata" not in answer and sources:
                    answer += "\n\n*Sources: " + ", ".join(sources) + "*"

                st.markdown(answer)
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )
            except Exception as e:
                st.error(f"Error: {e}")

if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
