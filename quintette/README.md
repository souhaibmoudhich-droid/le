# Quintette

Jeu de mots en français : trouvez le mot de 5 lettres en 6 essais.

- **Vert** : la lettre est dans le mot, à la bonne place.
- **Jaune** : la lettre est dans le mot, mais à une autre place.
- **Gris** : la lettre n'est pas dans le mot.

Ouvrez `index.html` dans un navigateur : tout tient dans ce fichier, sans serveur ni connexion
(seule la police Rubik vient de Google Fonts).

- N'importe quelles 5 lettres sont acceptées comme essai, même si ce n'est pas un vrai mot.
- 1 643 mots courants à deviner.
- Les accents ne comptent pas (É, È, Ê se tapent E ; Ç se tape C).
- **Mot du jour** (le même pour tout le monde, change à minuit) et **partie libre** (illimitée).
- Clavier AZERTY à l'écran et clavier physique, mode difficile, statistiques et séries,
  résultat à copier, lien vers la définition sur le Wiktionnaire. La progression est gardée dans le navigateur.

## Listes de mots

`outils/listes.py` reconstruit les listes et les réécrit dans `index.html`
(dictionnaire Debian `wfrench`, fréquences `wordfreq`, lemmes `simplemma`).
