# Changelog

## 1.2.3

### Modifications

- **Logos des chaînes remplacés par des versions sous licence libre** : 151 viennent de Wikimedia Commons et 49 de picons (GPL-3.0). Les logos de tv-logos, dont une partie était réservée à un usage non commercial, ne sont plus utilisés. La licence de chaque fichier est indiquée dans `CREDITS.md`, avec l'auteur quand elle l'exige.
- **26 logos sont remplacés par une vignette avec le nom de la chaîne**, faute de version libre : Ligue 1+ (toutes les chaînes), Pitchoun TV, ETV, Kourou TV, L'Esprit Sorcier, Marmiton TV…
- Quelques logos changent d'aspect, et davantage s'affichent sur fond clair pour rester lisibles.
- **Mêmes logos pour tout le monde** : quand seule la carte est installée, sans le dossier `logos/`, ils sont maintenant chargés depuis le dépôt de la carte, à la même version, et non plus depuis d'autres sites.

## 1.2.2

### Nouveau

- **Prêt pour le Marketplace de Home Assistant** (2026.11 et plus récent) : bouton d'installation et instructions dans les 16 README.
- **Logos installés avec la carte** : la release contient maintenant `livebox-tv-card.zip`, avec la carte et tous les logos des chaînes. À partir de Home Assistant 2026.12, le Marketplace l'installe directement et les logos ne sont plus chargés depuis Internet.

Sur les versions plus anciennes, rien ne change : la carte seule est installée et les logos viennent d'Internet.

## 1.2.1

### Nouveau

- **Carte suggérée dans le sélecteur « Par entité »** : quand vous ajoutez une carte et choisissez le lecteur multimédia de votre décodeur, Livebox TV Card est proposée directement, déjà réglée sur la bonne entité (sur les versions de Home Assistant qui proposent ce sélecteur).

### Corrections

- Le bouton marche/arrêt ne s'écrase plus en ovale quand la carte est étroite.

## 1.2.0

### Nouveau

- **Interface en 16 langues** : English, Français, Deutsch, Español, Italiano, Nederlands, Polski, Português, Português (Brasil), Svenska, Dansk, Norsk, Čeština, Русский, Українська, 简体中文. La carte suit automatiquement la langue de votre profil Home Assistant (repli sur l'anglais pour les autres langues). L'éditeur visuel est traduit lui aussi.
- **Démo en ligne multilingue** : un sélecteur de langue, ou directement `?lang=de` dans l'adresse.
- **README traduit** dans les 16 langues, avec une barre de langues en haut de chaque page. Le README principal est désormais en anglais ; la version française est dans `README.fr.md`.

Les noms des chaînes viennent de l'intégration et ne sont pas traduits.

## 1.1.0

### Nouveau

- **Favoris et chaînes récentes synchronisés avec votre compte Home Assistant** : ils sont conservés côté serveur et partagés entre tous vos appareils (navigateur, app Companion…). Chaque utilisateur HA a ses propres favoris.
- Les favoris déjà enregistrés dans un navigateur sont envoyés automatiquement au compte à la première ouverture : rien n'est perdu.
- Une copie locale reste utilisée en secours si le serveur n'est pas joignable.

## 1.0.1

### Corrections

- Une fine bande de l'image du programme dépassait sous l'en-tête : elle est maintenant coupée proprement.

### Nouveau

- **[Démo en ligne](https://aubierr.github.io/ha-livebox-card/test/)** : essayez la carte dans le navigateur avec un décodeur simulé, sans rien installer.

## 1.0.0

Première version de **Livebox TV Card**, la carte Lovelace pour le décodeur TV UHD Orange avec l'intégration [liveboxtvuhd](https://github.com/AkA57/liveboxtvuhd).

### Fonctionnalités

- **Programme en cours** : visuel, titre, saison/épisode et barre de progression en direct
- **Changement de chaîne** depuis une liste recherchable (grille ou liste), avec **favoris** et **chaînes récentes**
- **Vrais logos des chaînes**, stockés en local : toute la liste Orange France et 183 des 187 chaînes de la liste Caraïbes
- **Contrôles** : marche/arrêt, chaîne +/−, lecture/pause, volume +/−, muet
- **Télécommande** intégrée et **pavé numérique** (tapez `6` → M6)
- **Mode veille compact** : décodeur éteint, la carte tient sur une ligne ; choisir une chaîne l'allume puis zappe dessus
- Mise à jour immédiate de l'affichage au changement de chaîne
- **Éditeur visuel**, thèmes clair et sombre
