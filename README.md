# Partition Musique

Transcrire un morceau à l'oreille puis le transposer prend du temps : cette application web Django transforme un fichier audio en partition PDF transposée dans la tonalité choisie, avec un suivi du traitement en direct.

Le détail du projet (besoin, fonctionnalités, répartition des tâches, planning, MVP et paliers) est dans le [cahier des charges](cahier_des_charges_projet_python.md).

## Lancer le projet

Il faut avoir Docker Desktop installé et lancé.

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

L'image Docker est publiée automatiquement sur GitHub Container Registry à chaque push sur `main` (workflow `deploy.yml`).

### En local (développement)

```bash
python -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

En local, les pages s'affichent sur http://127.0.0.1:8000, mais la génération des partitions a besoin de Redis et du worker Celery : pour tester le dépôt d'un fichier jusqu'au PDF, il vaut mieux passer par Docker.

Pour lancer les tests : `python manage.py test`

## Comptes par défaut

- **Administrateur** : `admin` / `admin` (valeurs de `.env.example`). Il est créé automatiquement au premier démarrage de Docker. L'interface d'administration est sur http://localhost:8080/admin/.
- **Utilisateurs** : chacun crée son compte sur la page http://localhost:8080/inscription/.

## Utilisation

1. Créer un compte ou se connecter.
2. Sur l'accueil, déposer un fichier WAV et choisir la tonalité.
3. La page de la partition affiche le statut (En attente, En cours, Terminé ou Erreur), qui se met à jour tout seul.
4. Une fois terminé, cliquer sur « Télécharger la partition (PDF) ».
5. Toutes les partitions demandées sont dans l'onglet « Historique ».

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
- [ ] Affichage de la progression en pourcentage pendant l'analyse
- [ ] Meilleure détection du rythme

## Modèle de données

Graphe des modèles généré avec `graph_models` (django-extensions) :

![Modèle de données](docs/models.png)

## Documentation

- [Cahier des charges](cahier_des_charges_projet_python.md)
- [Cahier de labo](Cahier_de_labo.md) — le suivi au jour le jour est dans les issues GitHub
- [Guide de l'équipe](GUIDE_EQUIPE.md)