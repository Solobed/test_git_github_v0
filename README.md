# Explique-moi API 🧠

Petite API (FastAPI + Gemini) qui explique n'importe quel sujet à 3 niveaux : **enfant**, **lycéen** ou **expert**.

Projet de démo pour montrer :
1. comment on fait une API,
2. comment on utilise Git et GitHub,
3. comment on déploie (sur Render).

---

## 1. L'API

| Méthode | Route        | Rôle                                         |
|---------|--------------|----------------------------------------------|
| GET     | `/`          | Petite page web qui utilise l'API            |
| GET     | `/health`    | Vérifie que le serveur tourne                |
| POST    | `/explique`  | Envoie un sujet, reçoit l'explication        |
| GET     | `/docs`      | Doc interactive générée par FastAPI (Swagger)|

Exemple d'appel :

```bash
curl -X POST http://localhost:8000/explique \
  -H "Content-Type: application/json" \
  -d '{"sujet": "les trous noirs", "niveau": "enfant"}'
```

Réponse :

```json
{
  "sujet": "les trous noirs",
  "niveau": "enfant",
  "explication": "Imagine un aspirateur géant dans l'espace..."
}
```

## Lancer en local

```bash
# 1. Créer un environnement virtuel et installer les dépendances
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 2. Mettre sa clé Gemini (gratuite sur https://aistudio.google.com/apikey)
cp .env.example .env
# puis éditer .env et remplacer "ta_cle_ici"

# 3. Lancer le serveur
uvicorn main:app --reload
```

Puis ouvrir http://localhost:8000 (la page) ou http://localhost:8000/docs (la doc de l'API).

---

## 2. Git et GitHub

```bash
git status                      # voir ce qui a changé
git add .                       # préparer les fichiers (le .env est ignoré grâce au .gitignore !)
git commit -m "Ajout de l'API"  # enregistrer une version
git push                        # envoyer sur GitHub
```

Travailler sur une nouvelle fonctionnalité sans casser `main` :

```bash
git checkout -b ma-feature      # nouvelle branche
# ... modifications ...
git add . && git commit -m "Ma feature"
git push -u origin ma-feature   # puis ouvrir une Pull Request sur GitHub
```

⚠️ **Ne jamais commit la clé API.** Elle reste dans `.env`, qui est listé dans `.gitignore`.

---

## 3. Déployer sur Render

1. Sur [render.com](https://render.com) : **New → Web Service** → connecter le repo GitHub.
2. Réglages :
   - **Runtime** : Python
   - **Build Command** : `pip install -r requirements.txt`
   - **Start Command** : `uvicorn main:app --host 0.0.0.0 --port $PORT`
3. Dans **Environment**, ajouter la variable `GEMINI_API_KEY` avec ta clé.
4. **Deploy**. À chaque `git push` sur `main`, Render redéploie automatiquement.

(Le fichier `render.yaml` contient la même config si tu préfères utiliser un *Blueprint*.)
