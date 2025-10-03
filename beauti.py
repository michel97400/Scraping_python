from bs4 import BeautifulSoup
import undetected_chromedriver as uc
import pandas as pd
import time
import random

def scraper_leboncoin_hybrid():
    """
    Scraper hybride : undetected-chromedriver + BeautifulSoup
    """
    print("🚀 Démarrage du scraper hybride...")
    
    # ✅ Configuration d'undetected-chromedriver
    options = uc.ChromeOptions()
    options.add_argument("--no-first-run")
    options.add_argument("--no-service-autorun")
    options.add_argument("--disable-blink-features=AutomationControlled")
    
    driver = None
    
    try:
        # ✅ Étape 1 : Créer le driver furtif avec version spécifique
        print("📱 Lancement du navigateur furtif...")
        # Forcer la version compatible
        driver = uc.Chrome(options=options, version_main=140)
        
        # ✅ Étape 2 : Accéder à la page avec protection anti-détection
        url = "https://www.leboncoin.fr/recherche?text=gaming"
        print(f"🌐 Accès à: {url}")
        
        driver.get(url)
        
        # ✅ Étape 3 : Attendre comme un humain
        wait_time = random.uniform(3, 7)
        print(f"⏳ Attente de {wait_time:.1f} secondes...")
        time.sleep(wait_time)
        
        # ✅ Étape 4 : Vérifier si on a contourné Cloudflare
        page_title = driver.title
        page_source = driver.page_source
        
        print(f"📄 Titre de la page: {page_title}")
        
        # Vérifier les signes de blocage
        blocked_indicators = ["please enable js", "unusual activity", "access denied"]
        is_blocked = any(indicator in page_source.lower() for indicator in blocked_indicators)
        
        if is_blocked:
            print("❌ Encore bloqué par Cloudflare")
            return None
        
        print("✅ Cloudflare contourné avec succès !")
        
        # ✅ Étape 5 : Récupérer le HTML complet avec Selenium
        html_content = driver.page_source
        print(f"📦 HTML récupéré: {len(html_content)} caractères")
        
        # ✅ Étape 6 : Passer à BeautifulSoup pour l'analyse
        print("🔍 Analyse avec BeautifulSoup...")
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # ✅ Étape 7 : Extraire les données des annonces
        # Chercher les annonces (adaptez les sélecteurs selon la structure réelle)
        annonces = soup.find_all('div', {'data-test-id': 'aditem'})  # Exemple de sélecteur
        
        if not annonces:
            # Essayer d'autres sélecteurs
            annonces = soup.find_all('article')
            if not annonces:
                annonces = soup.find_all('div', class_=lambda x: x and 'ad' in x.lower())
        
        print(f"🎯 Annonces trouvées: {len(annonces)}")
        
        # ✅ Étape 8 : Extraire les détails avec BeautifulSoup
        data = []
        
        for i, annonce in enumerate(annonces[:10]):  # Limiter à 10 pour le test
            try:
                # Titre
                title_element = annonce.find('h3') or annonce.find('h2') or annonce.find(text=True)
                title = title_element.get_text(strip=True) if hasattr(title_element, 'get_text') else str(title_element).strip()
                
                # Prix
                price_element = annonce.find(text=lambda x: x and '€' in str(x))
                price = str(price_element).strip() if price_element else "Prix non trouvé"
                
                # Lien
                link_element = annonce.find('a', href=True)
                link = link_element['href'] if link_element else "Lien non trouvé"
                if link.startswith('/'):
                    link = "https://www.leboncoin.fr" + link
                
                # Stocker les données
                annonce_data = {
                    'titre': title[:100],  # Limiter la longueur
                    'prix': price,
                    'lien': link
                }
                data.append(annonce_data)
                
                print(f"  📋 Annonce {i+1}: {title[:50]}... - {price}")
                
            except Exception as e:
                print(f"  ❌ Erreur annonce {i+1}: {e}")
                continue
        
        # ✅ Étape 9 : Sauvegarder avec pandas
        if data:
            df = pd.DataFrame(data)
            df.to_csv('leboncoin_hybrid_scraping.csv', index=False, encoding='utf-8')
            print(f"\n💾 {len(data)} annonces sauvegardées dans 'leboncoin_hybrid_scraping.csv'")
            
            print("\n📊 Aperçu des données:")
            print(df.head())
            
            return df
        else:
            print("❌ Aucune donnée extraite")
            # Sauvegarder le HTML pour debug
            with open('debug_page.html', 'w', encoding='utf-8') as f:
                f.write(html_content)
            print("🔧 Page sauvegardée dans 'debug_page.html' pour analyse")
            return None
            
    except Exception as e:
        print(f"❌ Erreur générale: {e}")
        return None
        
    finally:
        # ✅ Fermer le navigateur
        if driver:
            print("🔒 Fermeture du navigateur...")
            driver.quit()

# ✅ Test avec gestion d'erreur
if __name__ == "__main__":
    print("=" * 60)
    print("SCRAPER HYBRIDE : undetected-chromedriver + BeautifulSoup")
    print("=" * 60)
    
    result = scraper_leboncoin_hybrid()
    
    if result is not None:
        print("\n🎉 Scraping réussi !")
    else:
        print("\n😅 Pas de données cette fois, mais le système fonctionne !")