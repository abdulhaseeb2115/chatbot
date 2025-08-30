import os
import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
# For OpenAI LLM Call
from langchain_openai import ChatOpenAI
# For Local LLM Call
# from langchain_community.llms import Ollama


load_dotenv()

# Environment Variables
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["LANGSMITH_PROJECT"] = os.getenv("LANGSMITH_PROJECT")
os.environ["LANGSMITH_TRACING"] = os.getenv("LANGSMITH_TRACING")
os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGSMITH_API_KEY")
os.environ["LANGSMITH_ENDPOINT"] = os.getenv("LANGSMITH_ENDPOINT")

# Chatbot
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("user", "{question}"),
]) 

# Streamlit App
st.title("Chatbot")
input_text = st.text_input("Enter your question:")

# For Local LLM Call
# llm = Ollama(model="gemma3:1b")

# OPENAI LLM Call
llm = ChatOpenAI(model="gpt-4o-mini")
output_parser = StrOutputParser()

# Chain
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({"question": input_text}))
