# Basic Retrieval Agent

A lightweight retrieval-based assistant for a fake e-commerce store.

## Purpose

This project implements a store assistant powered by an LLM and tool calling.
It is designed to:

- Answer questions about products and categories using real API data.
- Block prompt-injection style inputs before they reach the model.
- Detect greetings and reply in a friendly way without unnecessary tool calls.
- Expose both a CLI interface and a Streamlit chat UI.

## Project Structure

```text
basic_retrieval_agent/
├── config.py
├── requirements.txt
├── src/
│   ├── main.py                       # CLI entrypoint
│   ├── agent/
│   │   ├── agent.py                  # Agent creation and invocation flow
│   │   ├── prompt.py                 # System prompt
│   │   ├── security/
│   │   │   └── anti_injection.py     # Input validation rules
│   │   └── tools/
│   │       └── fake_store_tools.py   # Tool definitions and payload shaping
│   ├── repositories/
│   │   └── fake_store_repository.py  # API-facing repository
│   ├── services/
│   │   └── http_service.py           # HTTP client wrapper
│   ├── models/                       # Dataclasses for API objects
│   └── ui/
│       └── app.py                    # Streamlit UI entrypoint
└── tests/                            # Unit tests
```

## Requirements

- Python 3.10+
- A running Ollama instance
- Model available in Ollama (default: `llama3.1:8b`)

## Configuration

Create a `.env` file in the project root:

```env
LLM_MODEL=llama3.1:8b
LLM_HOST=http://localhost:11434
FAKE_STORE_HOST=https://api.escuelajs.co/api/v1
```

If not provided, these defaults are used automatically.

## Setup

1. Create and activate a virtual environment.
2. Install dependencies.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

### CLI

```bash
python src/main.py
```

### Streamlit UI

```bash
streamlit run src/ui/app.py
```

## Run Tests

```bash
pytest -v
```

## Notes

- The products tool returns a summarized and capped payload to keep model responses stable and readable.
- The assistant responds in Spanish by design, even though this documentation is in English.
