# Aide-mémoire

## La méthode

1. **Découper** : un seul sous-problème.
2. **Donner le contexte** : les fichiers à lire.
3. **Demander** : but, données exactes, sortie attendue, test.
4. **Lancer.**
5. **Vérifier** : les tests d'abord, le code ensuite.
6. **Noter** le piège dans `AGENTS.md`.

## Modèle de demande

```
Lis <fichiers>.
Je veux <but, en une phrase>.
Données : <équation, conditions aux limites, paramètres, conventions>.
Sortie : <fichier, tableau, figure>.
C'est réussi si <critère mesurable>.
Ne touche pas à <fichiers>. Ne change pas les critères des tests.
Termine par ce que tu n'as pas vérifié.
```

## Commandes

| | |
|---|---|
| `claude --permission-mode plan` | lire et proposer |
| `/context` | ce qui remplit sa mémoire |
| `/clear` | repartir de zéro |
| Échap | l'interrompre |
| `claude-ferme PROJET` | Claude dans le conteneur fermé |
| `claude-ferme PROJET --lancer CMD` | une commande dans le conteneur, sans Claude |
| `claude-ferme --journal` | ce qui a essayé de sortir |
| `claude-ferme --construire` | après un changement du `Dockerfile` ou des domaines |
| `claude-ferme --arret` | arrêter le proxy |
| `git diff` / `git restore .` | relire / annuler |

## Tests utiles en calcul scientifique

| Test | Question |
|---|---|
| Convergence en maillage | L'erreur diminue-t-elle à l'ordre prévu ? |
| Solution manufacturée | Retrouve-t-on une solution choisie d'avance ? |
| Bilan | Ce qui entre moins ce qui sort, est-ce ce qui s'accumule ? |
| Cas limite | Que se passe-t-il quand un paramètre tend vers 0 ? |
| État au repos | Ce qui ne doit pas bouger reste-t-il immobile ? |
| Définitions | Les nombres sans dimension sont-ils définis comme dans l'article ? |
