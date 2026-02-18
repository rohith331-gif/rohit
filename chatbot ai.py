import os
from groq import Groq

# =====================================
# 🔐 PASTE YOUR GROQ API KEY BELOW
# =====================================
os.environ["GROQ_API_KEY"] = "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"

# =====================================
# 🤖 Initialize Groq Client
# =====================================
client = Groq()

print("\n🤖 Groq Chatbot Started!")
print("Type 'exit' or 'quit' to stop.")

# =====================================
# 🧠 Conversation Memory
# =====================================
messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant."
    }
]

# =====================================
# 🧠 Simple Retriever Stub
# =====================================
def retrieve_context(query):
    # Always return None to force LLM-only answers
    return None



# =====================================
# 🔁 Chat Loop
# =====================================
while True:
    try:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Bot: Goodbye! 👋")
            break

        # =====================================
        # 🧠 RAG Logic: Retrieve context
        # =====================================
        context = retrieve_context(user_input)
        if context:
            # In syllabus: Use RAG (prepend context to user message)
            rag_prompt = f"Context: {context}\nQuestion: {user_input}"
            messages.append({
                "role": "user",
                "content": rag_prompt
            })
        else:
            # Out of syllabus: Use LLM only
            messages.append({
                "role": "user",
                "content": user_input
            })

        # Create streaming completion
        completion = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            temperature=0.7,
            max_completion_tokens=1024,
            top_p=1,
            reasoning_effort="medium",
            stream=True
        )

        print("Bot: ", end="", flush=True)

        assistant_reply = ""

        for chunk in completion:
            token = chunk.choices[0].delta.content
            if token:
                assistant_reply += token
                print(token, end="", flush=True)

        print("\n")

        # Save assistant response
        messages.append({
            "role": "assistant",
            "content": assistant_reply
        })

        # Prevent token overflow
        if len(messages) > 20:
            messages = messages[-20:]

    except KeyboardInterrupt:
        print("\nBot: Chat stopped.")
        break
    except Exception as e:
        print("\nError:", e)