import requests
import os
import random
from dotenv import load_dotenv
from instagrapi import Client
from PIL import Image

load_dotenv()

# Configuration
IG_USERNAME = os.getenv('INSTAGRAM_USERNAME')
IG_PASSWORD = os.getenv('INSTAGRAM_PASSWORD')
subreddits = ["animemes", "goodanimemes", "AnimeFunny"]

def get_image_from_reddit():
    """Récupère une image depuis Reddit SANS auth API"""
    try:
        subreddit = random.choice(subreddits)
        print(f"[+] Scraping r/{subreddit} sans auth API")
        
        # Utilise l'API publique sans authentification
        url = f"https://www.reddit.com/r/{subreddit}/hot.json?limit=25"
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        posts = data['data']['children']
        
        for post in posts:
            post_data = post['data']
            image_url = post_data['url']
            title = post_data['title']
            
            # Vérifie si c'est une image directe (jpg, png, jpeg)
            if image_url.endswith(('.jpg', '.jpeg', '.png')):
                if not post_data['stickied'] and not post_data['over_18']:
                    print(f"[+] Image trouvée: {title}")
                    
                    # Télécharge l'image
                    image_response = requests.get(image_url, timeout=10)
                    image_response.raise_for_status()
                    
                    filename = f"meme.{image_url.split('.')[-1]}"
                    
                    with open(filename, 'wb') as f:
                        f.write(image_response.content)
                    
                    return filename, title, subreddit
        
        print("[-] Aucune image directe trouvée")
        return None, None, None
        
    except Exception as e:
        print(f"[-] Erreur détaillée: {str(e)}")
        return None, None, None

def post_to_instagram(image_path, caption):
    """Poste sur Instagram avec gestion de la 2FA"""
    try:
        cl = Client()
        
        # Essaie de se connecter normalement d'abord
        try:
            cl.login(IG_USERNAME, IG_PASSWORD)
        except Exception as login_error:
            if "verification_code" in str(login_error):
                print("[📱] Instagram demande un code de vérification 2FA")
                print("[📱] Vérifie tes SMS/emails pour le code Instagram")
                verification_code = input("[↳] Entrez le code à 6 chiffres: ")
                cl.login(IG_USERNAME, IG_PASSWORD, verification_code=verification_code)
            else:
                raise login_error
        
        print("[✅] Connecté à Instagram")
        cl.photo_upload(image_path, caption)
        print("[✅] Photo postée avec succès!")
        cl.logout()
        return True
        
    except Exception as e:
        print(f"[❌] Erreur Instagram: {e}")
        return False

def main():
    print("[🚀] Démarrage du bot...")
    
    # Étape 1: Obtenir une image
    filename, title, subreddit = get_image_from_reddit()
    
    if filename and title and subreddit:
        print(f"[📸] Image téléchargée: {filename}")
        
        # Étape 2: Créer une légende
        caption = f"{title}\n\nCredit: r/{subreddit}\n#anime #meme #animemes #funny"
        print(f"[📝] Légende: {caption}")
        
        # Étape 3: Poster sur Instagram
        if post_to_instagram(filename, caption):
            print("[🎉] Post Instagram réussi!")
        else:
            print("[❌] Échec du post Instagram")
        
        # Étape 4: Nettoyer
        try:
            os.remove(filename)
            print("[🗑️] Fichier temporaire supprimé")
        except:
            print("[⚠️] Erreur suppression fichier")
    else:
        print("[❌] Aucune image à poster aujourd'hui")

if __name__ == "__main__":
    main()