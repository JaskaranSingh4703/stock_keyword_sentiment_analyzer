from newsapi import NewsApiClient
from newspaper import Article
import os

# Set the NewsAPI key as an environment variable (SET YOUR API KEY HERE)
os.environ["NEWSAPI_KEY"] = "YOUR_NEWSAPI_KEY_HERE"

# Retrieve the API key from environment variables
NEWSAPI_KEY = os.getenv("NEWSAPI_KEY")


def fetch_news(ticker, from_days=7, page_size=100):
    """
    Fetch news articles related to the given ticker symbol using NewsAPI.
    """
    newsapi = NewsApiClient(api_key=NEWSAPI_KEY)

    # Query for articles mentioning the ticker, in English, sorted by recent
    articles = newsapi.get_everything(
        q=ticker,
        language="en",
        page_size=page_size,
        from_param=None,
        to=None,
        sort_by="publishedAt"
    )

    # Return list of article dicts (empty list if none)
    return articles.get("articles", [])


def fetch_full_text(url):
    """
    Download and parse the full text of a news article from its URL using newspaper3k.
    """
    try:
        article = Article(url)
        article.download()
        article.parse()
        return article.text
    except Exception as e:
        # Print error but continue
        print(f"[Error] fetching full article for {url}: {e}")
        return ""
