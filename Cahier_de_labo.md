# Cahier de labo

**Projet Python**


## Victoria OPPENEAU : 

### 3e séance

#### Ligne directrice

- Récupérer les notes avec la FFT. Associer aux fréquences le nom des notes avec la relation fréquence-note. Ne pas utiliser MIDI, tout faire manuellement
- Recomposer la partition avec LilyPond.
- Trouver les rythmes en repérant les temps forts ; autocorrélation.
- Transposition : vérifier que la tonalité est correcte, transposer d'une octave si nécessaire.

Le backend m’envoie le chemin du fichier et doit simplement appeler ma fonction `générer_partition()`.

Je dois renvoyer le chemin du PDF à Elyes (backend).

#### Objectifs

- Revoir l’architecture.
- Définir toutes les pages, les fonctionnalités et la base de données.
- Se renseigner sur LilyPond.

#### Ce qui a été fait

- Mise à jour de la répartition des tâches (pour que tout le monde touche à tout).
- Architecture mise à jour sur Git.

### 27/09

- Installation de LilyPond et compréhension du langage.
- Recherche d’une meilleure détection des notes et des rythmes. Les rythmes ne sont pas encore correctement détectés ; la détection des notes s’améliore, mais l’octave reste incorrecte.

### 28/09

- Poursuite du travail sur les rythmes (hyp : temps fort = début de mesure).
- Le problème d’octave des notes persiste.
- Besoin d’utiliser Celery, car la partie FFT prend du temps, donc faut la faire s'executer ailleurs.


### 08/10

Retour en arrière pour enlever quelques modif faites par l'IA car sinon on a 0.
Pas eu le temps de push car travaillé en local, pas dans le repo 
Mais on obtient une partition

### 15/10

Mise à jour du dépôt avec les modifications de la semaine précédente. Sur la partition obtenue, l’armure est correcte et la mélodie est reconnaissable. Les rythmes et le découpage en mesures restent incorrects.

### 04/11

Certaines notes sont perdues pendant l’analyse audio. J’ai commencé à examiner si la résolution temporelle de l’analyse pouvait expliquer ces omissions et à chercher des pistes pour mieux détecter les rythmes.


### 05/11

Voir avec Elyes comment relier au backend ma fonction générer_partition, et comment recevoir le chemin audio et la tonalité. (websocket)

De mon côté, le backend appel main_recup_notes(chemin_audio, tonalite) et recoit le chemin du PDF à renvoyer. 


### 25/11

Modifier le main pour tenir au courant l'utilisateur de l'avancement de la partition en fonction des blocs traités.
Si on a traité 75 blocs sur 100, alors la parittion est à 75%
Attention, c'est juste l'analyse audio. Après il faut reécrire  avec lilypond
--> Juste rajouter un boucle + websocket

Envisager une fenêtre de Hamming pour améliorer lecture de note (pas confondre fondamentale et harmonique)
--> ne plus utiliser fenêtre rectangulaire

Pour hamming, faire autocorrélation sur les échantillons du bloc, pas sur les débuts de notes pour estimer une période rythmique.


### 06/12 : 
Je conserve la fenêtre rectangulaire pour l’instant, car la plupart des notes détectées sont correctes. La priorité est de mieux distinguer les rythmes.

J’ai testé plusieurs fichiers audio, avec et sans vibrato. Les partitions obtenues diffèrent selon les enregistrements, et certains rythmes restent incorrects.

**Fait** : Tester des mots de passe trop court / trop courant / connexion avec un mauvais mot de passe.
Retour error sur l'affichage, et POST 200 pour la réponse HTTP.
Fonctionnement correct.

### 07/12 :
Recherche de pistes pour améliorer la transcription des rythmes. J’ai repéré deux sources d’erreur possibles : l’estimation des débuts de mesure à partir des temps forts et la fusion de notes répétées dans coller_notes.
J’ai modifié coller_notes pour mieux distinguer deux notes identiques rejouées à la suite. Des erreurs de rythme persistent.

**Fait** : Ajout d'un lecteur audio après le dépot de la partition
**Problème rencontré** : Erreur 500 de django
**Solution** : Redémarrage de Redis et Celery, puis relancer la génération. Le lecteur fonctionne correctement avec Lecture/pause.

**Fait** : Modif du nom de fichier dans l'historique : passage de "Tonalité -- Terminé" à "nom_fichier -- Terminé" pour mieux suivre ses partitions.

