"""A small, terminal based Gemini chatbot."""

import os

import requests
from dotenv import load_dotenv
from terminal_format import format_response


API_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = "gemini-3.8-flash"


def main():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Gemini API key is missing! Add GEMINI_API_KEY to your .env file.")
        return

    print("VS CODE TERMINAL")
    print("============================================")
    print("    PYTHON AI CHATBOT")
    print("============================================\n")

    name = input("Enter your name: ").strip() or "User"
    print(f"\nWelcome {name}!")
    print("Ask me anything. Type 'exit' to quit.\n")

    headers = {
        "x-goog-api-key": api_key,
        "Content-Type": "application/json",
    }
    previous_interaction_id = None

    while True:
        try:
            question = input(f"{name}: ").strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n\nThank you for using the chatbot!")
            break

        if question.lower() == "exit":
            print("\nThank you for using the chatbot!")
            break
        if not question:
            continue

        data = {"model": MODEL, "input": question}
        if previous_interaction_id:
            data["previous_interaction_id"] = previous_interaction_id

        try:
            response = requests.post(API_URL, headers=headers, json=data, timeout=60)
            response.raise_for_status()
            result = response.json()
            previous_interaction_id = result.get("id", previous_interaction_id)

            # Prefer output_text when present; the steps fallback supports
            # responses that expose the generated text in their content blocks.
            answer = result.get("output_text")
            if not answer:
                answer = "\n".join(
                    block["text"]
                    for step in result.get("steps", [])
                    for block in step.get("content", [])
                    if isinstance(block, dict) and isinstance(block.get("text"), str)
                )
            if not answer:
                print("\nAI: I couldn't find a text answer in the API response.\n")
            else:
                print(f"\nAI:\n{format_response(answer)}\n")
        except requests.exceptions.RequestException as error:
            print(f"\nAPI request failed: {error}\n")
        except (ValueError, TypeError) as error:
            print(f"\nCould not read the API response: {error}\n")


if __name__ == "__main__":
    main()
