import streamlit as st
import tempfile
import google.generativeai as genai
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import os
from dotenv import load_dotenv
import google.generativeai as genai
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="PDF Q&A Chatbot (Gemini)",
    page_icon="📄",
    layout="wide"
)

st.title("📄 PDF Question Answering Chatbot (Gemini)")
st.write("Upload a PDF and ask questions about it!")

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.header("Upload Document")
    uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])

# ---------------- INPUT ----------------
st.header("Ask a Question")
question = st.text_input("Enter your question:")

# ---------------- MAIN LOGIC ----------------
if st.button("Get Answer"):

    if uploaded_file is None:
        st.warning("Please upload a PDF first.")

    elif question.strip() == "":
        st.warning("Please enter a question.")

    else:
        # ---------------- SAVE PDF TEMP ----------------
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
            temp_file.write(uploaded_file.read())
            temp_pdf_path = temp_file.name

        # ---------------- LOAD PDF ----------------
        loader = PyPDFLoader(temp_pdf_path)
        documents = loader.load()

        # ---------------- SPLIT INTO CHUNKS ----------------
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )
        chunks = text_splitter.split_documents(documents)

        # ---------------- EMBEDDINGS ----------------
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        vectorstore = FAISS.from_documents(chunks, embeddings)

        # ---------------- RETRIEVAL ----------------
        retriever = vectorstore.as_retriever()
        docs = retriever.invoke(question)

        # ---------------- BUILD CONTEXT ----------------
        context = "\n\n".join([doc.page_content[:800] for doc in docs])

        # ---------------- GEMINI PROMPT ----------------
        final_prompt = f"""
You are a helpful assistant. Answer ONLY using the context below.

If the answer is not in the context, say "Not found in PDF".

Context:
{context}

Question:
{question}

Answer clearly and concisely:
"""

        # ---------------- GEMINI CALL ----------------
        response = model.generate_content(final_prompt)
        answer = response.text

        # ---------------- OUTPUT ----------------
        st.subheader("🤖 Answer")
        st.write(answer)

        # ---------------- DEBUG INFO ----------------
        with st.expander("📄 Debug Info"):
            st.write("Total Pages:", len(documents))
            st.write("Total Chunks:", len(chunks))
            st.write("First Page Preview:")
            st.write(documents[0].page_content)
            st.write("First Chunk Preview:")
            st.write(chunks[0].page_content)