**Fait** : Mise en place du drag and drop en gardant le parcourt de fichier aussi. Modif du CSS en fonction.
**Points d'attention** : Activer la lecture en même temps que le dépot du fichier
**Problème** : Le drag and drop fonctionnait mais le pdf ne chargeait pas.
**Solution** : J'avais oublié de relancer celery

## Axel CLEMENT : 

### 15/10 : Début de la conteneurisation

Le but de la branche feature/conteneurisation était surtout de poser une base et de comprendre comment Docker fonctionne avant de l'utiliser vraiment sur le projet. Ce jour-là, on a regardé à quoi sert chaque fichier utilisé par Docker et comment ils s'articulent entre eux. On a ajouté le Dockerfile, le docker-compose.yml, le entrypoint.sh, le .dockerignore et le Caddyfile, mais ce sont des modèles volontairement incomplets : ils servent de point de départ et seront complétés au fur et à mesure qu'on ajoute des services au projet.

Il reste plusieurs choses à faire. D'abord, utiliser une image plus légère (une version slim ou alpine de Python, voire un build en plusieurs étapes) pour que l'image ne soit pas trop lourde. Ensuite, publier l'image sur un registre comme GHCR pour que tout le monde puisse la récupérer et la lancer directement, sans avoir de problème de build selon sa machine. Enfin, côté sécurité, seul le reverse proxy Caddy doit être accessible depuis l'extérieur : le serveur Django et la base de données doivent rester sur le réseau interne de Docker.

### 15/10 : Mise à jour du cahier des charges

Nous avons produit la version finale du cahier des charges avant l'échéance du dimanche 18 octobre 2026, en tenant compte de l'avancement du projet à ce moment-là.

Les tâches ont été mieux réparties entre les membres de l'équipe, et on a recalé le planning sur les vraies dates de rendu du projet. On a aussi défini un MVP, c'est-à-dire la version minimale qui doit absolument fonctionner pour le rendu, puis plusieurs paliers supplémentaires qu'on ajoutera si on a le temps.

### 04/11 : Interface web de démonstration

On a créé une page d'accueil accessible uniquement après connexion, avec un formulaire de dépôt qui accepte les fichiers MP3, WAV, OGG, M4A et FLAC. On a aussi ajouté un encart de bienvenue ainsi que les pages de connexion et de déconnexion.

Pour l'instant, le dépôt mène à une page de résultat de démonstration : aucune transformation audio n'est encore faite. On a ajouté un historique personnel qui affiche le nom et la date de chaque dépôt, et chaque entrée ouvre son résultat. Chaque utilisateur ne peut voir que ses propres dépôts et ses propres PDF. Le téléchargement d'un PDF est possible, mais il s'agit d'un PDF d'exemple, clairement présenté comme tel et pas comme une vraie partition issue de la transcription.

Dans le header, on a mis en place une navigation avec les boutons Accueil et Historique à gauche, et le nom de l'utilisateur avec le bouton de déconnexion à droite.

### 05/11 : Ajout des pages d'erreur 404 et 500

On a remplacé les pages d'erreur par défaut de Django par nos propres pages, pour qu'elles gardent le même style que le reste du site. On a créé deux templates, 404.html et 500.html, qui reprennent le gabarit commun avec la barre de navigation.

La page 404 s'affiche quand on va sur une adresse qui n'existe pas. Elle indique que la page n'existe pas, avec un petit clin d'oeil à la musique (une mesure manquante, une partition égarée), et un bouton pour revenir à l'accueil. La page 500 s'affiche quand le serveur rencontre un problème et explique simplement à l'utilisateur qu'une erreur s'est produite.

On a testé les deux pages en direct, et on a ajouté des tests dans comptes/tests.py qui vérifient que ce sont bien nos pages personnalisées qui s'affichent, avec le bon code d'erreur.

### 27/11 : Finalisation de la conteneurisation et debug

On a mis en place une première version complète de la conteneurisation avec Docker Compose. Le Dockerfile part de l'image officielle python:3.12-slim, installe les dépendances de requirements.txt, copie le projet dans l'image et lance le script entrypoint.sh. Au démarrage, ce script applique les migrations Django, collecte les fichiers statiques, crée le compte superutilisateur s'il n'existe pas encore, puis lance l'application avec Gunicorn.

