# 🎮 Next Level Gaming

Plateforme esport dédiée à l'organisation de tournois de jeux vidéo compétitifs au Sénégal.

🔗 **Site en ligne :** [nextlevel-gaming.onrender.com](https://nextlevel-gaming.onrender.com)

---

## 📖 À propos

Next Level Gaming professionnalise l'expérience compétitive en offrant aux joueurs sénégalais un espace structuré pour s'affronter, progresser et remporter des prix réels via des tournois sur les jeux les plus populaires du moment.

## ✨ Fonctionnalités

- 🏆 **Gestion de tournois** — fiches détaillées (mise, prize pool, places, calendrier)
- 👤 **Inscription simplifiée** — formulaire rapide + support WhatsApp intégré
- 💳 **Paiement local** — intégration Wave et Orange Money
- 📊 **Dashboard admin** — gestion des joueurs, tournois et confirmations de paiement
- 🥇 **Classement** — hall of fame des meilleurs joueurs
- 📱 **Responsive design** — interface cyberpunk adaptée mobile et desktop

## 🎯 Jeux supportés

| Mobile | Consoles & PC |
|--------|---------------|
| eFootball Mobile | FC 26 (PS5) |
| Call of Duty Mobile | eFootball (PS4/PS5/PC) |
| Fortnite | Xbox |

## 🛠️ Stack technique

- **Backend** : Python / Flask
- **Base de données** : SQLite
- **Frontend** : HTML5, CSS3, JavaScript (vanilla)
- **Déploiement** : Render
- **Paiements** : Wave, Orange Money (redirection manuelle)
- **Support** : WhatsApp Business

## 🚀 Installation locale

```bash
# Cloner le projet
git clone https://github.com/ousmane33459/nextlevel-gaming.git
cd nextlevel-gaming

# Installer les dépendances
pip install -r requirements.txt

# Lancer le serveur
python app.py
```

Le site est accessible sur 

## 📁 Structure du projet
nextlevel-gaming/

├── app.py                  # Point d'entrée Flask

├── config.py               # Configuration (clés, identifiants admin)

├── database.py             # Initialisation SQLite

├── requirements.txt        # Dépendances Python

├── Procfile                # Commande de démarrage (déploiement)

│

├── templates/

│   ├── index.html          # Page principale

│   └── admin/

│       ├── login.html      # Connexion admin

│       └── dashboard.html  # Dashboard de gestion

│

└── static/

├── css/style.css        # Styles cyberpunk

└── js/main.js           # Logique interactive

## 📜 Charte de discipline

- Compte de jeu valide obligatoire
- Ponctualité stricte (forfait en cas de retard non justifié)
- Paiement requis avant validation de l'inscription
- Capture d'écran du score exigible en cas de litige

## 🗺️ Roadmap

- [x] Landing page
- [x] Backend Flask + SQLite
- [x] Dashboard admin
- [x] Paiement Wave / Orange Money
- [ ] Authentification joueurs (connexion + Google OAuth)
- [ ] Système de classement automatisé
- [ ] Upload de capture d'écran intégré
- [ ] Partenariats boutiques gaming

## 👤 Auteur

**Ousmane Sané**
Étudiant en L3 Informatique Réseaux — Université Gaston Berger (UGB), Saint-Louis
UGB Gaming Club

## 📄 Licence

Projet personnel — tous droits réservés © 2025 Next Level Gaming
