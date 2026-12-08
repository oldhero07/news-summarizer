import requests
from bs4 import BeautifulSoup

HN_SEARCH_URL = "https://hn.algolia.com/api/v1/search"


def fetch_articles(query: str, limit: int = 5) -> list[dict[str, str]]:
    """Fetch matching Hacker News stories as a list of simple dicts."""
    if not query.strip():
        raise ValueError("Search query cannot be empty.")

    response = requests.get(
        HN_SEARCH_URL,
        params={"query": query, "tags": "story", "hitsPerPage": limit},
        timeout=10,
    )
    response.raise_for_status()

    data = response.json()
    articles = []
    for hit in data.get("hits", []):
        title = (hit.get("title") or "").strip()
        if not title:
            continue

        url = hit.get("url") or (
            f"https://news.ycombinator.com/item?id={hit.get('objectID', '')}"
        )
        text = (hit.get("story_text") or "").strip()
        if not text:
            text = fetch_page_text(url) or title
        articles.append({"title": title, "url": url, "text": text})

    return articles


def fetch_page_text(url: str) -> str:
    """Fetch the text content of a web page."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException:
        return ""

    soup = BeautifulSoup(response.text, "html.parser")
    paragraphs = [p.get_text(" ", strip=True) for p in soup.find_all("p")]
    return " ".join(paragraphs)[:8000]
