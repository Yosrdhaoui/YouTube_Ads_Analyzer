import os
import json
from googleapiclient.discovery import build
from urllib.parse import urlparse, parse_qs

def scrape_youtube_data(api_key, video_url, output_folder="youtube_data"):
    """Scrape YouTube video data."""
    def get_video_id(url):
        """Extract video ID from YouTube URL."""
        parsed_url = urlparse(url)
        if parsed_url.hostname == "youtu.be":
            return parsed_url.path[1:]
        if parsed_url.hostname in ("www.youtube.com", "youtube.com"):
            if parsed_url.path == "/watch":
                return parse_qs(parsed_url.query)["v"][0]
        return None

    try:
        video_id = get_video_id(video_url)
        if not video_id:
            return {"error": "Invalid YouTube URL"}

        youtube = build("youtube", "v3", developerKey=api_key)
        video_request = youtube.videos().list(part="statistics,snippet", id=video_id)
        video_response = video_request.execute()

        if not video_response["items"]:
            return {"error": "Video not found"}

        video_stats = video_response["items"][0]["statistics"]
        video_content = video_response["items"][0]["snippet"]

        comments = []
        next_page_token = None

        while True:
            try:
                comment_request = youtube.commentThreads().list(
                    part="snippet,replies", videoId=video_id, maxResults=100, pageToken=next_page_token
                )
                comment_response = comment_request.execute()
                for item in comment_response["items"]:
                    comment = item["snippet"]["topLevelComment"]["snippet"]
                    replies = [
                        {
                            "author": reply["snippet"]["authorDisplayName"],
                            "text": reply["snippet"]["textDisplay"],
                            "likes": reply["snippet"]["likeCount"],
                            "published_at": reply["snippet"]["publishedAt"],
                        }
                        for reply in item.get("replies", {}).get("comments", [])
                    ]
                    comments.append(
                        {
                            "author": comment["authorDisplayName"],
                            "text": comment["textDisplay"],
                            "likes": comment["likeCount"],
                            "published_at": comment["publishedAt"],
                            "replies": replies,
                        }
                    )
                next_page_token = comment_response.get("nextPageToken")
                if not next_page_token:
                    break
            except Exception:
                comments = "Comments are disabled or not accessible"
                break

        scraped_data = {
            "video_id": video_id,
            "publishedDate": video_content.get("publishedAt", "N/A"),
            "title": video_content.get("title", "N/A"),
            "description": video_content.get("description", "N/A"),
            "views": video_stats.get("viewCount", "N/A"),
            "likes": video_stats.get("likeCount", "N/A"),
            "favorites": video_stats.get("favoriteCount", "N/A"),
            "comments_count": video_stats.get("commentCount", "N/A"),
            "comments": comments,
        }

        if not os.path.exists(output_folder):
            os.makedirs(output_folder)

        output_path = os.path.join(output_folder, f"{video_id}.json")
        with open(output_path, "w") as f:
            json.dump(scraped_data, f, indent=4)

        return scraped_data

    except Exception as e:
        return {"error": str(e)}
