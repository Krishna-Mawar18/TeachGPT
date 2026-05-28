# 📚 TeachGPT - Intelligent Question Bank RAG System

A powerful **Retrieval-Augmented Generation (RAG)** system that transforms educational documents into intelligent, queryable knowledge bases using cutting-edge LLMs and vector embeddings.

![Python](https://img.shields.io/badge/Python-3.14%2B-blue?style=flat-square&logo=python)
![LangChain](https://img.shields.io/badge/LangChain-Latest-green?style=flat-square)
![FastAPI](https://img.shields.io/badge/FastAPI-Modern-red?style=flat-square)

## ✨ Features

- 📄 **DOCX Document Processing** - Intelligently parse and extract structured content from Word documents
- 🔍 **Smart Semantic Search** - Find relevant questions using advanced vector embeddings via Hugging Face
- 🤖 **Multi-LLM Support** - Seamlessly switch between OpenAI, Google Generative AI, Groq, and Mistral
- 💾 **Vector Database Integration** - Store and retrieve embeddings using Chroma
- 🎯 **Structured Metadata** - Organize questions by unit and Bloom's taxonomy levels
- ⚡ **FastAPI Backend** - High-performance REST API for querying your knowledge base
- 🎨 **Streamlit UI** - Beautiful, interactive web interface for exploration
- 🔗 **LangGraph Support** - Build complex multi-step agentic workflows

## 🚀 Quick Start

### Prerequisites

- Python 3.14+
- UV package manager (recommended) or pip
- API keys for your chosen LLM provider (OpenAI, Google, Groq, or Mistral)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd TeachGPT
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   # or with UV:
   uv sync
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   Add your API keys to `.env`:
   ```
   OPENAI_API_KEY=your_key_here
   GOOGLE_API_KEY=your_key_here
   GROQ_API_KEY=your_key_here
   MISTRAL_API_KEY=your_key_here
   ```

4. **Place your DOCX file**
   - Add your question bank document as `QB.docx` in the project root

5. **Run the application**
   ```bash
   python main.py
   ```

## 📖 How It Works

### 1. Document Processing
```
QB.docx → Extract Units → Parse Questions → Extract Metadata → Create Chunks
```

The system intelligently:
- Identifies units (Unit I, Unit II, etc.)
- Extracts individual questions with their Bloom's taxonomy levels
- Preserves structural metadata for better retrieval

### 2. Embedding & Vectorization
- Uses Hugging Face embeddings to convert text into semantic vectors
- Stores vectors in Chroma for fast similarity search

### 3. Retrieval & Generation
- Queries match against stored embeddings
- Retrieved context feeds into your chosen LLM
- LLM generates answers using RAG approach

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| **Framework** | LangChain & LangGraph |
| **LLM Providers** | OpenAI, Google Generative AI, Groq, Mistral |
| **Embeddings** | Hugging Face Transformers |
| **Vector DB** | Chroma |
| **API Server** | FastAPI + Uvicorn |
| **UI Framework** | Streamlit |
| **Document Processing** | Docx2txt |

## 📝 Project Structure

```
TeachGPT/
├── main.py              # Core RAG pipeline
├── requirements.txt     # Project dependencies
├── pyproject.toml       # Project metadata
├── .env                 # Environment variables (create this)
├── QB.docx             # Your question bank document
└── README.md           # This file
```

## 🔧 Configuration

### Customize Document Processing

Edit `main.py` to adjust:
- **Unit pattern**: Modify `unit_pattern` regex to match your document structure
- **Question pattern**: Customize `question_pattern` for different question formats
- **Bloom levels**: Adjust metadata extraction based on your taxonomy

### Choose Your LLM Provider

```python
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI

# Switch providers as needed
llm = ChatGroq(model="mixtral-8x7b-32768")
# or
llm = ChatOpenAI(model="gpt-4")
```

## 📊 Advanced Usage

### Building Custom Workflows with LangGraph
```python
from langgraph.graph import StateGraph

# Create multi-step agentic workflows
# Chain together multiple LLM calls with memory and reasoning
```

### Deploying the API
```bash
# Start the FastAPI server
uvicorn main:app --reload

# API will be available at http://localhost:8000
# Docs at http://localhost:8000/docs
```

### Interactive UI with Streamlit
```bash
streamlit run app.py
```

## 🎯 Use Cases

✅ **Educational Platforms** - Intelligent Q&A systems for students  
✅ **Interview Prep** - Generate interview questions and model answers  
✅ **Knowledge Management** - Searchable corporate knowledge bases  
✅ **Content Recommendation** - Semantic search over large document collections  
✅ **Study Assistants** - AI tutors that understand Bloom's taxonomy levels  

## 🚦 Performance Tips

- Use GPU acceleration with `faiss-gpu` for large datasets
- Cache embeddings to avoid recomputation
- Batch process questions for faster initial setup
- Use smaller embedding models for faster inference if needed

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Support for more document formats (PDF, PPT)
- Multi-language support
- Advanced filtering by Bloom's level
- Performance optimizations

## 📄 License

[Add your license here]

## 💬 Support & Questions

For issues or questions:
- Open a GitHub issue
- Check the LangChain documentation: https://python.langchain.com
- Review Chroma docs: https://docs.trychroma.com

---

**Made with ❤️ for the AI era of education**
