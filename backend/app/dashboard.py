import json
from dash import Dash, html, dcc, callback, Output, Input, State
from get_sentiments.Sentiments import get_sentiments
from TopicModeller.TopicandSentiment import TopicModeller
from youtube_comments import scrape_video
import plotly.express as px
from datetime import datetime


API_KEY = "AIzaSyCTRHeWPp7n1LZnBlukUZPVOctqYAM-jzI"
output_folder = "youtube_data"

app = Dash()

app.layout = html.Div(
    [
        html.Div(
            [
                dcc.Input(id="input-on-submit", type="text"),
                html.Button("Analyze", id="submit-val", n_clicks=0),
            ],
            style={
                "display": "flex",
                "justifyContent": "center",
                "alignItems": "center",  # Ensures vertical alignment
                "gap": "10px",  # Adds spacing between the input and button
            },
        ),
        html.Div(
            [
                html.Div(id="Views-count"),
                html.Div(id="likes-count"),
                html.Div(id="comments-count"),
            ],
            style={
                "display": "flex",
                "justifyContent": "space-around",  # Adjust spacing between elements
                "alignItems": "center",  # Align vertically
                "gap": "20px",  # Adds extra space between elements
            },
        ),
        html.Div(
            [
                dcc.Graph(id="sentiment-topic-graph"),
                dcc.Graph(id="sentiment-over-time-graph"),
            ],
            style={
                "display": "flex",
                "flexDirection": "row",
                "justifyContent": "space-between",
                "alignItems": "center",
            },
        ),
    ]
)


@callback(
    Output("Views-count", "children"),
    Output("likes-count", "children"),
    Output("comments-count", "children"),
    Output("sentiment-topic-graph", "figure"),
    Output("sentiment-over-time-graph", "figure"),
    Input("submit-val", "n_clicks"),
    State("input-on-submit", "value"),
    prevent_initial_call=True,
)
def launch_scraping(n_clicks, value):
    json_path = scrape_video(value, API_KEY, output_folder)
    if json_path:
        with open(json_path, "r") as f:
            data = json.load(f)
        views = data["views"]
        likes = data["likes"]
        comments = data["comments_count"]
        topic_df = TopicModeller(data)
        summary_df = (
            topic_df.groupby("topic")["sentiment"]
            .agg(
                negative_count=lambda x: (x == "Negative").sum(),
                positive_count=lambda x: (x == "Positive").sum(),
            )
            .reset_index()
        )
        fig = px.bar(
            summary_df,
            x="topic",
            y=["negative_count", "positive_count"],
            title="Sentiments by Topic",
        )
        sentiment_over_time = get_sentiments(data)
        published_at = datetime.strptime(
            data.get("publishedDate"), "%Y-%m-%dT%H:%M:%SZ"
        )
        sentiment_over_time["week"] = (
            sentiment_over_time["datetime"] - published_at
        ).dt.days // 7
        sentiment_over_time = (
            sentiment_over_time.groupby("week")["sentiment"]
            .agg(
                negative_count=lambda x: (x == "Negative").sum(),
                positive_count=lambda x: (x == "Positive").sum(),
            )
            .reset_index()
        )
        fig2 = px.bar(
            sentiment_over_time,
            x="week",
            y=["negative_count", "positive_count"],
            title="Sentiments over time",
        )
        return (
            f"Views: {views}",
            f"Likes: {likes}",
            f"Comments: {comments}",
            fig,
            fig2,
        )
    return "", "", "", None, None


if __name__ == "__main__":
    app.run(debug=True)
