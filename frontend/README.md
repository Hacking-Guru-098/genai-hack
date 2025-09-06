# Document Chatbot Frontend

A modern Next.js frontend for the Document Chatbot application that allows users to upload documents and chat with an AI assistant.

## Features

- **Document Upload**: Drag and drop or click to upload TXT, PDF, and DOCX files
- **Real-time Chat**: Interactive chat interface with the AI assistant
- **Document Management**: View uploaded documents and their details
- **Responsive Design**: Modern UI/UX with Tailwind CSS
- **Markdown Support**: AI responses support markdown formatting

## Getting Started

### Prerequisites

- Node.js 18+ 
- npm or yarn

### Installation

1. Install dependencies:
```bash
npm install
```

2. Start the development server:
```bash
npm run dev
```

3. Open [http://localhost:3000](http://localhost:3000) in your browser.

### Building for Production

```bash
npm run build
npm start
```

## Tech Stack

- **Next.js 14**: React framework with App Router
- **TypeScript**: Type safety
- **Tailwind CSS**: Utility-first CSS framework
- **Lucide React**: Beautiful icons
- **React Dropzone**: File upload handling
- **React Markdown**: Markdown rendering
- **Axios**: HTTP client

## API Integration

The frontend communicates with the FastAPI backend running on `http://localhost:8000`. Make sure the backend is running before starting the frontend.

### API Endpoints Used

- `GET /documents` - List uploaded documents
- `POST /upload` - Upload new documents
- `POST /chat` - Send chat messages

## File Structure

```
frontend/
├── app/
│   ├── globals.css
│   ├── layout.tsx
│   └── page.tsx
├── package.json
├── tailwind.config.js
├── tsconfig.json
└── README.md
```

## Customization

### Styling

The app uses Tailwind CSS with a custom color scheme. You can modify the colors in `tailwind.config.js`:

```javascript
colors: {
  primary: {
    // Customize primary colors
  }
}
```

### API Configuration

Update the API base URL in `app/page.tsx`:

```typescript
const API_BASE_URL = 'http://localhost:8000'
```

