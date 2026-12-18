# app/youtube_search.py
import os
import urllib.parse
from googleapiclient.discovery import build

YOUTUBE_API_KEY = os.environ.get("YOUTUBE_API_KEY", "Your Youtube API Key")

# Curated popular music tracks with direct playback for each emotion
DEFAULT_EMOTION_VIDEOS = {
    "Happy": {
        "videoId": "ZbZSe6N_BXs",
        "title": "Pharrell Williams - Happy (Upbeat Pop)"
    },
    "Sad": {
        "videoId": "RBumgq5yVrA",
        "title": "Passenger - Let Her Go (Acoustic Guitar / Emotional)"
    },
    "Angry": {
        "videoId": "eVTXPUF4Oz4",
        "title": "Linkin Park - In The End (Intense Rock)"
    },
    "Fear": {
        "videoId": "lTRiuFIWV54",
        "title": "Calming Anxiety Relief & Peaceful Ambient Music"
    },
    "Surprise": {
        "videoId": "IcrbM1l_BoI",
        "title": "Avicii - Wake Me Up (Energetic Dance)"
    },
    "Neutral": {
        "videoId": "jfKfPfyJRdk",
        "title": "Lofi Girl - Chill Lo-Fi Beats to Relax/Study"
    },
    "Disgust": {
        "videoId": "hTWKbfoikeg",
        "title": "Nirvana - Smells Like Teen Spirit (Alternative Rock)"
    }
}

def search_youtube_music(query, emotion="Neutral"):
    """
    Finds YouTube song for the given query/emotion.
    Returns a dict with watch_url, embed_url, search_url, video_id, and title.
    """
    video_id = None
    title = query

    # 1. If a valid API key is present, try YouTube Data API
    if YOUTUBE_API_KEY and YOUTUBE_API_KEY != "Your Youtube API Key":
        try:
            youtube = build('youtube', 'v3', developerKey=YOUTUBE_API_KEY)
            request = youtube.search().list(
                q=query,
                part='snippet',
                type='video',
                maxResults=1,
                videoCategoryId="10"
            )
            response = request.execute()
            items = response.get('items', [])
            if items:
                video_id = items[0]['id']['videoId']
                title = items[0]['snippet'].get('title', query)
        except Exception as e:
            print(f"Error using YouTube API: {e}. Falling back to curated emotion tracks...")

    # 2. Fallback to curated track for this emotion
    if not video_id:
        curated = DEFAULT_EMOTION_VIDEOS.get(emotion, DEFAULT_EMOTION_VIDEOS["Neutral"])
        video_id = curated["videoId"]
        title = curated["title"]

    encoded_query = urllib.parse.quote(query)
    watch_url = f"https://www.youtube.com/watch?v={video_id}&autoplay=1"
    search_url = f"https://www.youtube.com/results?search_query={encoded_query}"
    embed_url = f"https://www.youtube.com/embed/{video_id}?autoplay=1&enablejsapi=1"

    return {
        "video_id": video_id,
        "title": title,
        "watch_url": watch_url,
        "search_url": search_url,
        "embed_url": embed_url,
        "query": query,
        "emotion": emotion
    }
