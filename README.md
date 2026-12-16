# Les agents de code, pas à pas

Un tutoriel pour apprendre à travailler avec un agent de code quand on fait du calcul scientifique, **sans lui
donner les clés de la maison**.

Vous partez d'un petit solveur de l'équation de la chaleur. Il tourne, son test passe, et il est faux. À la fin,
vous savez faire trouver l'erreur à un agent, vérifier ce qu'il raconte, et le laisser travailler seul dans un
conteneur qui n'a accès ni à Internet ni au reste de votre machine.

## Le parcours

| | Étape | Ce que vous saurez faire | Durée |
|---|---|---|---|
| 0 | [Comprendre](tuto/0-comprendre.md) | Dire ce qu'est un agent, et ce qu'il n'est pas | 5 min |
| 1 | [Première session](tuto/1-premiere-session.md) | Installer Claude Code et lui faire lire un projet | 15 min |
| 2 | [Bien demander](tuto/2-bien-demander.md) | Écrire une demande qui ne laisse rien à deviner | 15 min |
| 3 | [Vérifier](tuto/3-verifier.md) | Débusquer une erreur silencieuse | 25 min |
| 4 | [Le fichier de consignes](tuto/4-consignes.md) | Ne plus répéter les mêmes règles | 10 min |
| 5 | [Les permissions](tuto/5-permissions.md) | Choisir ce que l'agent fait sans demander | 10 min |
| 6 | [Le conteneur fermé](tuto/6-conteneur.md) | Lancer Claude dans Docker, sans accès extérieur | 20 min |
| 7 | [Le laisser travailler](tuto/7-laisser-travailler.md) | Lui confier une tâche et relire le résultat | 15 min |

À garder sous la main : l'[aide-mémoire](tuto/aide-memoire.md).

Faites les étapes dans l'ordre. Si vous venez seulement pour Docker, allez directement à l'étape 6.

## Ce qu'il vous faut

- Linux, macOS, ou Windows avec WSL2
- `git` et `python3` (aucun paquet Python à installer)
- un compte Claude payant ou un compte API : l'offre gratuite ne donne pas accès à Claude Code
- pour les étapes 6 et 7 : Docker 28 ou plus récent, avec Docker Compose

## Le conteneur en trois commandes

```bash
cd conteneur
./verifier-isolement.sh          # construit les images, puis vérifie que tout est fermé
./claude-ferme ~/mon-projet      # lance Claude sur ce dossier, et seulement celui-là
./claude-ferme --journal         # montre ce qui a essayé de sortir
```

## Ce qu'il y a dans le dépôt

```
tuto/        les étapes
exercice/    le solveur à corriger, et son test trop gentil
solution/    à n'ouvrir qu'après l'étape 3
conteneur/   l'image Docker, le proxy, le script de lancement et sa vérification
```

## Et avec un autre agent ?

Les étapes 0 à 5 valent aussi pour Codex, Copilot ou Mistral Vibe : seuls les noms des commandes changent. Le
conteneur est écrit pour Claude Code. Pour l'adapter, changez la ligne d'installation dans `conteneur/Dockerfile` et
les domaines dans `conteneur/proxy/domaines-autorises.txt`.

## Ce qui a été testé

Le conteneur a été testé en décembre 2026 sous Debian, avec Docker 29.9 et Claude Code 2.1.345, y compris la connexion
avec un vrai compte claude.ai. Il n'a pas été essayé sous macOS ni WSL2. `verifier-isolement.sh` utilise `hostname -I`, qui n'existe pas sous macOS.

## Licence

MIT, voir [LICENSE](LICENSE).
