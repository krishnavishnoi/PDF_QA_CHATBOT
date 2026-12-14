<div align="center">

# 📄 PDF Q&A Chatbot

### Chat with your PDF documents using Generative AI

Upload a PDF, ask questions and get AI-generated answers based on the document's content.

<br>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Framework-FF4B4B?logo=streamlit&logoColor=white)
![Gemini](https://img.shields.io/badge/Google-Gemini%202.5%20Flash-4285F4?logo=google)
![LangChain](https://img.shields.io/badge/LangChain-Document%20Processing-1C3C3C)
![FAISS](https://img.shields.io/badge/FAISS-Vector%20Search-0467DF)

</div>

---

## 📌 Overview

PDF Q&A Chatbot is an AI-powered document question-answering application built using Python, Streamlit, LangChain, FAISS and Google Gemini.

The application allows users to upload PDF documents and ask questions about their contents using natural language.

It implements a Retrieval-Augmented Generation (RAG) pipeline to extract document text, convert it into vector embeddings, retrieve relevant information and generate contextual answers using Google Gemini 2.5 Flash.

Instead of manually searching through lengthy documents, users can interact with their PDFs through a conversational interface.

## ✨ Features

- **PDF Upload:** Upload PDF documents directly through the Streamlit interface.
- **Text Extraction:** Extract document content using LangChain's PyPDFLoader.
- **Intelligent Text Chunking:** Split extracted text into smaller overlapping chunks.
- **Semantic Search:** Convert document chunks into numerical embeddings.
- **Vector Database:** Store and retrieve document embeddings using FAISS.
- **AI-Powered Question Answering:** Generate contextual answers using Google Gemini.
- **Context-Based Responses:** Instruct the LLM to answer using retrieved document content.
- **Debug Information:** Inspect document pages, generated chunks and processing information.

## 🧠 RAG Architecture

The application follows a Retrieval-Augmented Generation workflow.

```text
           ┌──────────────────────┐
           │      User            │
           │    Uploads PDF       │
           └──────────┬───────────┘
                      │
                      ▼
           ┌──────────────────────┐
           │    Streamlit UI      │
           │      app3.py         │
           └──────────┬───────────┘
                      │
                      ▼
           ┌──────────────────────┐
           │    PyPDFLoader       │
           │   Text Extraction    │
           └──────────┬───────────┘
                      │
                      ▼
           ┌──────────────────────┐
           │ Recursive Character  │
           │    Text Splitter     │
           │                      │
           │ Chunk Size: 500      │
           │ Overlap: 100         │
           └──────────┬───────────┘
                      │
                      ▼
           ┌──────────────────────┐
           │ HuggingFace          │
           │ Embeddings           │
           │ all-MiniLM-L6-v2     │
           └──────────┬───────────┘
                      │
                      ▼
           ┌──────────────────────┐
           │    FAISS Vector      │
           │       Store          │
           └──────────┬───────────┘
                      │
                      │
       ┌──────────────┘
       │
       ▼
┌──────────────────────┐
│    User Question     │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   FAISS Retriever    │
│  Relevant Chunks     │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Context Generation  │
│  Retrieved Chunks    │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   Google Gemini      │
│   2.5 Flash          │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   Generated Answer   │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│    Streamlit UI      │
└──────────────────────┘
```

## ⚙️ How It Works

### 1. PDF Upload

The user uploads a PDF document through the Streamlit file uploader.

### 2. Document Loading

`PyPDFLoader` extracts text from the uploaded PDF and preserves page metadata.

### 3. Text Chunking

`RecursiveCharacterTextSplitter` divides the extracted document into smaller chunks.

Current configuration:

- Chunk size: 500 characters
- Chunk overlap: 100 characters

### 4. Embedding Generation

The Hugging Face embedding model:

`sentence-transformers/all-MiniLM-L6-v2`

converts each text chunk into a numerical vector representation.

### 5. Vector Storage

FAISS stores the generated embeddings and enables efficient similarity-based retrieval.

### 6. Relevant Context Retrieval

When a user submits a question, the FAISS retriever searches for relevant document chunks.

### 7. Answer Generation

The retrieved chunks are combined into a context prompt and passed to Google Gemini 2.5 Flash.

The prompt instructs Gemini to answer using the provided context and respond with "Not found in PDF" when the answer is unavailable.

### 8. Display Results

The generated answer is displayed in the Streamlit interface.

An expandable debug section provides document and chunk information.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive web interface |
| Google Gemini 2.5 Flash | Natural-language answer generation |
| LangChain | Document processing and retrieval |
| PyPDFLoader | PDF text extraction |
| RecursiveCharacterTextSplitter | Text chunking |
| Hugging Face Embeddings | Vector embedding generation |
| all-MiniLM-L6-v2 | Sentence embedding model |
| FAISS | Vector similarity search |
| python-dotenv | Environment variable management |

## 📁 Project Structure

```text
PDF_QA_CHATBOT/
│
├── app3.py              # Main Streamlit application
├── requirements.txt     # Python dependencies (to be added)
├── .env                 # Gemini API configuration
├── .gitignore           # Git ignore rules
└── README.md            # Project documentation
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher.
- pip package manager.
- Google Gemini API key.
- Internet connection for Gemini API requests and initial embedding-model download.

### 1. Clone the Repository

```bash
git clone https://github.com/krishnavishnoi/PDF_QA_CHATBOT.git

cd PDF_QA_CHATBOT
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows CMD:**

```cmd
venv\Scripts\activate.bat
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

The current public repository does not contain a `requirements.txt` file.

Install the packages used by the application:

```bash
pip install streamlit google-generativeai langchain-text-splitters langchain-community sentence-transformers faiss-cpu python-dotenv pypdf
```

### 5. Configure Gemini API Key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

Get your API key from Google AI Studio.

**Never commit your `.env` file or expose your API key publicly.**

### 6. Run the Application

```bash
python -m streamlit run app3.py
```

Open the local Streamlit address:

```text
http://localhost:8501
```

## 💡 Example Usage

1. Launch the application.
2. Upload a PDF document.
3. Enter a question related to the uploaded document.
4. Click **Get Answer**.
5. View the AI-generated response.
6. Expand the Debug Info section to inspect extracted document information.

### Example Questions

```text
What is the main objective of this document?

Summarize the important points.

Explain the methodology discussed in the PDF.

What are the major conclusions?

What does the document say about [specific topic]?
```

## 🔐 Limitations

- The current implementation processes one uploaded PDF at a time.
- The document is processed again when the user submits a question.
- The vector store is created in memory and is not persisted between requests.
- Scanned PDFs may not work correctly because OCR is not implemented.
- The application does not currently provide polished page-level source citations.
- Gemini responses may occasionally contain inaccuracies.
- The application depends on Google Gemini API availability and usage quotas.
- Large PDFs may require additional processing time and memory.

## 🔮 Future Improvements

- Support multiple PDF uploads.
- Implement persistent FAISS vector storage.
- Add conversational chat history.
- Display source references and page numbers with answers.
- Add PDF summarization.
- Support DOCX and TXT documents.
- Improve retrieval using MMR and reranking.
- Add OCR support for scanned documents.
- Improve the user interface and document management.
- Deploy the application online.

## 👨‍💻 Author

**Krishna Vishnoi**

Computer Science & Engineering  
IIIT Bhubaneswar

- GitHub: [@krishnavishnoi](https://github.com/krishnavishnoi)
- LinkedIn: [Krishna Vishnoi](https://www.linkedin.com/in/krishna-vishnoi-353289420/)
- Email: krishnavishnoi2021@gmail.com

---

<div align="center">

**Built with Python, LangChain, FAISS and Google Gemini.**

⭐ If you find this project useful, consider giving it a star!

</div>
