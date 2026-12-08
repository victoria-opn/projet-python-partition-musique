# Partition Musique

Transcrire un morceau à l'oreille puis le transposer prend du temps : cette application web Django transforme un fichier audio en partition PDF transposée dans la tonalité choisie, avec un suivi du traitement en direct.

Le détail du projet (besoin, fonctionnalités, répartition des tâches, planning, MVP et paliers) est dans le [cahier des charges](cahier_des_charges_projet_python.md).

## Lancer le projet

Il faut avoir Docker Desktop installé et lancé, et le port 8080 libre sur la machine.

```bash
git clone https://github.com/victoria-opn/projet-python-partition-musique.git
cd projet-python-partition-musique
cp .env.example .env
docker compose up -d --build
```

Sous Windows PowerShell, remplace `cp .env.example .env` par `Copy-Item .env.example .env`.

Le fichier `.env.example` contient des valeurs de démonstration qui suffisent pour lancer le projet en local. Pour une vraie mise en ligne, il faut changer les mots de passe et la clé secrète dans `.env`.

Le premier lancement prend quelques minutes (téléchargement des images et installation de LilyPond). Le site répond ensuite sur http://localhost:8080.

Pour arrêter le projet : `docker compose down` (ajouter `-v` pour supprimer aussi la base de données).

À chaque push sur `main`, la CI GitHub Actions (`deploy.yml`) lance d'abord tous les tests, puis construit et publie l'image Docker sur GitHub Container Registry. Si un test échoue, l'image n'est pas publiée.

### En local (développement)

```bash
python -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

En local, les pages s'affichent sur http://127.0.0.1:8000. Pour tester le dépôt d'un fichier jusqu'au PDF, il faut aussi :

- un serveur Redis sur le port 6379 (par exemple `docker run -d -p 6379:6379 redis:7-alpine`) ;
- LilyPond installé et accessible dans le PATH (`lilypond --version` doit répondre) ;
- le worker Celery, dans un second terminal : `celery -A partitionmusic worker -l info` (ajouter `-P solo` sous Windows).

Sinon, le plus simple est de passer par Docker, qui fournit tout.

Pour lancer les tests : `python manage.py test`

## Comptes par défaut

- **Administrateur** : `admin` / `projetinfo1A` (valeurs de `.env.example`). Il est créé automatiquement au premier démarrage de Docker. L'interface d'administration est sur http://localhost:8080/admin/.
- **Utilisateurs** : chacun crée son compte sur la page http://localhost:8080/inscription/.

## Utilisation

1. Créer un compte ou se connecter.
2. Sur l'accueil, déposer un fichier WAV (50 Mo maximum) et choisir la tonalité.
3. La page de la partition affiche le statut (En attente, En cours, Terminé ou Erreur) et une barre de progression, qui se mettent à jour toutes seules.
4. Quand la partition est prête, une notification s'affiche en haut de n'importe quelle page du site, avec un lien vers la partition.
5. Cliquer sur « Télécharger la partition (PDF) ».
6. Toutes les partitions demandées sont dans l'onglet « Historique ».

Un fichier d'exemple est disponible : `partie_technique/audio/au_clair_de_la_lune_violon-2.wav`.

## Roadmap

- [x] Projet Django initialisé, gabarit commun des pages
- [x] Moteur : analyse audio, détection des notes, transposition, génération LilyPond (`partie_technique/`)
- [x] Cahier des charges
- [x] Connexion, déconnexion et inscription
- [x] Dépôt d'un fichier audio et choix de la tonalité
- [x] Historique personnel des partitions
- [x] Génération en tâche de fond (Celery + Redis) avec le moteur
- [x] Suivi du statut en direct (rafraîchi toutes les 3 s)
- [x] Transcription réelle et téléchargement du PDF généré
- [x] Docker complet (PostgreSQL, Redis, worker Celery, Caddy, healthcheck, port 8080)
- [x] Pages d'erreur 404 et 500 personnalisées
- [x] Compte admin automatique en Docker (identifiants configurés dans `.env`)
- [x] Affichage de la progression en pourcentage pendant l'analyse
- [x] Limite de taille des fichiers audio (50 Mo)
- [x] Notification en temps réel par WebSocket quand la partition est prête
- [x] Tests automatisés (dépôt d'un WAV, refus des autres formats et des fichiers trop gros, protection IDOR, téléchargement réservé aux partitions terminées)
- [x] CI : les tests sont lancés avant la publication de l'image Docker
- [x] Mettre en place le drag and drop
- [x] Pouvoir écouter l'audio avant le lancement du téléchargement
- [x] Meilleure détection du rythme
- [ ] Vérification du contenu réel du fichier audio (en-tête RIFF/WAVE) et limite de durée

## Documentation

- [Cahier des charges](cahier_des_charges_projet_python.md)
- [Cahier de labo](Cahier_de_labo.md) — le suivi au jour le jour est dans les issues GitHub
- [Guide de l'équipe](GUIDE_EQUIPE.md)