# 5 · Les permissions

**But :** choisir ce que l'agent peut faire sans vous demander.

## Les modes utiles

| Mode | Ce qui se passe | Quand |
|---|---|---|
| `plan` | Il lit et propose | Découvrir un projet, préparer un gros changement |
| `default` | Il demande avant de modifier ou de lancer | Pour commencer |
| `acceptEdits` | Il modifie les fichiers sans demander | Quand vous relisez avec `git diff` |
| `bypassPermissions` | Il ne demande plus rien | **Seulement dans un conteneur** |

On choisit au lancement : `claude --permission-mode acceptEdits`.

## Des règles précises

Créez `.claude/settings.json` dans votre projet :

```json
{
  "permissions": {
    "allow": ["Bash(python3 test_chaleur.py)"],
    "deny": ["Read(./.env)", "Bash(git push *)", "WebFetch", "WebSearch"]
  }
}
```

Le test se lance désormais sans confirmation, et `git push` est refusé. Les règles `deny` passent avant les autres.

## Leur limite

Une règle porte sur la forme d'une commande. `deny` sur `WebFetch` retire l'outil, mais si l'agent peut lancer un
script Python, ce script peut ouvrir une connexion. Les permissions évitent les accidents. Elles n'enferment pas.

Voici ce que vaut chaque protection :

| Protection | Arrête une maladresse | Arrête un programme hostile |
|---|---|---|
| Consigne dans `AGENTS.md` | Souvent | Non |
| Permissions | Oui, pour ce qui est prévu | Non |
| Commande `/sandbox` de Claude Code | Oui | Non : la [documentation](https://code.claude.com/docs/en/sandboxing) précise que ce n'est pas une frontière de sécurité |
| Conteneur fermé (étape 6) | Oui | En grande partie : [lisez ses limites](6-conteneur.md#ce-que-le-conteneur-ne-protège-pas) |

> **À retenir.** À force de cliquer « oui », on ne lit plus. Mieux vaut peu de questions, et un vrai mur autour.

Suite : [6 · Le conteneur fermé](6-conteneur.md)
