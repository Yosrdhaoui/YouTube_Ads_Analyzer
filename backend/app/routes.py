import json
from flask import Blueprint, Flask, request, jsonify
from flask_cors import CORS
import plotly
from app.config import Config
from app.scraping.scraper import scrape_youtube_data
from app.processing.data_aggregator import aggregate_data
from app.get_sentiments.Sentiments import get_sentiments
from app.utils.data_processing import get_most_liked_comments, get_most_negative_week, get_negative_keywords_per_week, get_sentiment_trends, get_weekly_likes_trend, process_comments
from app.TopicModeller.TopicandSentiment import TopicModeller
from datetime import datetime
import plotly.express as px


bp = Blueprint("api", __name__)
# app = Flask(__name__)
# CORS(app) 
# CORS(app, resources={r"/api/*": {"origins": "http://localhost:3000"}})

@bp.route("/api/dashboard", methods=['POST'])
def get_dashboard_data():
    try:
        data = request.json
        print(data)
        video_url = data.get("url")

        if not video_url:
            return jsonify({"error": "Missing video URL"}), 400

        # Étape 1 : Scraping
        scraped_data = scrape_youtube_data(Config.API_KEY, video_url, Config.JSON_OUTPUT_FOLDER)
        # print(scraped_data)
        # if "error" in scraped_data:
        #     return jsonify(scraped_data), 500

        # Étape 2 : Traitement des données
        video_infos = aggregate_data(scraped_data)
        print("dashboard_data",video_infos)

        # Step 2: Process comments for insights
        processed_data = process_comments(scraped_data)
        # print("processed_data",processed_data)

        # Step 3: Generate insights
        sentiment_trends = get_sentiment_trends(processed_data)
        #print("sentiment_trends",sentiment_trends)
        most_negative_week, negative_count = get_most_negative_week(processed_data)
        # Perform topic modeling
        topic_df = TopicModeller(scraped_data)
        #print("topic modeling", topic_df)
        # Effectuer le traitement similaire à celui dans votre code
        summary_df = (
        topic_df.groupby("topic")["sentiment"]
        .agg(
            negative_count=lambda x: (x == "Negative").sum(),
            positive_count=lambda x: (x == "Positive").sum(),
        )
        .reset_index()
    )

        # sentiment_over_time = get_sentiments(scraped_data)
        # print("sentiment_over_time", sentiment_over_time)

        # published_date = scraped_data.get("publishedDate")
        # if hasattr(published_date, 'strftime'):
        #     published_date = published_date.strftime("%Y-%m-%dT%H:%M:%SZ")
        
        # published_at = datetime.strptime(published_date, "%Y-%m-%dT%H:%M:%SZ")
        # print("published_at", published_at)
        # sentiment_over_time["week"] = (sentiment_over_time["datetime"] - published_at).dt.days // 7
    
        # sentiment_summary = sentiment_over_time.groupby("week")["sentiment"].agg(
        #     negative_count=lambda x: (x == "Negative").sum(),
        #     positive_count=lambda x: (x == "Positive").sum()
        # ).reset_index()

        # graph_data = {
        #     'weeks': sentiment_summary['week'].tolist(),
        #     'negative_counts': sentiment_summary['negative_count'].tolist(),
        #     'positive_counts': sentiment_summary['positive_count'].tolist()
        # }

        # Convertir le DataFrame en JSON
        summary_json_df = summary_df.to_json(orient="records")
        # Conversion en liste de dictionnaires
        summary_json = json.loads(summary_json_df)
        # Aggregate data for frontend
        dashboard_data = {
            "video_infos" :video_infos,
            "sentiment_trends": sentiment_trends,
            #"most_negative_week": {"week": most_negative_week, "count": negative_count},
            "topic_modeling_result":summary_json,
            # "graph" :graph_data
        }

        return jsonify(dashboard_data)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@bp.route('/get_sentiment_analysis', methods=['GET'])
def get_sentiment_analysis():
    # Your existing get_sentiments function
    sentiments_df = get_sentiments()
    
    # Convert DataFrame to list of dictionaries for JSON serialization
    sentiment_data = sentiments_df.to_dict(orient='records')
    
    return jsonify(sentiment_data)


