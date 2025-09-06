import os
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import DirectoryLoader, TextLoader, PyPDFLoader, Docx2txtLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from typing import List

DB_NAME = 'career_db'
DIRECTORY_NAME = "knowledge_base"

class Retriever:
    def __init__(self, db_name=DB_NAME, directory_name=DIRECTORY_NAME):
        self.db_name = db_name
        self.directory_name = directory_name
        self._embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        self._retriever = None
        self._init_or_load_db()

    def _get_documents(self):
        """Load documents from the knowledge base directory, supporting multiple file types"""
        documents = []
        
        if not os.path.exists(self.directory_name):
            print(f"Directory {self.directory_name} does not exist. Creating it.")
            os.makedirs(self.directory_name, exist_ok=True)
            return documents
        
        # Load text files
        try:
            text_loader_kwargs = {'encoding': 'utf-8'}
            text_loader = DirectoryLoader(
                self.directory_name, 
                glob="*.txt", 
                loader_cls=TextLoader, 
                loader_kwargs=text_loader_kwargs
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

    def _init_or_load_db(self):
        """Initialize or load the vector database"""
        documents = self._get_documents()
        
        if not documents:
            print("No documents found. Creating empty vectorstore.")
            # Create empty vectorstore
            vectorstore = Chroma(
                persist_directory=self.db_name, 
                embedding_function=self._embeddings
            )
        elif os.path.exists(self.db_name):
            # Check if we need to rebuild the database
            try:
                vectorstore = Chroma(persist_directory=self.db_name, embedding_function=self._embeddings)
                existing_count = vectorstore._collection.count()
                print(f"Loaded existing vectorstore with {existing_count} documents.")
                
                # If we have new documents, rebuild the database
                if len(documents) > 0:
                    print("Rebuilding vectorstore with new documents...")
                    self._rebuild_vectorstore(documents)
                    vectorstore = Chroma(persist_directory=self.db_name, embedding_function=self._embeddings)
            except Exception as e:
                print(f"Error loading existing vectorstore: {e}. Rebuilding...")
                self._rebuild_vectorstore(documents)
                vectorstore = Chroma(persist_directory=self.db_name, embedding_function=self._embeddings)
        else:
            # Create new vectorstore
            self._rebuild_vectorstore(documents)
            vectorstore = Chroma(persist_directory=self.db_name, embedding_function=self._embeddings)

        self._retriever = vectorstore.as_retriever(search_kwargs={"k": 25})

    def _rebuild_vectorstore(self, documents: List):
        """Rebuild the vectorstore with new documents"""
        # Remove existing database
        if os.path.exists(self.db_name):
            import shutil
            shutil.rmtree(self.db_name)
        
        # Split documents into chunks
        text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=300)
        chunks = text_splitter.split_documents(documents)
        print(f"Total number of chunks: {len(chunks)}")

        # Create new vectorstore
        vectorstore = Chroma.from_documents(
            documents=chunks, 
            embedding=self._embeddings, 
            persist_directory=self.db_name
        )
        print(f"Vectorstore created with {vectorstore._collection.count()} documents")

    def get_relevant_chunks(self, message: str):
        """Get relevant document chunks for a given message"""
        try:
            docs = self._retriever.invoke(message)
            return [doc.page_content for doc in docs]
        except Exception as e:
            print(f"Error retrieving chunks: {e}")
            return []
