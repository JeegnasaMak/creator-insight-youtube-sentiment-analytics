import pandas as pd
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
import os

nltk.download("vader_lexicon")

df = pd.read_csv("data/raw/comments_data.csv")

sia = SentimentIntensityAnalyzer()


def get_sentiment(text):

    score = sia.polarity_scores(str(text))["compound"]

    if score >= 0.05:
        return "Positive"

    elif score <= -0.05:
        return "Negative"

    else:
        return "Neutral"


df["sentiment"] = df["comment_text"].apply(get_sentiment)

df["sentiment_score"] = df["comment_text"].apply(
    lambda x: sia.polarity_scores(str(x))["compound"]
)

os.makedirs("data/processed", exist_ok=True)

output_path = "data/processed/comments_with_sentiment.csv"

df.to_csv(
    output_path,
    index=False
)

print("\n====================================")
print("SENTIMENT ANALYSIS COMPLETED")
print("====================================")

print("Total comments:", len(df))

print("\nOverall sentiment:")
print(df["sentiment"].value_counts())

print("\nSentiment by creator:")
print(
    pd.crosstab(
        df["creator_name"],
        df["sentiment"]
    )
)

print("\nFile saved at:")
print(os.path.abspath(output_path))