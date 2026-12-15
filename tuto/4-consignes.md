# 4 · Le fichier de consignes

**But :** ne plus répéter les mêmes règles à chaque session.

Une session neuve ne sait rien de la précédente. Ce qui doit rester, on l'écrit dans un fichier.

## Créer le fichier

À la racine de `~/essai-chaleur`, créez `AGENTS.md`, un nom que plusieurs agents reconnaissent :

```markdown
# Consignes du projet

## Le projet
Equation de la chaleur 1D, Crank-Nicolson. Python pur, aucun paquet externe.

## Regles
- Une seule chose a la fois.
- Lance `python3 test_chaleur.py` avant de dire que c'est fini.
- Ne modifie jamais un test ou un seuil pour le faire passer. Dis-le-moi.
- Termine par ce que tu n'as pas verifie.

## Pieges rencontres
- Crank-Nicolson : la valeur au bord se prend a l'instant n ET a l'instant n+1.
```

Claude Code lit `CLAUDE.md`. Pour ne pas écrire les choses deux fois, créez un `CLAUDE.md` d'une seule ligne, qui
inclut l'autre fichier :

```markdown
@AGENTS.md
```

## Vérifier qu'il est lu

Ouvrez une session neuve et demandez :

> Quelles sont les règles de ce projet ?

S'il ne les cite pas, il ne les a pas lues : regardez le nom et l'emplacement du fichier.

## Le faire vivre

- Gardez-le court. S'il fait trois pages, la règle importante sera noyée.
- À chaque erreur corrigée, ajoutez **une ligne** dans « Pièges rencontrés ».
- Une consigne est une demande, pas un verrou. L'agent peut passer à côté. Pour interdire vraiment, il faut une
  permission (étape 5) ou un conteneur (étape 6).

> **À retenir.** Le code peut se réécrire. La liste de vos erreurs, non.

Suite : [5 · Les permissions](5-permissions.md)
