import praw
import os
from dotenv import load_dotenv

load_dotenv()

print("Test de connexion Reddit...")
print(f"Client ID: {os.getenv('REDDIT_CLIENT_ID')}")
print(f"User Agent: {os.getenv('REDDIT_USER_AGENT')}")

reddit = praw.Reddit(
    client_id=os.getenv('REDDIT_CLIENT_ID'),
    client_secret=os.getenv('REDDIT_CLIENT_SECRET'),
    user_agent=os.getenv('REDDIT_USER_AGENT')
)

# Test simple
try:
    subreddit = reddit.subreddit("animemes")
    print(f"✅ Connexion réussie! Subreddit: {subreddit.display_name}")
    print(f"✅ Authentifié en tant que: {reddit.user.me()}")
except Exception as e:
    print(f"❌ Erreur de connexion: {e}")