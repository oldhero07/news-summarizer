from unittest.mock import Mock

import pytest

from news_summarizer.phase2_summarize import summarize_article


def test_summary_is_trimmed():
    client = Mock()
    client.chat.completions.create.return_value.choices = [
        Mock(message=Mock(content="  - Key fact  "))
    ]  # mock gives false client that uses same functions as original specified by us and its return value

    result = summarize_article(
        "An article about a key fact.",
        client=client,
        model="test-model",
    )

    assert result == "- Key fact"


def test_empty_article_is_rejected():
    client = Mock()

    with pytest.raises(ValueError):
        summarize_article("  ", client=client, model="test-model")

    client.chat.completions.create.assert_not_called()


def test_empty_model_summary_raises_runtime_error():
    client = Mock()
    client.chat.completions.create.return_value.choices = [
        Mock(message=Mock(content="   "))
    ]

    with pytest.raises(RuntimeError):
        summarize_article(
            "An article with real text.",
            client=client,
            model="test-model",
        )