Le docker-compose.yml fait tourner trois services : PostgreSQL 17 pour la base de données, l'application Django et Caddy comme reverse proxy. La base utilise un volume Docker nommé pgdata pour garder les données quand le conteneur est recréé. Compose attend que PostgreSQL soit prêt avant de démarrer Django, puis attend que Django réponde à son healthcheck avant de démarrer Caddy. La route /health/ vérifie que l'application et la base de données répondent bien.

Caddy reçoit les requêtes sur le port 8080 de la machine, sert lui-même les fichiers statiques et les médias, et transmet le reste à Django sur le réseau interne de Docker. Les mots de passe et la clé secrète sont dans un fichier .env local, ignoré par Git, qu'on crée à partir du modèle .env.example.

La construction et le lancement des conteneurs ont fonctionné : PostgreSQL et Django étaient bien déclarés sains, Caddy tournait, et l'accueil comme la route /health/ répondaient correctement. L'image de l'application a ensuite été publiée sur GitHub Container Registry avec le tag latest, après authentification avec un token qui a le droit de publier des packages. Il restait encore à intégrer et tester le moteur de transcription audio et ses dépendances dans l'image.

### 05/12 : Ajout d'un workflow GitHub Actions

Pour l'instant, on a seulement le workflow deploy.yml, qui construit l'image Docker et la publie sur GHCR quand on pousse sur main. Mais rien ne vérifie le code avant. L'idée était d'ajouter un deuxième workflow, ci.yml, qui se lance à chaque push sur toutes les branches.

Ce workflow installerait Python 3.12 et les dépendances du requirements.txt, puis lancerait python manage.py test pour vérifier que les tests passent, et black et isort pour vérifier que tout le monde respecte le même formatage. Comme ça, si quelqu'un pousse du code qui casse un test ou qui n'est pas bien formaté, on le voit tout de suite dans l'onglet Actions, au lieu de s'en rendre compte au moment de merger.

Par manque de temps, cette partie ne sera probablement pas développée.

### 05/12 : Mise en forme des pages de dépôt, de détail et du statut

Les pages nouveau_job.html, detail_job.html et _statut.html n'avaient aucun style : juste du texte brut, avec un lien pour télécharger le PDF et le message d'erreur affiché tel quel. On les a reprises pour qu'elles soient cohérentes avec le reste du site.

La page de dépôt est maintenant dans une carte, comme l'accueil. Dans le formulaire, les champs ont de vrais libellés (Fichier audio (WAV) et Tonalité), et le bouton de choix de fichier ainsi que le menu des tonalités ont été stylisés. Sur la page de détail, la tonalité et la date de création sont regroupées dans un encadré, avec des liens pour revenir à l'historique ou créer une nouvelle partition.

Le statut a maintenant un badge dont la couleur change selon l'état : gris en attente, orange en cours, vert quand c'est terminé et rouge en cas d'erreur. Un petit message indique que la page se met à jour toute seule. Quand la partition est prête, le lien de téléchargement devient un vrai bouton, et en cas d'erreur le message s'affiche dans un encadré rouge.

Tout le CSS a été ajouté dans static/css/style.css. On a aussi ajouté quelques tests dans partitions/tests.py pour vérifier que le bouton de téléchargement, le message d'erreur et le rafraîchissement automatique s'affichent bien.


### 07/12 : Refonte du CSS du site

J'ai refait le fichier static/css/style.css, testé en local avec Docker et intégré dans la branche feat/front2. Seul le CSS a changé, aucun template ni aucune vue.

Les changements portent sur l'apparence générale : fond couleur papier et titres en police serif pour rappeler une partition, une note devant le nom du site, et un encart d'accueil vert foncé avec des lignes de portée et une clé de sol en filigrane. La barre de navigation est plus sobre, avec « Inscription » affiché comme un bouton quand on n'est pas connecté.

Côté pages, la zone de glisser-déposer de Victoria est plus visible et change de couleur au survol, le lecteur audio prend toute la largeur, l'historique affiche chaque partition sur une ligne séparée, et la barre de progression d'Elyes est arrondie et orange. Les notifications WebSocket s'affichent maintenant dans une petite bulle en bas à droite de l'écran. J'ai aussi vérifié l'affichage sur mobile.

## Elyes KRIMI

### 30/09 – 01/10
- **Fait** : initialisation du projet Django et de l'app `comptes`, gabarit `base.html`, style commun et guide d'équipe.

