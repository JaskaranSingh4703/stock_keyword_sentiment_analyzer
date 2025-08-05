# Stock Sentiment and Price Movement Analysis

This project analyzes stock-related news articles, calculates sentiment scores based on keywords, fetches corresponding stock price changes, and makes predictions about stock price movement.

---

## Project Structure

- **main.py**  
  Main entry point. Fetches news articles, extracts full text, scores sentiment, calculates price changes, and makes predictions. Outputs results to an Excel file.

- **news_scraper.py**  
  Uses NewsAPI to fetch recent news articles for a stock ticker and `newspaper3k` to extract full article text.

- **sentiment_score.py**  
  Loads a keyword sentiment dictionary and scores text based on keyword matches.

- **price_analysis.py**  
  Downloads historical minute-level stock price data using yfinance and calculates percent changes after news publication at 1 hour, 4 hours, 1 week, and end of day (EOD).

- **keyword_sentiment_dict.json**  
  JSON file containing positive, negative, and neutral keywords used for sentiment scoring.

---

## Dependencies

- Python 3.8 or higher
- Packages (install via pip):
- Additional dependencies for newspaper3k

```bash
pip install pandas yfinance newsapi-python newspaper3k openpyxl
pip install lxml[html_clean]
```
---

## Setup

- To use this project, you need an API key from NewsAPI (newsapi.org)
- Open news_scraper.py and set your API key as a environment variable by replacing the placeholder
  - os.environ["NEWSAPI_KEY"] = "YOUR_NEWSAPI_KEY_HERE"
    - Make sure to replace "YOUR_NEWSAPI_KEY_HERE" with your actual API key

---

## How to Run

- Run the main script from the terminal by providing:
  - --ticker (the stock ticker symbol to analyze, e.g., AAPL)
  - --keywords (the JSON file with sentiment keywords)
    - Example:
    - python main.py --ticker AAPL --keywords keyword_sentiment_dict.json
      - This will generate an Excel file named output_AAPL.xlsx containing the results

---

## Output

- The Excel output file includes the following columns:
  - ticker, title, publishedAt, sentiment_score, 1h, 4h, 1w, EOD, prediction