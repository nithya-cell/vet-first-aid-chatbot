import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# -----------------------------
# 🔑 API KEY
# -----------------------------
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    st.error("❌ OPENAI_API_KEY not found in .env file")
    st.stop()

# -----------------------------
# Imports (UPDATED)
# -----------------------------
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS

from langchain_text_splitters import CharacterTextSplitter
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import RetrievalQA

from langchain_openai import OpenAIEmbeddings, ChatOpenAI   # ✅ FIXED

# -----------------------------
# 📚 Load PDF
# -----------------------------
@st.cache_resource
def load_docs():
    loader = PyPDFLoader("veterinary_guide.pdf")
    documents = loader.load()

    splitter = CharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    return splitter.split_documents(documents)

# -----------------------------
# 🧠 Vector DB
# -----------------------------
@st.cache_resource
def create_vectorstore(docs):
    embeddings = OpenAIEmbeddings(api_key=api_key)   # ✅ FIXED
    return FAISS.from_documents(docs, embeddings)

# -----------------------------
# 🤖 RAG Chain
# -----------------------------
@st.cache_resource
def create_chain(vectorstore):

    prompt = PromptTemplate(
        template="""
You are a veterinary first aid assistant.

Rules:
- Give only basic first aid advice
- Do NOT give advanced treatment or surgery
- Keep answers simple and clear
- Always say: Consult a veterinarian as soon as possible

Context:
{context}

Question:
{question}

Answer:
""",
        input_variables=["context", "question"]
    )

    llm = ChatOpenAI(
        model="gpt-4o-mini",   # ✅ FIXED param name
        temperature=0,
        api_key=api_key       # ✅ FIXED
    )

    chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=vectorstore.as_retriever(),
        chain_type="stuff",
        chain_type_kwargs={"prompt": prompt}
    )

    return chain