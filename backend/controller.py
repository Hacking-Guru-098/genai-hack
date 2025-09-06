from simple_rag import SimpleRetriever
from typing import List, Dict

class ChatbotController:
    def __init__(self):
        self.retriever = SimpleRetriever()

    def get_response(self, message: str, history: List[Dict], recorded_emails: set) -> tuple:
        """
        Get response from the chatbot using OpenAI
        
        Args:
            message: User's message
            history: List of previous messages
            recorded_emails: Set of recorded email addresses
            
        Returns:
            tuple: (reply, new_recorded_emails)
        """
        try:
            # Get relevant chunks from documents
            chunks = self.retriever.get_relevant_chunks(message, k=5)
            
            # Generate response using OpenAI
            reply = self.retriever.get_chat_response(message, history, chunks)
            
            # For now, return empty set for recorded emails (can be enhanced later)
            new_recorded_emails = set()
            
            return reply, new_recorded_emails
            
        except Exception as e:
            print(f"Error in get_response: {e}")
            return "I apologize, but I encountered an error while processing your request. Please try again.", set()
    
    def add_document(self, file_path: str):
        """Add a document to the Pinecone vector store"""
        try:
            self.retriever.add_document(file_path)
        except Exception as e:
            print(f"Error adding document: {e}")
            raise