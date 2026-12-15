# DevOps-LXP

Travaux pratiques DevOps autour de **Docker**, **Docker Compose**, **Docker Hub** et **GitHub Actions**.

Chaque dossier correspond à une partie du TP et contient le `Dockerfile`, le code et/ou le fichier Compose associé.

## Prérequis

- Docker Desktop (avec Docker Compose v2)
- Un compte Docker Hub
- Optionnel : un client MySQL (MySQL Workbench ou `mysql-client` / `mariadb-client`)

## Contenu du dépôt

| Dossier | Thème | Notions abordées |
|---|---|---|
| `tp-docker` | Premier Dockerfile | `FROM`, `RUN`, `docker build`, exécution au build vs au run |
| `tp-python` | Image Python | `apt-get install`, `CMD`, `ENTRYPOINT`, `WORKDIR`, `COPY` |
| `tp-flask` | Serveur web Flask conteneurisé | publication de port (`-p`), mode détaché (`-d`), `docker logs` |
| `tp-reseau` | Communication entre conteneurs | user-defined bridge, résolution DNS par nom de conteneur |
| `projet-docker` | Mini-projet : application Flask + MySQL | deux conteneurs sur un réseau commun, volume pour la persistance |
| `tp-nginx` | nginx en reverse proxy | configuration `sites-available`, `proxy_pass` vers un conteneur Flask |
| `tp-compose` | Premiers pas avec Docker Compose | `services`, `image`, `ports`, `up` / `down` / `ps` |
| `tp-compose-mysql` | MySQL avec Compose | variables d'environnement, volume nommé, persistance des données |
| `tp-compose-flask` | Flask avec Compose | `build` à partir d'un Dockerfile local |
| `revision-git` | Révisions Git | |
| `welcome-to-docker` | Projet d'exemple Docker | |
| `.github/workflows` | Intégration continue | build et push automatiques de l'image sur Docker Hub |

## Utilisation rapide

### Lancer l'application Flask

```bash
cd tp-flask
docker build -t tp-flask .
docker run -d --name flask-tp -p 8080:8080 tp-flask
```

Page d'accueil : http://localhost:8080

### Lancer le mini-projet (Flask + MySQL)

```bash
docker network create exonet

docker run -d --name mysql-db --network exonet \
  -e MYSQL_ROOT_PASSWORD=root -e MYSQL_DATABASE=projet \
  -v projet-data:/var/lib/mysql mysql:5.7

cd projet-docker
docker build -t web-app .
docker run -d --name web-app --network exonet -p 8080:8080 web-app
```

Attendre que MySQL soit prêt (`docker logs mysql-db`) avant de lancer `web-app`.

Application : http://localhost:8080

### Avec Docker Compose

```bash
cd tp-compose-flask
docker compose up -d
```

Application : http://localhost:5000

Arrêt : `docker compose down` (ajouter `-v` pour supprimer aussi les volumes).

## Intégration continue

Le workflow `.github/workflows/docker.yml` s'exécute à chaque push sur `main` (ou manuellement depuis l'onglet *Actions*) :

1. récupération du code ;
2. vérification de Docker (`docker -v`) ;
3. build de l'image à partir de `tp-flask` ;
4. connexion à Docker Hub avec le secret `DOCKERHUB_TOKEN` ;
5. push de l'image avec deux tags : `latest` et le SHA du commit.

Le secret `DOCKERHUB_TOKEN` (personal access token Docker Hub, droits *Read & Write*) doit être défini dans *Settings → Secrets and variables → Actions*.

## Image Docker Hub

L'image publiée est disponible sur [`yannquinque/devops`](https://hub.docker.com/r/yannquinque/devops) :

```bash
docker run -d -p 8080:8080 yannquinque/devops:latest
```

## Auteur

Yann Quinque — EFREI Paris
