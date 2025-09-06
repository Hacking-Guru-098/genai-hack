# Document Chatbot

A modern web application that allows users to upload documents and chat with an AI assistant. The system uses RAG (Retrieval-Augmented Generation) to provide intelligent responses based on the uploaded documents.

## 🚀 Features

- **Document Upload**: Support for TXT, PDF, and DOCX files
- **AI Chat Interface**: Interactive chat with document-aware responses
- **Modern UI/UX**: Beautiful, responsive design with Next.js and Tailwind CSS
- **Real-time Processing**: Instant document processing and vector database updates
- **Quality Control**: AI response evaluation and improvement
- **User Management**: Track user interactions and interests

## 🏗️ Architecture

### Backend (FastAPI)
- **FastAPI**: Modern, fast web framework
- **ChromaDB**: Vector database for document storage
- **LangChain**: Document processing and retrieval
- **OpenAI**: Language model for responses
- **Google Gemini**: Response evaluation

### Frontend (Next.js)
- **Next.js 14**: React framework with App Router
- **TypeScript**: Type safety
- **Tailwind CSS**: Utility-first styling
- **React Dropzone**: File upload handling
- **React Markdown**: Markdown rendering

## 📁 Project Structure

```
genai-hackathone/
├── backend/
│   ├── app.py              # FastAPI application
│   ├── chat.py             # Chat logic
│   ├── controller.py       # Main controller
│   ├── rag.py              # RAG system
│   ├── evaluator.py        # Response evaluation
│   ├── tools.py            # Utility functions
│   ├── knowledge_base/     # Document storage
│   └── requirements.txt    # Python dependencies
├── frontend/
│   ├── app/                # Next.js app directory
│   ├── package.json        # Node.js dependencies
│   └── tailwind.config.js  # Tailwind configuration
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 18+
- OpenAI API key
- Google API key (for Gemini)

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
# Create .env file with:
OPENAI_API_KEY=your_openai_api_key
GOOGLE_API_KEY=your_google_api_key
GOOGLE_CREDENTIALS_JSON=your_base64_encoded_credentials  # Optional
```

5. Run the backend:
```bash
python app.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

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

## 🎯 Usage

1. **Upload Documents**: Drag and drop or click to upload TXT, PDF, or DOCX files
2. **Start Chatting**: Ask questions about your uploaded documents
3. **Get AI Responses**: Receive intelligent answers based on document content
4. **Manage Documents**: View uploaded documents and their details

## 🔧 Configuration

### Backend Configuration
- Modify `backend/app.py` for API settings
- Update CORS origins in the FastAPI middleware
- Adjust document processing settings in `backend/rag.py`

### Frontend Configuration
- Update API base URL in `frontend/app/page.tsx`
- Customize styling in `frontend/tailwind.config.js`
- Modify file upload settings in the dropzone configuration

## 🚀 Deployment

### Backend Deployment
```bash
# Install production dependencies
pip install -r requirements.txt

# Run with uvicorn
uvicorn app:app --host 0.0.0.0 --port 8000
```

### Frontend Deployment
```bash
# Build for production
npm run build

# Start production server
npm start
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

For support and questions, please open an issue in the repository.

