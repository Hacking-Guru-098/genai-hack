from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional
import os
import shutil
from controller import ChatbotController
import uuid

app = FastAPI(title="Document Chatbot API", version="1.0.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Next.js default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize controller
controller = ChatbotController()

# Pydantic models
class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    message: str
    history: List[ChatMessage] = []
    recorded_emails: List[str] = []

class ChatResponse(BaseModel):
    reply: str
    recorded_emails: List[str]

class UploadResponse(BaseModel):
    message: str
    filename: str
    success: bool

@app.get("/")
async def root():
    return {"message": "Document Chatbot API is running"}

@app.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    """Upload a document to the knowledge base"""
    try:
        # Create uploads directory if it doesn't exist
        upload_dir = "knowledge_base"
        os.makedirs(upload_dir, exist_ok=True)
        
        # Generate unique filename to avoid conflicts
        file_extension = os.path.splitext(file.filename)[1]
        unique_filename = f"{uuid.uuid4()}_{file.filename}"
        file_path = os.path.join(upload_dir, unique_filename)
        
        # Save file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Add document to Pinecone vector store
        controller.add_document(file_path)
        
        return UploadResponse(
            message="Document uploaded successfully",
            filename=file.filename,
            success=True
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error uploading file: {str(e)}")

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Send a message to the chatbot"""
    try:
        # Convert history to the format expected by controller
        history = [{"role": msg.role, "content": msg.content} for msg in request.history]
        
        reply, new_recorded_emails = controller.get_response(
            message=request.message,
            history=history,
            recorded_emails=set(request.recorded_emails)
        )
        
        return ChatResponse(
            reply=reply,
            recorded_emails=list(new_recorded_emails)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")

@app.get("/documents")
async def list_documents():
    """List all uploaded documents"""
    try:
        knowledge_base_dir = "knowledge_base"
        if not os.path.exists(knowledge_base_dir):
            return {"documents": []}
        
        documents = []
        for filename in os.listdir(knowledge_base_dir):
            if filename.endswith(('.txt', '.pdf', '.docx', '.md')):
                file_path = os.path.join(knowledge_base_dir, filename)
                file_size = os.path.getsize(file_path)
                documents.append({
                    "filename": filename,
                    "size": file_size,
                    "uploaded": True
                })
        
        return {"documents": documents}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error listing documents: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)