# Projet E-commerce

Ce projet est une application web d'e-commerce complète comprenant :
- Un **Backend** (API & Panel d'administration) propulsé par [Strapi](https://strapi.io) (situé dans le dossier `my-store`).
- Un **Frontend** (Interface client) développé avec React/Vite (situé dans le dossier `client`).
- Une **Base de données** PostgreSQL gérée via Docker.

## Structure du projet

```
📦 racine-du-projet
 ┣ 📂 client              # Application Frontend (React/Vite + TailwindCSS)
 ┣ 📂 my-store            # Application Backend (Strapi v5)
 ┣ 📜 docker-compose.yml  # Fichier pour lancer localement Strapi et la BD
 ┣ 📜 .env                # Variables d'environnement pour Docker et le Backend
 ┗ 📜 parse_products.py   # Script Python utilitaire
```

## Prérequis

Avant de commencer, assurez-vous d'avoir installé sur votre machine :
- [Docker](https://docs.docker.com/get-docker/) et [Docker Compose](https://docs.docker.com/compose/install/)
- [Node.js](https://nodejs.org/) (Version 18 ou supérieure recommandée)
- NPM ou Yarn

---

## 🚀 1. Démarrer le Backend (Strapi + PostgreSQL)

Le backend utilise Docker pour faire tourner la base de données PostgreSQL et l'application Strapi ensemble.

### Lancer avec Docker Compose
1. Assurez-vous d'avoir un fichier `.env` à la racine contenant vos identifiants (comme `POSTGRES_USER`, `POSTGRES_PASSWORD`, vos secrets JWT Strapi, etc.).
2. À la racine du projet, lancez :
   ```bash
   docker-compose up -d --build
   ```
3. Strapi est maintenant accessible sur **http://localhost:1337**.
   - Le panel d'administration se trouve sur : http://localhost:1337/admin

> **Note :** Si vous souhaitez lancer Strapi hors Docker pour faire du développement local, assurez-vous de n'allumer que la base de données `docker-compose up -d postgres`, puis allez dans le dossier `my-store`, lancez `npm install` et `npm run develop`.

---

## 💻 2. Démarrer le Frontend (Client React)

Le front-end de ce site E-commerce est situé dans le dossier `client`.

### Développement en local (Recommandé)
1. Ouvrez un nouveau terminal et accédez au dossier `client` :
   ```bash
   cd client
   ```
2. Installez les dépendances :
   ```bash
   npm install
   ```
3. Configurez vos variables d'environnement. Copiez `.env.example` s'il existe (ou créez un fichier `.env`) contenant, par exemple :
   ```env
   VITE_STRAPI_URL=http://localhost:1337
   ```
4. Lancez le serveur de développement :
   ```bash
   npm run dev
   ```
5. Le front-end est maintenant accessible (généralement sur **http://localhost:5173**).

### Déploiement Production (Via Docker)
Le dossier `client` contient également un `Dockerfile`. Vous pouvez l'utiliser pour "build" une image Docker de production :
```bash
docker build -t ecommerce-client --build-arg VITE_STRAPI_URL=http://votre-url-api.com ./client
docker run -d -p 80:80 ecommerce-client
```

## Maintenance et commandes utiles

- **Arrêter les conteneurs Docker (Backend)** :
  ```bash
  docker-compose down
  ```
- **Voir les logs de Strapi** :
  ```bash
  docker logs ecommerce_strapi -f
  ```
- **Reconstruire le backend Strapi (par exemple si ajout d'un plugin)** :
  ```bash
  docker-compose up -d --build strapi
  ```

---
*Ce projet est en cours de développement continu sur la branche `dev`.*
