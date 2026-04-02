import time
from playwright.sync_api import sync_playwright

# --- CONFIGURATION DU COMPTE ---
MSISDN = "68356689"
PASSWORD = "Dannyking123@"

# ==========================================
# 🎯 LA FORMULE MAGIQUE (À AJUSTER ICI) 🎯
# ==========================================
# Temps d'attente en secondes. Vous devrez modifier ces chiffres
# au millième de seconde près pour trouver le Strike parfait !

DELAI_AVANT_TIR = 1.0      # Attente après le premier clic (au cas où il y a une animation de début)
DELAI_PUISSANCE = 0.850    # Temps laissé à la jauge "POWER" pour monter
DELAI_EFFET = 0.450        # Temps laissé à la jauge "EFFECT" pour se centrer

def run_bot():
    print("🤖 Démarrage du Bot de Bowling Lumitel...")
    with sync_playwright() as p:
        # headless=False permet de VOIR ce que fait le navigateur localement
        browser = p.chromium.launch(headless=False, slow_mo=50)
        context = browser.new_context(viewport={"width": 1280, "height": 720})
        page = context.new_page()

        # 1. Connexion
        print("🌐 Navigation vers la page de connexion...")
        page.goto("https://bowling.lumitel.bi/Home/Login")
        
        print(f"🔑 Remplissage des identifiants (Numéro: {MSISDN})...")
        page.locator("[placeholder*='Inomero'], [placeholder*='inomero']").fill(MSISDN)
        page.locator("[placeholder*='Ikode'], [placeholder*='ikode']").fill(PASSWORD)
        
        print("🖱️ Clic sur Kwinjira (Connexion)...")
        page.locator("button, input[type='submit']").filter(has_text="Kwinjira").first.click()
        
        # 2. Vérification de la connexion
        print("⏳ Attente du chargement après la connexion...")
        page.wait_for_timeout(5000)

        # 3. Lancement du jeu
        print("🎳 Navigation vers le jeu (cela consomme un essai si vous en avez)...")
        try:
            page.goto("https://bowling.lumitel.bi/Game/StartHtmlGameNoView", timeout=30000)
        except Exception as e:
            print(f"⏳ (Timeout de page ignoré, la connexion HTML5 peut être longue)")
        
        print("⏳ Attente que le jeu charge visuellement (10 secondes)...")
        page.wait_for_timeout(10000)

        # 4. Séquence de jeu (Clics magiques)
        print("🎯 Lancement du Compte-à-rebours pour le tir...")
        for i in range(3, 0, -1):
            print(f"{i}...")
            page.wait_for_timeout(1000)
        print("🔥 GO ! Tir automatiqe activé !")

        # Clic pour valider qu'on commence ou interagir avec le canvas
        body = page.locator("body")

        print("🖱️ [CLIC 1] - Initialisation / Positionner...")
        body.click()
        # On utilise time.sleep pour être très précis au niveau Python
        time.sleep(DELAI_AVANT_TIR)

        print(f"🖱️ [CLIC 2] - Puissance (arrête POWER après {DELAI_PUISSANCE}s) !")
        body.click()
        time.sleep(DELAI_EFFET)

        print(f"🖱️ [CLIC 3] - Effet (arrête EFFECT après {DELAI_EFFET}s) !")
        body.click()

        print("🏁 Tir terminé ! La boule roule, observez le résultat...")
        page.wait_for_timeout(8000)

        print("🤖 Fin du script, fermeture du navigateur dans 5 secondes...")
        page.wait_for_timeout(5000)
        browser.close()

if __name__ == "__main__":
    run_bot()
