# PDF QA Chatbot

An AI-powered PDF Question Answering chatbot that allows users to upload PDF documents and ask questions about their content.

The application uses document processing, embeddings, vector search, and Generative AI to retrieve relevant information from PDFs and generate answers.

## 🚀 Features

* 📄 Upload PDF documents
* 💬 Ask questions about uploaded PDFs
* 🔎 Semantic document search
* 🤖 AI-generated answers
* 🧩 PDF text extraction and chunking
* 🔢 Vector embeddings
* ⚡ FAISS-based similarity search
* 🌐 Streamlit web interface

## 🛠️ Tech Stack

* **Python**
* **Streamlit** – Web application
* **LangChain** – Document processing and AI workflow
* **PyPDFLoader** – PDF loading
* **RecursiveCharacterTextSplitter** – Text chunking
* **HuggingFace Embeddings** – Text embeddings
* **FAISS** – Vector similarity search
* **Google Gemini API** – Generative AI
* **python-dotenv** – Environment variables

## 🧠 Architecture

```text
PDF Upload
     ↓
PDF Text Extraction
     ↓
Text Splitting
     ↓
Text Embeddings
     ↓
FAISS Vector Database
     ↓
User Question
     ↓
Similarity Search
     ↓
Relevant Documents
     ↓
Gemini AI
     ↓
Generated Answer
```

## 📁 Project Structure

```text
PDF_QA_CHATBOT/
│
├── app3.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/PDF_QA_CHATBOT.git
cd PDF_QA_CHATBOT
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file:

```text
GOOGLE_API_KEY=your_api_key_here
```

Never hardcode your API key inside Python files or commit `.env` to GitHub.

### 5. Run the application

```bash
streamlit run app3.py
```

## 🔍 How It Works

### 1. PDF Upload

The user uploads a PDF through the Streamlit interface.

### 2. Text Extraction

`PyPDFLoader` extracts the text from the document.

### 3. Text Splitting

The extracted content is divided into smaller chunks using `RecursiveCharacterTextSplitter`.

### 4. Embeddings

Each text chunk is converted into a numerical vector using HuggingFace embeddings.

### 5. Vector Search

FAISS stores the embeddings and performs similarity searches.

### 6. Question Answering

When the user asks a question, the application retrieves relevant chunks and provides them to the Generative AI model to generate an answer.

## 🎯 Objective

The objective of this project is to demonstrate how Retrieval-Augmented Generation (RAG) can be used to build an intelligent question-answering system over user-provided PDF documents.

## 🔮 Future Improvements

* Support multiple PDF files
* Add chat history
* Display source pages for answers
* Improve document retrieval
* Add document summarization
* Add support for DOCX and TXT files
* Add conversational memory
* Deploy the application online

## 👨‍💻 Author

**Krishna Vishnoi**

GitHub: https://github.com/krishnavishnoi
