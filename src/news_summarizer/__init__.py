import argparse
import os

from openai import APIStatusError, OpenAI

from news_summarizer.phase1_fetch import fetch_articles
from news_summarizer.phase2_summarize import summarize_article


def parse_args() -> argparse.Namespace:
    """Parse command-line flags for topic and article limit."""
    parser = argparse.ArgumentParser(
        description="Fetch and summarize Hacker News stories."
    )
    parser.add_argument("--topic", required=True, help="News topic to search")
    parser.add_argument(
        "--limit",
        type=int,
        default=3,
        help="Number of articles to fetch (default: 3)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    print("Fetching articles...")
    articles = fetch_articles(args.topic, limit=args.limit)

    if not articles:
        print("No articles found.")
        return

    print(f"Found {len(articles)} articles.")
    client = OpenAI(
        api_key=os.environ["GEMINI_API_KEY"],
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        timeout=15.0,
        max_retries=0,
    )

    for index, article in enumerate(articles, start=1):
        print(f"Summarizing {index}/{len(articles)}...")
        try:
            summary = summarize_article(
                article["text"],
                client=client,
                model="gemini-flash-lite-latest",
            )
        except APIStatusError as err:
            print(f"API error {err.status_code} at {err.response.url}:")
            print(err.response.text)
            return
        print(f"\n=== {article['title']} ===")
        print(article["url"])
        print(summary)
