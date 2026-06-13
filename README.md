# senti-stock-price

A Python project for collecting and analyzing tweets related to stock symbols.

## Overview

This project collects recent tweets mentioning a specific stock ticker symbol using the `snscrape` library and organizes the data into a structured format for further analysis. It focuses on scraping tweets within a specified date range and language filter.

## Features

- Scrapes tweets for a given stock ticker symbol.
- Filters tweets by language (English) and date range.
- Limits the number of collected tweets.
- Stores scraped tweet data (date and content) in a pandas DataFrame.

## Tech Stack

- Python
- snscrape (Twitter scraping module)
- pandas (data manipulation)

## Folder Structure

- `data.py`: Contains the main script to scrape tweets and create a DataFrame with the tweet date and content.

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd senti-stock-price
   ```
2. Install the required dependencies:
   ```bash
   pip install snscrape pandas
   ```

## Usage

Run the script to scrape tweets related to the "AAPL" stock symbol from January 1 to January 5, 2024, and display them:

```bash
python data.py
```

The script will output a DataFrame containing the date and content of each tweet.

## Status

This project is under active development.