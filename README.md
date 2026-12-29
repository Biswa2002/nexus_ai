# Nexus AI

Nexus AI is a FastAPI service powered by Google Gemini. It supports general chat
responses and structured customer-support ticket analysis.

## Requirements

- Python 3.12 or newer
- A Google Gemini API key
- [uv](https://docs.astral.sh/uv/)

## Setup

From the project directory:

```powershell
uv sync
```

Create a `.env` file and add your Gemini credentials:

```dotenv
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

`GEMINI_MODEL` is optional and defaults to `gemini-2.5-flash`.

## Run

Start the development server:

```powershell
uv run uvicorn app.main:app --reload
```

Open:

- API: http://127.0.0.1:8000
- Interactive docs: http://127.0.0.1:8000/docs

## Chat endpoint

Send a chat message with:

```powershell
curl.exe -X POST http://127.0.0.1:8000/chat ^
  -H "Content-Type: application/json" ^
  -d "{\"message\":\"Hello\"}"
```

Example response:

```json
{
  "response": "Hello! How can I help you?"
}
```

## Ticket analysis endpoint

Analyze a customer support message with:

```powershell
curl.exe -X POST http://127.0.0.1:8000/analyze-ticket ^
  -H "Content-Type: application/json" ^
  -d "{\"message\":\"I was charged twice for my subscription\"}"
```

The Gemini response is validated as structured JSON:

```json
{
  "category": "Billing",
  "priority": "high",
  "sentiment": "negative",
  "summary": "The customer reports being charged twice for a subscription."
}
```

Supported ticket fields:

- `category`: Issue category
- `priority`: `low`, `medium`, or `high`
- `sentiment`: `positive`, `neutral`, or `negative`
- `summary`: Short description of the issue