# Quick Start Guide

## 🚀 Get the App Running in 5 Minutes

### 1. Frontend (Already Running)
The frontend is already running in demo mode! You can access it at `http://localhost:3000`

**Current Status**: ✅ Running in Demo Mode (no authentication required)

### 2. Backend Setup (Optional - for full functionality)

To enable the AI chat functionality, you'll need to set up the backend:

```bash
# Install Python dependencies
cd backend
pip install -r requirements.txt

# Create environment file
cp env.example .env

# Edit .env with your API keys:
# PINECONE_API_KEY=your_pinecone_key
# OPENAI_API_KEY=your_openai_key

# Run the backend
python app.py
```

### 3. Firebase Setup (Optional - for authentication)

To enable user authentication:

1. Create a Firebase project at https://console.firebase.google.com/
2. Enable Authentication (Email/Password + Google)
3. Enable Firestore
4. Copy your Firebase config to `frontend/.env.local`:

```bash
# Copy environment template
cd frontend
cp env.example .env.local

# Edit .env.local with your Firebase config:
# NEXT_PUBLIC_FIREBASE_API_KEY=your_api_key
# NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=your_domain
# NEXT_PUBLIC_FIREBASE_PROJECT_ID=your_project_id
# NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET=your_bucket
# NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID=your_sender_id
# NEXT_PUBLIC_FIREBASE_APP_ID=your_app_id
```

## 🎯 What You Can Do Right Now

### Demo Mode Features:
- ✅ Beautiful UI with animations
- ✅ Document upload interface
- ✅ Chat interface (UI only)
- ✅ Responsive design
- ✅ Glass morphism effects

### With Backend:
- ✅ AI-powered chat responses
- ✅ Document processing and vector search
- ✅ Real-time document upload

### With Firebase:
- ✅ User authentication
- ✅ Secure user sessions
- ✅ Google sign-in

## 🔧 Troubleshooting

### Frontend Issues:
- **Port 3000 in use**: The app will automatically use the next available port
- **Build errors**: Run `npm install` in the frontend directory

### Backend Issues:
- **Import errors**: Make sure all dependencies are installed with `pip install -r requirements.txt`
- **API key errors**: Check your `.env` file has the correct keys

### Firebase Issues:
- **Auth errors**: Make sure Authentication is enabled in Firebase Console
- **Config errors**: Verify all environment variables are set correctly

## 📱 Access the App

**Frontend**: http://localhost:3000
**Backend**: http://localhost:8000 (when running)

Enjoy your AI Document Assistant! 🎉
