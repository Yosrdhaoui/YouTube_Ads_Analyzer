import pandas as pd
import os
import sys

from app.Categ import Categorization
from app.SentimentAnalyzer import SentimentAnalyzer

os_path = os.path
sys.path.append(os_path.join("/Categ"))
sys.path.append(os_path.join("/SentimentAnalyzer"))


def TopicModeller(stats_json):
    Topics = ["price", "features", "design", "commercial"]

    def gather_comments(stats):
        """
        Gathers all the comments from different videos into one list of comments.

        Args:
            gathered_jsons (list of jsons): the list containing all the json files from your data folder
        """
        comments = stats.get("comments")
        comments_text = [comment.get("text") for comment in comments]
        return comments_text

    def get_final_categorizations(list_of_comm, list_of_topics):
        """
        Performs topic analysis and returns a dict regrouping relevent comments per topic

        Args:
            list_of_comm (list of str): list of comments to be analyzed
            list_of_topics (list of str): list of topics based of which the analysis is performed
        """
        categories = Categorization.SemiSupervisedTopicModeler(
            list_of_comm, list_of_topics
        ).categorize_comments()
        topics_dict = {topic: [] for topic in list_of_topics}

        for comm, top in zip(list_of_comm, categories):
            for topic in topics_dict.keys():
                if top == topic:
                    topics_dict.get(topic).append(comm)
        return topics_dict

    comments_text = gather_comments(stats_json)
    Final_result = get_final_categorizations(comments_text, Topics)
    Comms_per_topic = list(Final_result.values())
    analyzer = SentimentAnalyzer.SentimentAnalyzer()
    Sentiments = []
    for lst in Comms_per_topic:
        Sentiments.append(analyzer.analyze_sentiment(lst))

    Sent_Top_df = pd.DataFrame()
    for t in range(len(Topics)):
        Sentiments[t]["topic"] = f"{Topics[t]}"
        Senti_Topic_df = pd.concat([Sent_Top_df, Sentiments[t]], axis=0)
        Sent_Top_df = Senti_Topic_df

    return Senti_Topic_df