### 18/10
- **Fait** : partie backend du cahier des charges (stack Django, budget) et premier README.
- **Problème** : un commit avait supprimé tout le dossier de configuration `partitionmusic/`, et `main` ne démarrait plus.
- **Solution** : j'ai restauré les fichiers depuis un ancien commit avec git.

### 25 – 27/11
- **Fait** : création de l'app `partitions` et du modèle `Job` (identifiant UUID, statut, tonalité, PDF, progression), formulaire de dépôt qui n'accepte que les fichiers WAV, affichage dans l'admin.
- **Problème** : en fusionnant ma branche avec celle d'Axel, j'ai mal résolu un conflit dans `settings.py` et perdu la configuration MEDIA et STATIC.
- **Solution** : j'ai récupéré la version de `main` et rajouté seulement ma ligne `'partitions'`. J'ai appris à relire un conflit ligne par ligne au lieu de garder un seul côté.

### 29/11
- **Fait** : vues de dépôt et de détail d'un Job, appel du moteur de Victoria, gestion des erreurs du moteur, téléchargement du PDF, traitement en arrière-plan avec Celery et Redis, statut mis à jour toutes les 3 s avec HTMX, ajout de LilyPond, Redis et du worker dans Docker.
- **Problème** : un WAV d'1 min 30 prenait environ 6 minutes, et la page restait bloquée pendant tout ce temps.
- **Solution** : le moteur tourne maintenant dans un worker Celery, et la page répond tout de suite avec le statut « En attente ».
- **Pièges rencontrés** : le worker ne recharge pas le code tout seul (il faut le relancer après chaque modification) ; sous Windows, il faut l'option `-P solo` ; un Redis d'un autre projet occupait déjà le port 6379, j'ai utilisé une autre base Redis (`/1`) pour ne pas mélanger les données.
- **Point de vigilance** : j'ai vérifié que chaque vue ne renvoie que les Jobs de l'utilisateur connecté (`utilisateur=request.user`), pour éviter qu'on puisse voir le Job d'un autre en changeant l'adresse (faille IDOR).

### 04/12
- **Fait** : accueil et historique branchés sur les Jobs, page d'inscription, suppression du code de démonstration `DepotAudio` et de ses tests.
- **Fait** : correction du bug d'octave signalé par M. Mounir dans `trouver_note` (`<` remplacé par `<=`) : les notes du dernier octave étaient placées un octave trop bas.
- **Problème** : un guillemet en trop dans le formulaire de l'accueil pouvait empêcher l'envoi du fichier.
- **Solution** : repéré en relisant le template, corrigé avant le commit.

### 05/12
- **Fait** : barre de progression pendant l'analyse, avec la fonction `signaler` proposée par M. Mounir. Le moteur l'appelle après chaque bloc, et le backend enregistre le pourcentage en base.
- **Choix** : on n'écrit en base que quand le pourcentage change, et seulement la colonne `progression`, pour ne pas faire des centaines d'écritures inutiles.
- **Problème** : les templates stylés d'Axel étaient à la racine de `templates/`, alors que mes vues les cherchaient dans `templates/partitions/`.
- **Solution** : je les ai déplacés avec `git mv` et j'ai ajouté ma barre dans son `_statut.html`.

### 06/12
- **Fait** : tests automatisés de l'app `partitions` (dépôt d'un WAV, refus d'un MP3, accès refusé au Job d'un autre utilisateur, téléchargement impossible tant que le Job n'est pas terminé). Celery est remplacé par un faux objet pendant les tests.
- **Fait** : la CI lance maintenant les tests avant de construire l'image Docker. Si un test échoue, l'image n'est pas publiée.
- **Fait** : mise à jour du README, valeurs de démonstration dans `.env.example`, correction du nom de l'image Docker dans `docker-compose.yml`.
- **Fait** : notification « partition prête » en temps réel avec Channels, Daphne et une WebSocket.
- **Choix** : polling HTMX pour la barre de progression (simple, l'état est relu en base), WebSocket pour la notification (le serveur prévient l'utilisateur sur n'importe quelle page).
- **Problème** : après avoir changé le mot de passe Postgres dans `.env`, Docker ne démarrait plus.
- **Solution** : le mot de passe n'est fixé qu'à la création du volume, il a fallu le recréer avec `docker compose down -v`.
- **Problème** : gunicorn ne gère pas les WebSockets.
- **Solution** : remplacé par Daphne dans `entrypoint.sh`.
