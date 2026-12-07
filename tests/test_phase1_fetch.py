from unittest.mock import patch

import pytest

from news_summarizer.phase1_fetch import fetch_articles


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
