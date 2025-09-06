import os
from typing import Optional

class Config:
    """Configuration class for the application"""
    
    # Pinecone Configuration
    PINECONE_API_KEY: Optional[str] = os.getenv("PINECONE_API_KEY")
    PINECONE_INDEX_NAME: str = os.getenv("PINECONE_INDEX_NAME", "document-chatbot")
    
    # OpenAI Configuration
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    
    # Application Configuration
    UPLOAD_DIRECTORY: str = "knowledge_base"
    
    @classmethod
    def validate(cls) -> bool:
        """Validate that required configuration is present"""
        missing = []
        
        if not cls.PINECONE_API_KEY:
            missing.append("PINECONE_API_KEY")
        
        if not cls.OPENAI_API_KEY:
            missing.append("OPENAI_API_KEY")
        
        if missing:
            print(f"Missing required environment variables: {', '.join(missing)}")
            print("Please set the following environment variables:")
            for var in missing:
                print(f"  export {var}=your_{var.lower()}_here")
            print("\nAlternatively, you can create a .env file in the backend directory with:")
            for var in missing:
                print(f"  {var}=your_{var.lower()}_here")
            return False
        
        return True

# Create a global config instance
config = Config()
