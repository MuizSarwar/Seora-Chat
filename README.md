# Seora Chat

Seora Chat is a simple Streamlit-based AI chat app that uses Groq and LangChain to interact with a `llama-3.1-8b-instant` model. The app lets users submit queries and select a model behavior style to customize the response tone and depth.

## Features

- Streamlit web UI for easy chat interaction
- Model behavior selection with four presets:
  - `seora-1`: brief and simple
  - `seora-2`: detailed and structured
  - `seora-2.5`: in-depth reasoning with examples
  - `seora-2.5-pro`: expert-level insights, trade-offs, and code examples when appropriate
- Prompt template system to generate consistent AI responses
- Groq-backed `ChatGroq` LLM integration via LangChain

## Requirements

- Python 3.10+ recommended

## Install

1. Create a virtual environment:

```bash
python -m venv .venv
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Setup

1. Create a `.env` file in the project root if you need to store environment variables.
2. Add any required API keys or Groq credentials to the `.env` file.

Example `.env` contents:

```env
# GROQ_API_KEY=your_api_key_here
```

## Run

Start the Streamlit app:

```bash
streamlit run main.py
```

Then open the local URL shown in the terminal.

## File Overview

- `main.py`: Streamlit application and chat interface logic
- `prompt_template.py`: prompt template and behavior definitions for response generation
- `requirements.txt`: Python package dependencies

## Usage

1. Open the app in your browser.
2. Enter a question in the input field.
3. Choose the desired model style.
4. Click `Go` to receive an AI-generated answer.

## Notes

- The app is currently configured to use `llama-3.1-8b-instant` via `ChatGroq`.
- The behavior presets are designed to demonstrate different answer styles and detail levels.
- If an error occurs during model invocation, the app will display the error message in the interface.

## License

This project does not include a license file. Add one if you want to share or distribute the code.
