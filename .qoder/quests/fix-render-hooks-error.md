# Fix Render Hooks Error in Next.js Application

## Overview

This document outlines the solution to fix the "Rendered more hooks than during the previous render" error in the Next.js application. This error occurs when React hooks are not called in the same order on every render, which violates React's rules of hooks.

## Problem Analysis

The error occurs in `app\page.tsx` at line 113 where `useDropzone` hook is called. The issue is caused by conditional rendering that returns early in the component before all hooks are executed:

```tsx
// Show loading screen while checking authentication
if (authLoading) {
  return (
    // Loading component
  )
}

// Show login form if user is not authenticated
if (!user && !authLoading) {
  return (
    // Login form component
  )
}

// useDropzone hook is called here, after conditional returns
const dropzone = useDropzone({
  // ...
})
```

According to React's rules of hooks, hooks must be called in the same order on every render. When the component returns early due to the conditional statements, the `useDropzone` hook is not called, causing a mismatch in the number of hooks between renders.

## Solution Design

### Approach 1: Move Hooks Before Conditional Returns (Recommended)

Move all hooks to the top of the component, before any conditional returns. This ensures hooks are always called in the same order regardless of the component's rendering path.

### Approach 2: Extract Conditional Logic into Sub-components

Create separate components for the loading and login states, ensuring hooks are only called in the main component after authentication checks.

## Implementation Plan

### Step 1: Restructure the Home Component

Move all hook declarations to the top of the component:

```tsx
export default function Home() {
  // All hooks must be called at the top level, before any conditional returns
  const [messages, setMessages] = useState<Message[]>([])
  const [inputMessage, setInputMessage] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [documents, setDocuments] = useState<Document[]>([])
  const [uploading, setUploading] = useState(false)
  const [recordedEmails, setRecordedEmails] = useState<string[]>([])
  const [authMode, setAuthMode] = useState<'login' | 'signup'>('login')
  const messagesEndRef = useRef<HTMLDivElement>(null)
  const { user, loading: authLoading, logout, setMockUser } = useAuth()
  
  // Move useDropzone hook to the top level
  const onDrop = async (acceptedFiles: File[]) => {
    // onDrop implementation
  }
  
  // Always call useDropzone hook at the top level, before any conditional returns
  const dropzone = useDropzone({
    onDrop,
    accept: {
      'text/plain': ['.txt'],
      'application/pdf': ['.pdf'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
    },
    multiple: true,
  })

  // Rest of the component logic...
}
```

### Step 2: Update Conditional Rendering Logic

Modify the conditional rendering to not return early but instead use conditional rendering within the main return statement:

```tsx
export default function Home() {
  // All hooks at the top...
  
  // Main return with conditional rendering instead of early returns
  return (
    <>
      {authLoading ? (
        // Loading component
      ) : !user ? (
        // Login form component
      ) : (
        // Main application component with all features
      )}
    </>
  )
}
```

## Technical Details

### Hook Reordering

1. Move `useDropzone` hook declaration before any conditional returns
2. Ensure all state and effect hooks are declared at the top of the component
3. Maintain the same hook calling order on every render

### Component Restructuring

1. Remove early return statements that cause hook order inconsistencies
2. Implement conditional rendering within the main return statement
3. Ensure all hooks are called regardless of the authentication state

## Benefits of This Solution

1. **Compliance with React Rules**: Ensures hooks are called in the same order on every render
2. **Error Resolution**: Fixes the "Rendered more hooks than during the previous render" error
3. **Maintainability**: Creates a more predictable component structure
4. **Performance**: No performance impact as hooks are still only called once per render

## Testing Strategy

1. Verify the error is resolved by running the application
2. Test authentication flows (login, signup, logout)
3. Test document upload functionality
4. Test chat functionality
5. Verify no regressions in existing features
6. Test drag and drop functionality for file uploads
7. Verify loading states work correctly
8. Confirm conditional rendering works for all user states

## Conclusion

The "Rendered more hooks than during the previous render" error is a common issue in React applications that violates the rules of hooks. By restructuring the component to ensure all hooks are called in the same order on every render, we can resolve this error while maintaining all existing functionality. The key is to move all hook declarations to the top of the component and replace early returns with conditional rendering patterns. This approach not only fixes the immediate error but also improves the overall code structure and maintainability of the application.

## Implementation Details

To fix the actual issue in `app/page.tsx`, we need to restructure the component to ensure all hooks are called before any conditional returns. Here's how to modify the file:

1. Move the `useDropzone` hook and its related `onDrop` function to the top of the component, right after the existing state hooks
2. Replace the early return statements with conditional rendering in the main return statement

The key changes needed are:

```tsx
// Move this block to the top, right after other useState hooks
const onDrop = async (acceptedFiles: File[]) => {
  setUploading(true)
  try {
    for (const file of acceptedFiles) {
      const formData = new FormData()
      formData.append('file', file)
      
      await axios.post(`${API_BASE_URL}/upload`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      })
    }
    await fetchDocuments()
  } catch (error) {
    console.error('Error uploading file:', error)
    alert('Error uploading file. Please try again.')
  } finally {
    setUploading(false)
  }
}

// Move this hook declaration right after the onDrop function
const dropzone = useDropzone({
  onDrop,
  accept: {
    'text/plain': ['.txt'],
    'application/pdf': ['.pdf'],
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
  },
  multiple: true,
})

// Replace early returns with conditional rendering
return (
  <>
    {authLoading ? (
      // Loading component JSX
    ) : !user ? (
      // Login form component JSX
    ) : (
      // Main application JSX
    )}
  </>
)
```

### Detailed Implementation Steps

1. **Move hooks to the top**: Ensure all React hooks (`useState`, `useRef`, `useEffect`, `useDropzone`) are declared at the beginning of the component

2. **Restructure conditional logic**: Replace early returns with a single return statement that uses conditional rendering

3. **Encapsulate UI sections**: Create helper functions or move JSX to separate components to maintain clean conditional rendering

4. **Maintain functionality**: Ensure all existing features work exactly as before after the restructuring

### Benefits of This Approach

1. **Fixes the hook error**: Ensures hooks are always called in the same order
2. **Improves code organization**: Creates a more predictable component structure
3. **Maintains all functionality**: No user-facing changes to the application
4. **Follows React best practices**: Complies with React's rules of hooks

## Next.js Version Update

Additionally, update Next.js version from 14.0.4 to the latest stable version to ensure compatibility with React 18 features and hooks:

1. Update `package.json` with the latest Next.js version
2. Run `npm install` to update dependencies
3. Test application functionality after the update