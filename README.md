# Carnet de voiture — agent IA pour suivre sa voiture sur téléphone

Une application web mobile qui tient le carnet de bord d'une voiture : kilométrage, prévisions, pleins et consommation, entretiens, coût mensuel, carte des trajets, plan d'entretien avec rappels dans l'agenda et diagnostic de panne guidé à la voix. Claude lit les photos du compteur et des tickets de carburant, et la personne valide avant tout enregistrement.

**[Voir la démo en ligne](https://belhoutmohamedmoetez-ship-it.github.io/carnet-de-voiture/)** · données fictives, rien n'est enregistré

<p>
  <img src="docs/captures/accueil.png" width="200" alt="Accueil : compteur, prévisions, coût mensuel">
  <img src="docs/captures/trajets.png" width="200" alt="Carte des trajets interactive">
  <img src="docs/captures/voiture.png" width="200" alt="Fiche voiture avec modèle 3D">
  <img src="docs/captures/entretien.png" width="200" alt="Plan d'entretien avec états et rappels agenda">
  <img src="docs/captures/diagnostic.png" width="200" alt="Diagnostic guidé avec garde-fou de sécurité">
  <img src="docs/captures/accueil-sombre.png" width="200" alt="Accueil en mode sombre">
</p>

## Le problème

Savoir combien on roule, quand faire la vidange ou ce que coûte vraiment sa voiture demande des calculs que personne ne fait. Les données existent pourtant déjà : le compteur, les tickets de carburant, l'historique de trajets du téléphone. Le carnet les rassemble et fait les calculs à la place de la personne.

## Ce que fait l'application

| Écran | Fonctions |
|---|---|
| **Accueil** | Compteur kilométrique, km du mois, prévision du trimestre et de l'année avec fourchette basse/haute, consommation L/100 km, coût de la voiture par mois (carburant, entretien, assurance) avec sélecteur Mois / Trimestre / Année, prochain entretien, résumé de la semaine |
| **Ajouter** | Quatre façons de saisir les km : photo du compteur lue par Claude, ticket de carburant lu par Claude, import de l'historique Google Maps (Takeout, Android, iPhone), saisie manuelle |
| **Entretien** | Plan d'entretien du modèle (proposé par Claude ou plan type, validé ligne par ligne), échéance au premier atteint entre km et date (date estimée avec la prévision), états OK / bientôt / en retard, export `.ics` avec rappel 7 jours avant, huile recommandée et contrôle de la norme à la saisie d'une vidange |
| **Diagnostic** | Conversation guidée, une question à la fois, saisie au clavier ou à la voix (dictée) et photo d'un voyant ; 2 à 3 causes probables et niveau d'urgence ; résumé pour le garagiste enregistré dans l'historique |
| **Trajets** | Carte SVG interactive (zoom au doigt, pan, info-bulles), trajets fréquents, lieux, statistiques, bouton « Rejouer les trajets », conseil filtre à particules si beaucoup de trajets courts |
| **Historique** | Onglets Relevés / Pleins / Entretiens / Diagnostics, graphique des km cumulés avec projection en pointillés et curseur au doigt |
| **Ma voiture** | Fiche (marque, modèle, carrosserie, motorisation, couleur, assurance) et aperçu 3D à la couleur choisie : vrai modèle glTF pour la Peugeot 207, miniature aux proportions réelles pour les autres modèles |

### Les choix qui comptent

- **L'IA propose, la personne valide.** Chaque lecture de photo s'affiche avec un niveau de confiance avant d'être enregistrée, et un contrôle de cohérence refuse un kilométrage inférieur au précédent ou un saut irréaliste.
- **Une prévision simple et expliquée.** Moyenne de km par jour pondérée vers les semaines récentes, avec une fourchette plutôt qu'un chiffre unique.
- **Plusieurs sources, sans doublons.** Un ticket avec kilométrage crée aussi un relevé ; l'import Maps ne garde que les trajets en voiture et ajoute un relevé estimé par semaine.
- **Des garde-fous de sécurité indépendants de l'IA.** Les signes de danger (freins, direction, fumée, voyant huile ou température, odeur de carburant) sont détectés dans le texte par la page elle-même, négations comprises, et affichent tout de suite « arrêtez-vous et appelez une dépanneuse » ; l'IA ne peut que relever l'urgence, jamais la baisser, et ne conseille aucune réparation dangereuse. Sans Claude (démo), un moteur de règles prend le relais.
- **Un résumé chaque lundi.** Une tâche planifiée lit la base le lundi matin et envoie une notification sur le téléphone : km de la semaine, prévision, entretiens à venir, relevé à faire.
- **Pensé pour le téléphone.** Une seule colonne, barre d'onglets en bas, zones sûres de l'écran respectées, mode sombre automatique, animations désactivées si l'utilisateur réduit les mouvements.

## Stack technique

- **HTML, CSS et JavaScript sans framework**, en un seul fichier (`index.html`, environ 1 300 lignes)
- **Claude** (Anthropic) dans la page : lecture d'images en JSON structuré (compteur, ticket de carburant, voyant), plan d'entretien du modèle, diagnostic conversationnel
- **Dictée vocale** et **téléchargements** (fichiers `.ics`, résumés `.txt`) fournis par la plateforme des artefacts
- **Base de données de l'artefact Claude** : collections `car`, `readings`, `fuel`, `entretiens`, `trajets`, `plan`, `diagnostics`, synchronisées en temps réel entre appareils
- **three.js r128** + GLTFLoader pour la 3D ; modèle converti depuis Blender par un script Python (`outils/blend_export.py`)
- **Graphiques et carte en SVG fait main** : aucune bibliothèque de graphiques ni de tuiles cartographiques
- Polices Barlow et Barlow Semi Condensed, inspirées de la signalisation routière française

## Deux versions

| | Version complète | Démo de ce dépôt |
|---|---|---|
| Où | Artefact Claude sur claude.ai, ajouté à l'écran d'accueil du téléphone | GitHub Pages ou n'importe quel serveur statique |
| Données | Enregistrées et synchronisées | Générées à l'ouverture, rien n'est gardé |
| Lecture de photos par Claude | Oui | Non (le bouton l'indique) |

Le même fichier sert aux deux : sans environnement Claude, la page passe d'elle-même en mode démo.

## Lancer la démo en local

```bash
git clone https://github.com/belhoutmohamedmoetez-ship-it/carnet-de-voiture.git
cd carnet-de-voiture
python3 -m http.server 8000
# puis ouvrir http://localhost:8000
```

Un serveur est nécessaire (et non un double-clic sur le fichier) car le modèle 3D est chargé à part.

## Structure

```
index.html              l'application entière (interface, calculs, carte, 3D)
p207.json               modèle 3D de la Peugeot 207 au format glTF
vendor/                 three.js r128 et GLTFLoader (licence MIT)
outils/blend_export.py  conversion du fichier Blender en glTF
docs/captures/          captures d'écran
```

## Feuille de route

- [x] Fiche voiture, relevés (photo, ticket, Google Maps, manuel), prévisions
- [x] Pleins et consommation, entretiens, coût mensuel, carte des trajets
- [x] Plan d'entretien du modèle avec rappels dans l'agenda (.ics)
- [x] Diagnostic guidé par la voix, avec garde-fous de sécurité
- [x] Résumé hebdomadaire envoyé le lundi matin

## Crédits et licences

- Code : licence MIT (voir `LICENSE`).
- Modèle 3D Peugeot 207 : **Qba**, publié sur Blend Swap sous licence **CC BY 3.0**, simplifié pour le web. Il s'agit d'une création de fan : usage non commercial uniquement.
- three.js : © three.js authors, licence MIT (`vendor/LICENSE-three.txt`).
- Peugeot est une marque de Stellantis ; ce projet n'y est pas affilié.

Conçu et construit avec Claude Code.
