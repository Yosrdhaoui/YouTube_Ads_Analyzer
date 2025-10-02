from collections import defaultdict

# def get_sentiment_trends(data):
#     sentiment_trends = defaultdict(lambda: {"positive": 0, "negative": 0, "neutral": 0})
#     for comment in data['comments']:
#         week = comment['week']
#         sentiment = comment['sentiment_type']
#         sentiment_trends[week][sentiment] += 1
#     return [
#         {"week": week, **counts} for week, counts in sorted(sentiment_trends.items())
#     ]

def aggregate_data(scraped_data):
    try:
        # Rassembler les données principales
        video_info = {
            "title": scraped_data["title"],
            "views": scraped_data["views"],
            "likes": scraped_data["likes"],
            "description": scraped_data["description"],
            "nbComments" : scraped_data["comments_count"],
            "publishedDate" :scraped_data["publishedDate"],
            "favorites": scraped_data["favorites"]
        }

        # Analyse des sentiments sur les commentaires
        # if "comments" in scraped_data and scraped_data["comments"]:
        #     sentiment_results = analyze_sentiment(scraped_data["comments"])
        #     video_info.update(sentiment_results)

        
        # sentiment_trends = get_sentiment_trends(scraped_data)
        # print(sentiment_trends)
        return video_info 

    except Exception as e:
        return {"error": str(e)}