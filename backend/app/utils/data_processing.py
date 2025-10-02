from datetime import datetime
from collections import defaultdict
from sklearn.feature_extraction.text import CountVectorizer

from app.utils.analyse_sentiments import analyze_sentiment


# Process data: Add sentiment and week information
def process_comments(data):
    published_date = datetime.fromisoformat(data["publishedDate"].replace("Z", "+00:00"))
    for comment in data['comments']:
        comment['published_at'] = datetime.fromisoformat(comment['published_at'].replace("Z", "+00:00"))
        comment['week'] = (comment['published_at'] - published_date).days // 7
        comment['sentiment_polarity'], comment['sentiment_type'] = analyze_sentiment(comment['text'])
    return data


# Get counts of comments per sentiment type per week
def get_sentiment_trends(data):
    sentiment_trends = defaultdict(lambda: {"positive": 0, "negative": 0, "neutral": 0})
    for comment in data['comments']:
        week = comment['week']
        sentiment = comment['sentiment_type']
        sentiment_trends[week][sentiment] += 1
    return [
        {"week": week, **counts} for week, counts in sorted(sentiment_trends.items())
    ]


# Find the most negative week
def get_most_negative_week(data):
    negative_comments_per_week = defaultdict(int)
    for comment in data['comments']:
        if comment['sentiment_type'] == 'negative':
            week = comment['week']
            negative_comments_per_week[week] += 1
    most_negative_week = max(negative_comments_per_week, key=negative_comments_per_week.get)
    return most_negative_week, negative_comments_per_week[most_negative_week]

# Generate keyword frequency for negative sentiment per week
def get_negative_keywords_per_week(data):
    vectorizer = CountVectorizer(stop_words='english', max_features=20)
    weekly_negative_text = defaultdict(str)
    for comment in data['comments']:
        if comment['sentiment_type'] == 'negative':
            week = comment['week']
            weekly_negative_text[week] += " " + comment['text']
    negative_keywords_per_week = {}
    for week, text in weekly_negative_text.items():
        word_counts = vectorizer.fit_transform([text])
        keywords = vectorizer.get_feature_names_out()
        counts = word_counts.toarray().sum(axis=0)
        negative_keywords_per_week[week] = dict(zip(keywords, counts))
    return negative_keywords_per_week


def get_most_liked_comments(data):
    return sorted(
        [
            {
                "text": comment["text"],
                "likes": comment.get("likes", 0),
                "sentiment_type": comment["sentiment_type"],
                "sentiment_polarity": comment["sentiment_polarity"],
            }
            for comment in data['comments'] if comment.get("likes", 0) > 0
        ],
        key=lambda x: x["likes"],
        reverse=True,
    )

# Calculate weekly likes trends
def get_weekly_likes_trend(data):
    weekly_likes = defaultdict(lambda: {"positive": 0, "negative": 0, "neutral": 0})
    for comment in data['comments']:
        week = comment['week']
        sentiment = comment['sentiment_type']
        weekly_likes[week][sentiment] += comment.get("likes", 0)
    return [
        {"week": week, **likes} for week, likes in sorted(weekly_likes.items())
    ]