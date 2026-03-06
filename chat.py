from groq import Groq
from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

# ── Connect to your services ──────────────────
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

client   = Groq(api_key=GROQ_API_KEY)
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# ── Save a message to database ────────────────
def save_message(role, content):
    supabase.table("messages").insert({
        "role": role,
        "content": content
    }).execute()

# ── Load all past messages from database ──────
def load_history():
    result = supabase.table("messages") \
                     .select("role, content") \
                     .order("created_at") \
                     .execute()
    return result.data

# ── Send message to Groq with full history ────
def chat(user_input):
    save_message("user", user_input)
    history = load_history()

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=history
    )

    reply = response.choices[0].message.content
    save_message("assistant", reply)
    return reply

# ── Main chat loop ────────────────────────────
print("AI Assistant with Memory — type 'quit' to exit\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    reply = chat(user_input)
    print(f"AI: {reply}\n")