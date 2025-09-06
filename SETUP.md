# AI Document Assistant Setup Guide

This guide will help you set up the AI Document Assistant with Pinecone, OpenAI, and Firebase authentication.

## Prerequisites

- Node.js 18+ installed
- Python 3.8+ installed
- Firebase project created
- Pinecone account
- OpenAI API key

## Backend Setup

### 1. Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Set Environment Variables

Create a `.env` file in the backend directory:

```bash
# Pinecone Configuration
PINECONE_API_KEY=your_pinecone_api_key_here
PINECONE_INDEX_NAME=document-chatbot

# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Get API Keys

#### Pinecone Setup:
1. Go to [Pinecone Console](https://app.pinecone.io/)
2. Create a new project
3. Get your API key from the API Keys section
4. The index will be created automatically when you first run the app

#### OpenAI Setup:
1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Create an API key
3. Make sure you have credits in your account

### 4. Run the Backend

```bash
cd backend
python app.py
```

The backend will run on `http://localhost:8000`

## Frontend Setup

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Firebase Setup

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Create a new project
3. Enable Authentication and Firestore
4. In Authentication, enable Email/Password and Google sign-in
5. Get your Firebase config

### 3. Set Environment Variables

Create a `.env.local` file in the frontend directory:

```bash
# Firebase Configuration
NEXT_PUBLIC_FIREBASE_API_KEY=your_firebase_api_key
NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=your_project_id.firebaseapp.com
NEXT_PUBLIC_FIREBASE_PROJECT_ID=your_project_id
NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET=your_project_id.appspot.com
NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID=your_messaging_sender_id
NEXT_PUBLIC_FIREBASE_APP_ID=your_app_id
```

### 4. Run the Frontend

```bash
cd frontend
npm run dev
```

The frontend will run on `http://localhost:3000`

## Features

### ✨ Enhanced UI
- Beautiful gradient backgrounds
- Smooth animations with Framer Motion
- Glass morphism effects
- Responsive design
- Interactive hover effects

### 🔐 Firebase Authentication
- Email/password authentication
- Google sign-in
- Secure user sessions
- User profile management

### 🤖 AI-Powered Chat
- OpenAI GPT-3.5-turbo integration
- Context-aware responses
- Document-based Q&A
- Real-time chat interface

### 📚 Vector Database
- Pinecone vector storage
- Semantic search
- Document chunking
- Automatic indexing

### 📄 Document Support
- TXT files
- PDF documents
- Word documents (DOCX)
- Drag & drop upload

## Usage

1. **Sign up/Login**: Create an account or sign in with Google
2. **Upload Documents**: Drag and drop files into the upload area
3. **Chat with AI**: Ask questions about your uploaded documents
4. **Get Answers**: Receive AI-powered responses based on document content

## Troubleshooting

### Backend Issues
- Make sure all environment variables are set
- Check that Pinecone and OpenAI API keys are valid
- Ensure Python dependencies are installed

### Frontend Issues
- Verify Firebase configuration is correct
- Check that environment variables are prefixed with `NEXT_PUBLIC_`
- Ensure all npm dependencies are installed

### Common Errors
- **"Pinecone API key is required"**: Set the `PINECONE_API_KEY` environment variable
- **"OpenAI API key is required"**: Set the `OPENAI_API_KEY` environment variable
- **Firebase auth errors**: Check your Firebase configuration and enable the required auth methods

## Development

### Backend Development
- The backend uses FastAPI for the API server
- Pinecone is used for vector storage and retrieval
- OpenAI GPT-3.5-turbo is used for generating responses

### Frontend Development
- Built with Next.js 14 and React 18
- Uses Framer Motion for animations
- Firebase for authentication
- Tailwind CSS for styling

## Support

If you encounter any issues, please check the console logs for error messages and ensure all environment variables are properly configured.
