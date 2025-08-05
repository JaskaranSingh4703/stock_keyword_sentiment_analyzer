import pandas as pd
from datetime import datetime, timezone
from news_scraper import fetch_news, fetch_full_text
from sentiment_score import load_keyword_dict, score_sentiment
from price_analysis import price_changes


def prediction_function(sentiment_score, price_changes):
    """
    prediction based on sentiment score and End-Of-Day price change.
    """
    eod_change = price_changes.get("EOD")  # Get EOD price change

    if eod_change is None:
        return "uncertain"

    # Basic heuristic rules for prediction
    if sentiment_score > 1 and eod_change > 0.5:
        return "very likely rise"
    elif sentiment_score > 0 and eod_change > 0:
        return "likely rise"
    elif sentiment_score < -1 and eod_change < -0.5:
        return "very likely fall"
    elif sentiment_score < 0 and eod_change < 0:
        return "likely fall"
    else:
        return "uncertain"


def main(ticker, keywords_json):
    # Load sentiment keywords from JSON file
    kwdict = load_keyword_dict(keywords_json)

    # Fetch news articles for the given ticker
    articles = fetch_news(ticker)

    rows = []
    for art in articles:
        pub = art.get("publishedAt")
        dt = pd.to_datetime(pub)
        dt = dt.tz_convert(timezone.utc)  # Normalize to UTC

        url = art.get("url")
        title = art.get("title", "")

        # Download full article text
        text = fetch_full_text(url)

        # Calculate sentiment score based on keyword matches
        sent = score_sentiment(text, kwdict)

        # Get stock price changes at various time intervals after article published
        changes = price_changes(ticker, dt)

        # Generate prediction label
        prediction = prediction_function(sent, changes)

        # Add all data into a row for the output DataFrame
        rows.append({
            "ticker": ticker,
            "title": title,
            "publishedAt": dt.isoformat(),
            "sentiment_score": sent,
            **changes,
            "prediction": prediction
        })

    # Convert all rows into a DataFrame
    df = pd.DataFrame(rows)

    # Export results to Excel file
    df.to_excel("output_AAPL.xlsx", index=False)

    # Print first few results for quick inspection
    print(df.head())


if __name__ == "__main__":
    import argparse

    # Command-line arguments for ticker and keywords file path
    parser = argparse.ArgumentParser()
    parser.add_argument("--ticker", required=True, help="Stock ticker symbol")
    parser.add_argument("--keywords", required=True, help="Path to keywords JSON file")

    args = parser.parse_args()
    main(args.ticker.upper(), args.keywords)
