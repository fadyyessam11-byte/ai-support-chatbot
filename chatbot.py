import os
from openai import OpenAI

SYSTEM_PROMPT = (
    "You are a helpful AI support assistant. "
    "Answer clearly and concisely. If you do not know something, say so."
)

def main():
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("Set OPENAI_API_KEY before running the chatbot.")

    client = OpenAI()
    model = os.getenv("OPENAI_MODEL", "gpt-5-mini")
    conversation = [{"role": "system", "content": SYSTEM_PROMPT}]

    print("AI Support Chatbot")
    print("Type 'exit' to quit.\n")

    while True:
        user_text = input("You: ").strip()
        if user_text.lower() == "exit":
            break
        if not user_text:
            continue

        conversation.append({"role": "user", "content": user_text})
        response = client.responses.create(
            model=model,
            input=conversation,
        )
        answer = response.output_text
        print(f"Bot: {answer}\n")
        conversation.append({"role": "assistant", "content": answer})

if __name__ == "__main__":
    main()
