import praw
import os
import requests
from instagrapi import Client
from PIL import Image
import time
import random
from dotenv import load_dotenv
import time
# ...
time.sleep(2)  # Délai de 2 secondes avant de commencer
# Charge les variables d'environnement depuis un fichier .env
load_dotenv()
# Récupère les variables d'environnement
reddit_client_id = os.getenv('REDDIT_CLIENT_ID')
reddit_client_secret = os.getenv('REDDIT_CLIENT_SECRET')
reddit_user_agent = os.getenv('REDDIT_USER_AGENT')
ig_username = os.getenv('INSTAGRAM_USERNAME')
ig_password = os.getenv('INSTAGRAM_PASSWORD')

# Liste des subreddits à scraper
subreddits = ["animemes", "goodanimemes", "AnimeFunny"]

def get_image_from_reddit():
    # Se connecter à Reddit
    reddit = praw.Reddit(
        client_id=reddit_client_id,
        client_secret=reddit_client_secret,
        user_agent="python-bot/1.0"  # ← User-Agent très simple
    )

    # Choisir un subreddit au hasard
    subreddit_name = random.choice(subreddits)
    subreddit = reddit.subreddit(subreddit_name)

    print(f"[+] Scraping le subreddit : r/{subreddit_name}")

    # Récupérer les posts "hot" ou "top"
    # 'top' peut être paramétré sur 'day', 'week', etc. pour de meilleurs memes.
    for submission in subreddit.hot(limit=20):
        # Vérifier si le post est une image (URL se terminant par .jpg, .png, etc.)
        if submission.url.endswith(('jpg', 'jpeg', 'png')):
            # Vérifier que le post n'est pas épinglé ou NSFW
            if not submission.stickied and not submission.over_18:
                image_url = submission.url
                title = submission.title
                # Télécharger l'image
                image_data = requests.get(image_url).content
                image_filename = f"downloaded_image.{submission.url.split('.')[-1]}"

                with open(image_filename, 'wb') as handler:
                    handler.write(image_data)

                print(f"[+] Image téléchargée : {title}")
                # Retourne le nom du fichier et le titre pour la légende
                return image_filename, title, subreddit_name

    # Si aucune image n'est trouvée
    print("[-] Aucune image trouvée aujourd'hui.")
    return None, None, None

def post_to_instagram(image_path, caption):
    # Se connecter à Instagram
    cl = Client()
    try:
        cl.login(ig_username, ig_password)
        print("[+] Connecté à Instagram avec succès.")

        # Vérifier et convertir l'image si nécessaire (format carré pour IG)
        im = Image.open(image_path)
        # Ici, tu peux ajouter du code pour redimensionner ou mettre en carré l'image

        # Poster l'image
        cl.photo_upload(image_path, caption)
        print("[+] Photo postée avec succès !")

    except Exception as e:
        print(f"[-] Une erreur s'est produite lors du post sur Instagram : {e}")
    finally:
        cl.logout()

def main():
    # Étape 1: Obtenir une image de Reddit
    image_filename, title, subreddit_name = get_image_from_reddit()

    if image_filename:
        # Étape 2: Créer une légende
        # Tu peux personnaliser la légende comme tu veux !
        caption = f"{title} \n.\n.\n.\n Credit: r/{subreddit_name} \n#anime #meme #animemes #weeb #funny #japan"
        print(f"[+] Légende : {caption}")

        # Étape 3: Poster sur Instagram
        post_to_instagram(image_filename, caption)

        # Étape 4: Nettoyer (supprimer l'image téléchargée)
        os.remove(image_filename)
        print("[+] Image temporaire supprimée.")

    # Attendre avant la prochaine exécution (ex: 4 heures)
    # delay = 4 * 60 * 60  # 4 heures en secondes
    # print(f"[+] Prochain post dans {delay/3600} heures.")
    # time.sleep(delay)

if __name__ == "__main__":
    main()