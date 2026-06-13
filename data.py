import snscrape.modules.twitter as sntwitter
import pandas as pd

query = "AAPL lang:en since:2024-01-01 until:2024-01-05"
limit = 10

tweets = []
for tweet in sntwitter.TwitterSearchScraper(query).get_items():
    if len(tweets) >= limit:
        break
    tweets.append([tweet.date, tweet.content])

df = pd.DataFrame(tweets, columns=["Date", "Tweet"])
print(df)
