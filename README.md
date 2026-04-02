# Lumitel Bowling Bot - Playwright Macro

Ce bot est une macro légitime automatisée en Python (via [Playwright](https://playwright.dev/python/)) destinée à simuler les clics humains pour le jeu HTML5 Classic Bowling de Lumitel. 

## Comment ça marche ?
Le bot **n'est pas** un hack d'API et ne falsifie aucune requête. Il :
1. Se connecte au site web via une vraie fenêtre Chromium.
2. Charge le jeu.
3. Exécute une séquence de clics programmés exactement lors du défilement des jauges `POWER` et `EFFECT`.

## Installation et Dépendances

1. Assurez-vous d'avoir installé **Python 3.8+**.
2. Installez les dépendances via le fichier texte :
```bash
pip install -r requirements.txt
```
3. Installez le navigateur intégré pour Playwright :
```bash
playwright install chromium
```

## Utilisation

 Lancez le script :
```bash
python bowling_bot.py
```
**Important :** Vous devez ajuster les millisecondes dans le code (`DELAI_PUISSANCE` et `DELAI_EFFET`) pour trouver le "Strike Parfait" selon le temps de réponse de votre ordinateur et du serveur.

> *Rappel de responsabilité : L'utilisation de macros dans les jeux promotionnels de télécommunications peut enfreindre leurs conditions de service. Utilisez à vos propres risques, de manière ludique.*
