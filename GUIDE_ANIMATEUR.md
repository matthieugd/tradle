# Guide de l'Animateur — Quiz Tradle

Ce dossier contient tout ce qu'il faut pour animer votre quiz inspiré de **Tradle** (`games.oec.world/en/tradle/`).

## Contenu du dossier

- **`images/`** : les 7 images treemap haute résolution (1600×1000 px) à projeter ou partager :
  - `exemple_1_france.png` — Exemple 1 : **France**
  - `exemple_2_canada.png` — Exemple 2 : **Canada**
  - `pays_1.png` à `pays_5.png` — Les 5 pays mystères (sans nom ni drapeau)
- **`calculateur_animateur.html`** : outil hors-ligne (à ouvrir dans votre navigateur) pour calculer instantanément la **distance (km)**, la **direction** et la **proximité (%)** entre n'importe quel pays proposé et le pays cible, avec un bouton 📋 pour copier le résultat façon Tradle dans un chat.
- **`generate_images.py`** : le script Python qui a généré les 7 images (modifiable si vous souhaitez changer un pays ou en ajouter d'autres).

---

## Comment animer le quiz

1. **Expliquez les règles** avec `exemple_1_france.png` et `exemple_2_canada.png` :
   - Chaque rectangle représente un produit exporté ; sa taille est proportionnelle à sa part dans les exportations totales du pays.
   - Les couleurs regroupent les grandes familles (bleu = machines, violet = transports, vert = végétaux, marron = énergie/minerais, jaune = métaux précieux, orange = produits animaux, rose = chimie/pharma).
   - Le total des exportations en haut à droite donne un gros indice sur la taille économique du pays !
2. **Lancez chaque manche** en affichant `pays_1.png`, puis `pays_2.png`, etc.
3. **À chaque proposition** d'un joueur, tapez le pays dans `calculateur_animateur.html` et annoncez la distance, la direction et la proximité (exactement comme dans Tradle).

---

## Fiche Réponses (ne pas partager aux joueurs !)

| Image | Pays cible | Difficulté | Total exports (2024) | Indices clés à noter |
| :--- | :--- | :--- | :--- | :--- |
| `exemple_1_france.png` | **France** 🇫🇷 | Exemple | 636 Md$ | Avions (Airbus), médicaments, parfums, voitures, vins, maroquinerie |
| `exemple_2_canada.png` | **Canada** 🇨🇦 | Exemple | 570 Md$ | Pétrole brut (20,5 %), voitures, or, gaz, aluminium, bois scié, blé & canola |
| `pays_1.png` | **Japon** 🇯🇵 | Facile | 739 Md$ | Voitures (15,4 %), machines semi-conducteurs, circuits intégrés, navires, motos |
| `pays_2.png` | **Brésil** 🇧🇷 | Facile / Moyen | 354 Md$ | Soja (13,8 %), pétrole brut (12,8 %), minerai de fer (9,2 %), sucre, café, bœuf, avions (Embraer) |
| `pays_3.png` | **Côte d'Ivoire** 🇨🇮 | Moyen | 25,6 Md$ | 1er exportateur mondial de cacao (fèves + pâte + beurre > 31 %), or (22,8 %), caoutchouc, noix de cajou |
| `pays_4.png` | **Nouvelle-Zélande** 🇳🇿 | Moyen / Difficile | 45,0 Md$ | Lait en poudre & beurre (> 20 %), viande ovine & bovine, bois brut, kiwis (4,8 %), vin |
| `pays_5.png` | **Suisse** 🇨🇭 | Difficile / Piège | 405 Md$ | Piège classique : l'or (27,6 %) fait penser à l'Afrique, mais vaccins/médicaments (24 %) + montres (6,6 %) trahissent la Suisse ! |
