# 📚 DocuMind AI
### AI Document Intelligence & Enterprise Knowledge Assistant

DocuMind AI is an AI-powered document intelligence platform that allows users to upload multiple PDF documents and interact with their content using natural language questions.

Built using **Retrieval-Augmented Generation (RAG)**, it retrieves relevant information from uploaded documents and generates contextual, source-backed answers using an LLM.

## ✨ Key Features

- **Multiple PDF Upload:** Upload and process multiple PDF documents.
- **Text Extraction:** Extract text and page information from PDF files.
- **Text Chunking:** Split documents into smaller chunks for efficient retrieval.
- **Semantic Search:** Find relevant information using vector embeddings.
- **Vector Database:** Store and retrieve document embeddings using ChromaDB.
- **AI Question Answering:** Ask questions and receive context-based answers.
- **Source References:** Display source document names and page numbers.
- **Relevance Filtering:** Filter less relevant retrieved chunks.
- **PDF Summarization:** Generate summaries of uploaded documents.
- **Document Selection:** Search only the currently selected and processed PDFs.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | User interface |
| PyMuPDF | PDF text extraction |
| LangChain | Text splitting |
| Sentence Transformers | Text embeddings |
| ChromaDB | Vector storage |
| Groq API | LLM-powered responses |
| RAG | Context-based question answering |

## 🔄 Application Workflow

```text
       PDF Upload
            ↓
      Text Extraction
            ↓
       Text Chunking
            ↓
      Generate Embeddings
            ↓
       ChromaDB Storage
            ↓
       Semantic Retrieval
            ↓
       Context Creation
            ↓
         Groq LLM
            ↓
    Answer with Sources
```

## 📂 Project Structure

```text
enterprise-knowledge-assistant/
│
├── backend/
│   └── services/
│       ├── document_processor.py
│       ├── chunking.py
│       ├── embeddings.py
│       ├── vector_store.py
│       ├── retriever.py
│       ├── rag_pipeline.py
│       └── summarizer.py
│
├── frontend/
│   └── app.py
│
├── documents/
├── vectorstore/
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/aditirgojare/DocuMind-AI.git
cd DocuMind-AI
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the environment (Windows)**

```bash
.venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Configure your Groq API key**

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

**6. Run the application**

```bash
streamlit run frontend/app.py
```

## 🚀 Future Enhancements

- Support for additional document formats.
- Improved document comparison and retrieval.
- User authentication and role-based document access.
- Advanced enterprise knowledge management features.

## 👩‍💻 Developed By

**Aditi Ravindra Gojare**

AI/ML | Python | Machine Learning | Generative AI

GitHub: https://github.com/aditirgojare

---

⭐ If you find this project interesting, consider giving the repository a star!