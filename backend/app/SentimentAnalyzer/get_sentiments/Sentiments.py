import pandas as pd 
import json
import os
import sys
os_path=os.path
sys.path.append(os_path.join("/SentimentAnalyzer"))
from SentimentAnalyzer import SentimentAnalyzer
from datetime import datetime


def getpaths(root_dir):
        """" Gets all the files' paths from your directory """
    #root_dir = "youtube_data"
        path_list = []

        for dir_, _, files in os.walk(root_dir):
            for file_name in files:
                print(file_name)
                file_path= "youtube_data/"+ file_name
                path_list.append(file_path)
        return path_list
    
    
def join_data(paths):
    """" Put all json files from file list into a list of dicts """
    all_data=[]
    for p in paths:
        with open (p, 'r') as file:
            raw_data = json.load(file)
            all_data.append(raw_data)
    return all_data
input_folder = "youtube_data"
if not os.path.exists(input_folder):
    print("Please put your data in 'youtube_data' folder")

def handletime(time):
    """format datetime and split dates from time

    Args:
        time (str datetime): a string representation of iso time
    """
    # Parse the string into a datetime object
    dt = datetime.strptime(time, "%Y-%m-%dT%H:%M:%SZ")

    # Extract the date and time parts
    #date_part = dt.date()  # Returns a date object
    #time_part = dt.time()  # Returns a time object
    return dt



def get_sentiments(data):
    """Transform jsons into dataframes and perform sentiment analyis on comments with keeping track of time.

    Args:
        data (list of json files): list of all videos data.
    """
    All_data= join_data(getpaths("youtube_data/"))
    comments_info= []

    for i in range(len(All_data)):
        comment_info= All_data[i].get('comments')
        comments_info.append(comment_info)

    info_comments = [item for sublist in comments_info for item in sublist]
    dates=[]
    txt=[]
    for inf in range(len(info_comments)):
        try:
            dates.append(info_comments[inf].get("published_at"))
            txt.append(info_comments[inf].get("text"))
        except AttributeError:
            pass
        
    all_sentiments= pd.DataFrame(
        {
            "datetime": dates,
            "comments": txt
        }
    )
    analyzer= SentimentAnalyzer.SentimentAnalyzer()
    sentmnts= analyzer.analyze_sentiment(list(all_sentiments.comments))
    
    sentmnts["datetime"] = all_sentiments["datetime"].apply(handletime)
    sentmnts["date"] = sentmnts["datetime"].apply(lambda x: x[0])
    sentmnts["time"] = sentmnts["datetime"].apply(lambda x: x[1])
    
    return sentmnts
    
    
    
    
    


    




