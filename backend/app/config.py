
import os
from dotenv import load_dotenv

# Charger les variables d'environnement à partir du fichier .env
load_dotenv()
class Config:
    API_KEY = os.getenv("YOUTUBE_API_KEY", "YOUR_API_KEY")
    JSON_OUTPUT_FOLDER = os.getenv("JSON_OUTPUT_FOLDER", "youtube_data")
