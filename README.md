````markdown
# Python Gemini Terminal Chatbot

A small terminal chatbot powered by Google's Gemini API. It comes in two versions: one calls the REST API with `requests`, the other uses the `google-genai` Python SDK.

## Features

- Chat with Gemini from your terminal
- Remembers the conversation during a session using the interaction ID
- Wraps long replies and tidies simple Markdown for readability
- Loads your API key from a `.env` file
- Type `exit` or press `Ctrl+C` at the prompt to quit

## Project Structure

| File | Purpose |
|------|---------|
| `gemini_rest.py` | Chatbot using the Gemini REST API |
| `gemini_sdk.py` | Chatbot using the Google Gen AI SDK |
| `terminal_format.py` | Formats replies for the terminal |
| `main.py` | Checks that your API key loads |
| `huggingface_demo.py` | Placeholder (currently empty) |
| `requirements.txt` | Pinned dependencies |
| `.gitignore` | Keeps `.env`, `.venv/` and cache files out of Git |

## Setup

You need Python 3.10 or later and a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).

1. Clone the repository:

   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv

   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1

   # macOS / Linux
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project folder:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

   Never commit this file.

## Usage

Check that the key loads:

```bash
python main.py
```

Then run either chatbot:

```bash
python gemini_rest.py
# or
python gemini_sdk.py
```

Example session (the reply will vary):

```text
Enter your name: Alex

Welcome Alex!
Ask me anything. Type 'exit' to quit.

Alex: What is Python?

AI:
Python is a high-level programming language...

Alex: exit

Thank you for using the chatbot!
```

## Configuration

Both scripts use `gemini-3.8-flash`. To change the model, edit the `MODEL` constant in the script you run.

## Known Limitations

- Code blocks in replies lose their line breaks and indentation.
- Underscores can be removed from names such as `my_var_name`.
- Conversation history is not carried over after you exit.
````
