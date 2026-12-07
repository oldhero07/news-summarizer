from openai import OpenAI

INSTRUCTIONS = (
    "Summarize the article in 3-5 concise bullet points. "
    "Keep the article's language and do not add facts that aren't in the article."
)


def summarize_article(article_text: str, *, client: OpenAI, model: str) -> str:
    # here, article text is a positional argument,
    # while arguments after * (client and model) are keyword-only arguments- need to be named.
    if not article_text.strip():
        raise ValueError("Article text cannot be empty.")

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": INSTRUCTIONS},
            {"role": "user", "content": article_text},
        ],
    )
    summary = (
        response.choices[0].message.content or ""
    ).strip()  # strip()- removes leading and trailing whitespace from the summary.

    if not summary:
        raise RuntimeError("The model returned an empty summary.")

    return summary
