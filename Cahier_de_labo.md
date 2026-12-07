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

### Fin Victoria Oppeneau

## Axel CLEMENT : 

### 15/10 : Début de la conteneurisation

Le but de la branche feature/conteneurisation était surtout de poser une base et de comprendre comment Docker fonctionne avant de l'utiliser vraiment sur le projet. Ce jour-là, on a regardé à quoi sert chaque fichier utilisé par Docker et comment ils s'articulent entre eux. On a ajouté le Dockerfile, le docker-compose.yml, le entrypoint.sh, le .dockerignore et le Caddyfile, mais ce sont des modèles volontairement incomplets : ils servent de point de départ et seront complétés au fur et à mesure qu'on ajoute des services au projet.

Il reste plusieurs choses à faire. D'abord, utiliser une image plus légère (une version slim ou alpine de Python, voire un build en plusieurs étapes) pour que l'image ne soit pas trop lourde. Ensuite, publier l'image sur un registre comme GHCR pour que tout le monde puisse la récupérer et la lancer directement, sans avoir de problème de build selon sa machine. Enfin, côté sécurité, seul le reverse proxy Caddy doit être accessible depuis l'extérieur : le serveur Django et la base de données doivent rester sur le réseau interne de Docker.

### 15/10 : Mise à jour du cahier des charges

Nous avons produit la version finale du cahier des charges avant l'échéance du dimanche 18 octobre 2026, en tenant compte de l'avancement du projet à ce moment-là.

Les tâches ont été mieux réparties entre les membres de l'équipe, et on a recalé le planning sur les vraies dates de rendu du projet. On a aussi défini un MVP, c'est-à-dire la version minimale qui doit absolument fonctionner pour le rendu, puis plusieurs paliers supplémentaires qu'on ajoutera si on a le temps.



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
