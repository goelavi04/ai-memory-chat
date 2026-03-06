# AI Assistant with Memory 🧠

A chatbot that remembers you across sessions using a real database.

## How it works
- You type a message
- It gets saved to Supabase (database)
- Every past message is loaded and sent to the AI as context
- The AI responds knowing your full history

## Tech Stack
- **Groq API** — free LLM (Llama 3.3 70B)
- **Supabase** — database for storing chat history
- **Python** — backend logic

## Setup
1. Clone this repo
2. Install dependencies: `pip install groq supabase python-dotenv`
3. Create a `.env` file with your keys:
```
GROQ_API_KEY=your-key
SUPABASE_URL=your-url
SUPABASE_KEY=your-key
```
4. Run: `python chat.py`