def get_image_from_reddit():
    """Récupère une image depuis Reddit SANS auth"""
    try:
        subreddit = random.choice(["animemes", "goodanimemes"])
        print(f"[+] Scraping r/{subreddit} sans auth")
        
        # API sans authentification
        url = f"https://www.reddit.com/r/{subreddit}/hot.json?limit=25"
        headers = {'User-Agent': 'my-bot-v1'}
        
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        data = response.json()
        posts = data['data']['children']
        
        for post in posts:
            post_data = post['data']
            image_url = post_data['url']
            title = post_data['title']
            
            # Vérifie si c'est une image directe
            if image_url.endswith(('.jpg', '.jpeg', '.png')):
                if not post_data['stickied'] and not post_data['over_18']:
                    print(f"[+] Image trouvée: {title}")
                    
                    # Télécharge l'image
                    image_data = requests.get(image_url).content
                    filename = f"meme.{image_url.split('.')[-1]}"
                    
                    with open(filename, 'wb') as f:
                        f.write(image_data)
                    
                    return filename, title, subreddit
        
        print("[-] Aucune image trouvée")
        return None, None, None
        
    except Exception as e:
        print(f"[-] Erreur détaillée: {e}")
        return None, None, None