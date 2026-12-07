# News Summarizer

A simple Python CLI tool that fetches Hacker News stories for a topic and summarizes them in 3–5 bullet points using Gemini (via the OpenAI-compatible API).

## Project Structure

- `src/news_summarizer/phase1_fetch.py` — Fetches matching stories from the Hacker News API
- `src/news_summarizer/phase2_summarize.py` — Summarizes text into concise bullet points
- `src/news_summarizer/__init__.py` — CLI entry point (`news-summarizer`) connecting Phase 1 and Phase 2
- `tests/` — Mocked `pytest` unit tests

## Setup

1. Install dependencies:
   ```bash
   uv sync
   ```
2. Create a `.env` file in the project root with your Gemini API key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

## Usage

```bash
uv run --env-file .env news-summarizer --topic python --limit 3
```

See all options:
```bash
uv run news-summarizer --help
```

## Running Tests

```bash
uv run pytest
```
