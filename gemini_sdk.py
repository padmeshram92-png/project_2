"""A terminal Gemini chatbot using Google's Python SDK."""

import os

from dotenv import load_dotenv
from google import genai
from terminal_format import format_response


MODEL = "gemini-3.8-flash"


def main():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Gemini API key is missing! Add GEMINI_API_KEY to your .env file.")
        return

    client = genai.Client(api_key=api_key)

    print("VS CODE TERMINAL")
    print("============================================")
    print("    PYTHON AI CHATBOT")
    print("============================================\n")

    name = input("Enter your name: ").strip() or "User"
    print(f"\nWelcome {name}!")
    print("Ask me anything. Type 'exit' to quit.\n")

    previous_interaction_id = None
    while True:
        try:
            question = input(f"{name}: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nThank you for using the chatbot!")
            break

        if question.lower() == "exit":
            print("\nThank you for using the chatbot!")
            break
        if not question:
            continue

        try:
            request = {"model": MODEL, "input": question}
            if previous_interaction_id:
                request["previous_interaction_id"] = previous_interaction_id

            response = client.interactions.create(**request)
            previous_interaction_id = getattr(
                response, "id", previous_interaction_id
            )
            answer = getattr(response, "output_text", None)
            if answer:
                print(f"\nAI:\n{format_response(answer)}\n")
            else:
                print("\nAI: I couldn't find a text answer in the API response.\n")
        except Exception as error:
            print(f"\nSomething went wrong: {error}\n")


if __name__ == "__main__":
    main()
