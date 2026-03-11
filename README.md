# Project AAA

A LangChain starter project supporting both Ollama (local) and OpenAI (cloud) models.

## Prerequisites

- [Python 3.13+](https://www.python.org/)
- [uv](https://github.com/astral-sh/uv) (recommended for dependency management)
- [Ollama](https://ollama.com/) (if running locally)

## Getting Started

1.  **Clone the repository** (or navigate to the directory).
2.  **Install dependencies**:
    ```bash
    uv sync
    ```
3.  **Setup environment variables**:
    Copy the example file and edit it:
    ```bash
    cp .env.example .env
    ```
4.  **Run the application**:
    ```bash
    uv run main.py
    ```

## Usage

The application provides a basic chat interface. You can switch between providers or models if specified in the code.

### Ollama Support
Ensure Ollama is running and you have pulled the desired model (e.g., `ollama pull llama3`).

### OpenAI Support
Add your `OPENAI_API_KEY` to the `.env` file.
