# Ollama Structured Output API

## Overview
This is a FastAPI application that leverages local LLMs via Ollama and LangChain to generate structured technical tutorials. It demonstrates how to integrate local inference with modern Python web frameworks to produce predictable, schema-validated JSON outputs.

## Features
-   **Structured Output**: Uses Pydantic models to enforce a strict schema for generated tutorials.
-   **Local Inference**: Powered by Ollama (default: `gemma3:latest`) for privacy and cost-efficiency.
-   **Modern Stack**: Built with FastAPI, LangChain, and `uv` for dependency management.
-   **Extensible Architecture**: Clean service-based architecture easily adaptable for other LLM tasks.

## Setup

### Prerequisites
-   [Ollama](https://ollama.com/) installed and running.
-   [uv](https://github.com/astral-sh/uv) installed.

### Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd Ollama_Structured_Output
    ```

2.  **Install dependencies**:
    ```bash
    uv sync
    ```

3.  **Configure Environment**:
    Copy `.env.example` to `.env`:
    ```bash
    cp .env.example .env
    ```
    Edit `.env` if you want to use a different model (defaults to `gemma3:latest`).

4.  **Pull the Model**:
    Make sure you have the model pulled in Ollama:
    ```bash
    ollama pull gemma3:latest
    ```

## How to Use

### Start the Server
Run the development server using `uv`:

```bash
uv run uvicorn app.main:app --reload
```
The API will be available at `http://localhost:8000`.

### Generate a Tutorial
Send a POST request to the `/api/tutorial` endpoint.

**Using curl**:
```bash
curl -X POST "http://localhost:8000/api/tutorial" \
     -H "Content-Type: application/json" \
     -d '{"topic": "How to setup a Python virtual environment"}'
```

**Response Example**:
```json
{
  "title": "Setting Up a Python Virtual Environment",
  "difficulty": "Beginner",
  "prerequisites": ["Python installed"],
  "steps": [
    {
      "explanation": "Create the virtual environment",
      "output": "python -m venv .venv"
    },
    {
      "explanation": "Activate the environment (Mac/Linux)",
      "output": "source .venv/bin/activate"
    }
  ],
  "final_summary": "You now have an isolated Python environment."
}
```


### Extract Product Information
Send a POST request to the `/api/product` endpoint.

**Using curl**:
```bash
curl -X POST "http://localhost:8000/api/product" \
     -H "Content-Type: application/json" \
     -d '{"text": "I found this amazing laptop on Amazon. It is the MacBook Pro 16. The price is $2499. The box is 14x10x2 inches."}'
```

**Response Example**:
```json
{
  "product_name": "MacBook Pro 16",
  "product_url": "Amazon",
  "trade_price": "$2499",
  "actual_price": null,
  "supplier": null,
  "dimension": "14x10x2 inches"
}
```


### Docker Deployment

1.  **Build and Run**:
    ```bash
    docker-compose up --build
    ```
    The API will be available at `http://localhost:8000`.

2.  **Accessing Ollama**:
    The setup uses `host.docker.internal` to allow the container to communicate with Ollama running on your host machine. Ensure Ollama is running (`ollama serve`).

### API Documentation
Visit `http://localhost:8000/docs` for the interactive Swagger UI.
