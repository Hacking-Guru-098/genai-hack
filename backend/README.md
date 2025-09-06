# Document Chatbot Backend

A FastAPI backend for a document chatbot that allows users to upload documents and chat with an AI assistant using RAG (Retrieval-Augmented Generation).

## 🔧 Features

- 📚 **Document Upload**: Support for TXT, PDF, and DOCX files
- 🤖 **RAG-based Chat**: AI responses based on uploaded documents
- 🗄️ **Vector Database**: ChromaDB for document storage and retrieval
- ✅ **Quality Control**: Response evaluation and improvement
- 📧 **User Interest Recording**: Track user interactions
- 🌐 **RESTful API**: FastAPI endpoints for frontend integration

## 🚀 Setup

1. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set up environment variables in `.env` file:
```
GOOGLE_API_KEY=<your-api-key>
OPENAI_API_KEY=<your-api-key>
GOOGLE_CREDENTIALS_JSON=<b64encoded-json>
```

4. Run the application:

```bash
python app.py
```

The API will be available at `http://localhost:8000`

## 📡 API Endpoints

### Upload Document
```
POST /upload
Content-Type: multipart/form-data
Body: file (TXT, PDF, or DOCX)
```

### Send Chat Message
```
POST /chat
Content-Type: application/json
Body: {
  "message": "string",
  "history": [{"role": "user|assistant", "content": "string"}],
  "recorded_emails": ["string"]
}
```

### List Documents
```
GET /documents
Response: {"documents": [{"filename": "string", "size": number, "uploaded": boolean}]}
```

## 🏗️ Architecture

- **FastAPI**: Web framework
- **ChromaDB**: Vector database for document storage
- **LangChain**: Document processing and retrieval
- **OpenAI**: Language model for responses
- **Google Gemini**: Response evaluation

## 🌐 Frontend Integration

This backend is designed to work with the Next.js frontend. Make sure CORS is properly configured for your frontend URL.


