import os
from typing import List, Optional
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import DirectoryLoader, TextLoader, PyPDFLoader, Docx2txtLoader
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_pinecone import PineconeVectorStore
from langchain.schema import Document
from pinecone import Pinecone
from config import config
import uuid

class PineconeRetriever:
    def __init__(self, 
                 pinecone_api_key: str = None,
                 openai_api_key: str = None,
                 index_name: str = None,
                 directory_name: str = None):
        """
        Initialize Pinecone retriever with OpenAI embeddings
        
        Args:
            pinecone_api_key: Pinecone API key (defaults to env var PINECONE_API_KEY)
            openai_api_key: OpenAI API key (defaults to env var OPENAI_API_KEY)
            index_name: Name of the Pinecone index
            directory_name: Directory containing documents
        """
        self.pinecone_api_key = pinecone_api_key or config.PINECONE_API_KEY
        self.openai_api_key = openai_api_key or config.OPENAI_API_KEY
        self.index_name = index_name or config.PINECONE_INDEX_NAME
        self.directory_name = directory_name or config.UPLOAD_DIRECTORY
        
        if not self.pinecone_api_key or self.pinecone_api_key == "your_pinecone_api_key_here":
            raise ValueError("Pinecone API key is required. Set PINECONE_API_KEY environment variable.")
        if not self.openai_api_key or self.openai_api_key == "your_openai_api_key_here":
            raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY environment variable.")
        
        # Initialize Pinecone
        self.pc = Pinecone(api_key=self.pinecone_api_key)
        
        # Initialize embeddings and LLM
        self.embeddings = OpenAIEmbeddings(openai_api_key=self.openai_api_key)
        self.llm = ChatOpenAI(
            model="gpt-3.5-turbo",
            openai_api_key=self.openai_api_key,
            temperature=0.7
        )
        
        # Initialize or get Pinecone index
        self._init_index()
        self.vectorstore = PineconeVectorStore(
            index=self.index,
            embedding=self.embeddings,
            text_key="text"
        )
        
        # Load documents if directory exists
        self._load_documents()
    
    def _init_index(self):
        """Initialize or get Pinecone index"""
        try:
            # Check if index exists
            if self.index_name in [index.name for index in self.pc.list_indexes()]:
                print(f"Using existing index: {self.index_name}")
                self.index = self.pc.Index(self.index_name)
            else:
                print(f"Creating new index: {self.index_name}")
                # Create index with OpenAI embedding dimensions (1536)
                self.pc.create_index(
                    name=self.index_name,
                    dimension=1536,  # OpenAI ada-002 embedding dimension
                    metric="cosine"
                )
                # Wait for index to be ready
                import time
                time.sleep(10)
                self.index = self.pc.Index(self.index_name)
        except Exception as e:
            print(f"Error initializing Pinecone index: {e}")
            raise
    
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
        """Load documents into Pinecone vector store"""
        documents = self._get_documents()
        
        if not documents:
            print("No documents found to load into Pinecone.")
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
        
        # Upload to Pinecone
        try:
            # Clear existing vectors first
            self.index.delete(delete_all=True)
            
            # Add documents to vectorstore
            self.vectorstore.add_documents(chunks)
            print(f"Successfully uploaded {len(chunks)} chunks to Pinecone")
        except Exception as e:
            print(f"Error uploading to Pinecone: {e}")
            raise
    
    def get_relevant_chunks(self, message: str, k: int = 5) -> List[str]:
        """Get relevant document chunks for a given message"""
        try:
            docs = self.vectorstore.similarity_search(message, k=k)
            return [doc.page_content for doc in docs]
        except Exception as e:
            print(f"Error retrieving chunks: {e}")
            return []
    
    def add_document(self, file_path: str):
        """Add a single document to the vector store"""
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
                    "chunk_index": i,
                    "source": file_path
                })
            
            # Add to vectorstore
            self.vectorstore.add_documents(chunks)
            print(f"Successfully added {len(chunks)} chunks from {file_path}")
            
        except Exception as e:
            print(f"Error adding document {file_path}: {e}")
            raise
    
    def get_chat_response(self, message: str, history: List[dict], context_chunks: List[str]) -> str:
        """Generate a chat response using OpenAI with context"""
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
    
    def clear_vectorstore(self):
        """Clear all vectors from the Pinecone index"""
        try:
            self.index.delete(delete_all=True)
            print("Cleared all vectors from Pinecone index")
        except Exception as e:
            print(f"Error clearing vectorstore: {e}")
            raise
