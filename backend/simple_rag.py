import os
from typing import List, Optional
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import DirectoryLoader, TextLoader, PyPDFLoader, Docx2txtLoader
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.schema import Document
from config import config
import uuid

class SimpleRetriever:
    def __init__(self, 
                 openai_api_key: str = None,
                 directory_name: str = None):
        """
        Initialize simple retriever with OpenAI embeddings (without Pinecone)
        """
        self.openai_api_key = openai_api_key or config.OPENAI_API_KEY
        self.directory_name = directory_name or config.UPLOAD_DIRECTORY
        
        if not self.openai_api_key or self.openai_api_key == "your_openai_api_key_here":
            print("OpenAI API key not configured. Chat functionality will be limited.")
            self.llm = None
            self.embeddings = None
        else:
            # Initialize embeddings and LLM
            self.embeddings = OpenAIEmbeddings(openai_api_key=self.openai_api_key)
            self.llm = ChatOpenAI(
                model="gpt-3.5-turbo",
                openai_api_key=self.openai_api_key,
                temperature=0.7
            )
        
        # Simple in-memory storage for documents
        self.documents = []
        self._load_documents()
    
    def _get_documents(self) -> List[Document]:
        """Load documents from the knowledge base directory"""
        documents = []
        
        if not os.path.exists(self.directory_name):
            print(f"Directory {self.directory_name} does not exist. Creating it.")
            os.makedirs(self.directory_name, exist_ok=True)
            return documents
        
        # Load text files
        try:
            text_loader = DirectoryLoader(
                self.directory_name, 
                glob="*.txt", 
                loader_cls=TextLoader, 
                loader_kwargs={'encoding': 'utf-8'}
            )
            documents.extend(text_loader.load())
        except Exception as e:
            print(f"Error loading text files: {e}")
        
        # Load PDF files
        try:
            pdf_loader = DirectoryLoader(
                self.directory_name, 
                glob="*.pdf", 
                loader_cls=PyPDFLoader
            )
            documents.extend(pdf_loader.load())
        except Exception as e:
            print(f"Error loading PDF files: {e}")
        
        # Load Word documents
        try:
            docx_loader = DirectoryLoader(
                self.directory_name, 
                glob="*.docx", 
                loader_cls=Docx2txtLoader
            )
            documents.extend(docx_loader.load())
        except Exception as e:
            print(f"Error loading DOCX files: {e}")
        
        print(f"Loaded {len(documents)} documents from {self.directory_name}")
        return documents
    
    def _load_documents(self):
        """Load documents into memory"""
        documents = self._get_documents()
        
        if not documents:
            print("No documents found to load.")
            return
        
        # Split documents into chunks
        text_splitter = CharacterTextSplitter(
            chunk_size=1000, 
            chunk_overlap=200,
            separator="\n\n"
        )
        chunks = text_splitter.split_documents(documents)
        print(f"Split documents into {len(chunks)} chunks")
        
        # Add metadata to chunks
        for i, chunk in enumerate(chunks):
            chunk.metadata.update({
                "chunk_id": str(uuid.uuid4()),
                "chunk_index": i,
                "source": chunk.metadata.get("source", "unknown")
            })
        
        self.documents = chunks
        print(f"Successfully loaded {len(chunks)} chunks into memory")
    
    def get_relevant_chunks(self, message: str, k: int = 5) -> List[str]:
        """Get relevant document chunks for a given message (simple keyword matching)"""
        if not self.documents:
            return []
        
        # Simple keyword-based matching
        message_words = set(message.lower().split())
        scored_chunks = []
        
        for doc in self.documents:
            content_words = set(doc.page_content.lower().split())
            # Calculate simple word overlap score
            overlap = len(message_words.intersection(content_words))
            if overlap > 0:
                scored_chunks.append((overlap, doc.page_content))
        
        # Sort by score and return top k
        scored_chunks.sort(reverse=True, key=lambda x: x[0])
        return [chunk[1] for chunk in scored_chunks[:k]]
    
    def add_document(self, file_path: str):
        """Add a single document to the storage"""
        try:
            # Load the document
            file_extension = os.path.splitext(file_path)[1].lower()
            
            if file_extension == '.txt':
                loader = TextLoader(file_path, encoding='utf-8')
            elif file_extension == '.pdf':
                loader = PyPDFLoader(file_path)
            elif file_extension == '.docx':
                loader = Docx2txtLoader(file_path)
            else:
                print(f"Unsupported file type: {file_extension}")
                return
            
            documents = loader.load()
            
            # Split into chunks
            text_splitter = CharacterTextSplitter(
                chunk_size=1000, 
                chunk_overlap=200,
                separator="\n\n"
            )
            chunks = text_splitter.split_documents(documents)
            
            # Add metadata
            for i, chunk in enumerate(chunks):
                chunk.metadata.update({
                    "chunk_id": str(uuid.uuid4()),
                    "chunk_index": len(self.documents) + i,
                    "source": file_path
                })
            
            # Add to storage
            self.documents.extend(chunks)
            print(f"Successfully added {len(chunks)} chunks from {file_path}")
            
        except Exception as e:
            print(f"Error adding document {file_path}: {e}")
            raise
    
    def get_chat_response(self, message: str, history: List[dict], context_chunks: List[str]) -> str:
        """Generate a chat response using OpenAI with context"""
        if not self.llm:
            return "OpenAI API key not configured. Please set your OPENAI_API_KEY environment variable to enable chat functionality."
        
        try:
            # Prepare context
            context = "\n\n".join(context_chunks) if context_chunks else "No relevant context found."
            
            # Prepare conversation history
            history_text = ""
            for msg in history[-6:]:  # Limit to last 6 messages
                role = "Human" if msg["role"] == "user" else "Assistant"
                history_text += f"{role}: {msg['content']}\n"
            
            # Create prompt
            prompt = f"""You are a helpful AI assistant that answers questions based on the provided context from uploaded documents.

Context from documents:
{context}

Previous conversation:
{history_text}

Human: {message}

Assistant: Please provide a helpful and accurate response based on the context above. If the context doesn't contain relevant information to answer the question, say so and offer to help in other ways."""

            # Get response from OpenAI
            response = self.llm.invoke(prompt)
            return response.content
            
        except Exception as e:
            print(f"Error generating chat response: {e}")
            return "I apologize, but I encountered an error while processing your request. Please try again."
    
    def clear_storage(self):
        """Clear all documents from storage"""
        self.documents = []
        print("Cleared all documents from storage")
