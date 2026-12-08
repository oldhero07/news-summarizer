from unittest.mock import patch

import pytest

from news_summarizer.phase1_fetch import fetch_articles, fetch_page_text


def test_fetch_articles_returns_clean_list():
    # 1. Arrange: fake what response.json() returns
    fake_json = {
        "hits": [
            {
                "title": "Python 3.14 Released",
                "url": "https://example.com/py",
                "story_text": "Details about Python.",
            }
        ]
    }
    # unlike catch = Mock(), we use patch() for http requests to avoid making real network calls in tests
    with patch("news_summarizer.phase1_fetch.requests.get") as mock_get:
        mock_get.return_value.json.return_value = fake_json

        # 2. Act: call our real function
        articles = fetch_articles("python", limit=1)

    # 3. Assert: check the cleaned output
    assert articles == [
        {
            "title": "Python 3.14 Released",
            "url": "https://example.com/py",
            "text": "Details about Python.",
        }
    ]


def test_empty_query_raises_value_error():
    with pytest.raises(ValueError):
        fetch_articles("  ", limit=1)


def test_fetch_page_text_extracts_paragraphs():
    # 1. Arrange: fake raw HTML returned by response.text
    fake_html = (
        "<html><body><h1>Title</h1>"
        "<p>First paragraph.</p><p>Second paragraph.</p>"
        "</body></html>"
    )

    with patch("news_summarizer.phase1_fetch.requests.get") as mock_get:
        mock_get.return_value.text = fake_html

        # 2. Act: call fetch_page_text
        text = fetch_page_text("https://example.com/article")

    # 3. Assert: only <p> text is extracted and joined cleanly
    assert text == "First paragraph. Second paragraph."
