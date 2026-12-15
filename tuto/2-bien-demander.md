# 2 · Bien demander

**But :** écrire une demande qui ne laisse rien à deviner.

## Les cinq cases

| | Case | Exemple |
|---|---|---|
| 1 | **Le but**, en une phrase | Mesurer l'ordre de convergence du solveur |
| 2 | **Ce qu'il doit lire** avant de commencer | `chaleur.py`, `test_chaleur.py` |
| 3 | **Les données exactes** | N = 20, 40, 80, 160, 320, avec Δt = Δx |
| 4 | **La sortie attendue** | Un tableau N, erreur, ordre |
| 5 | **Le test** | Crank-Nicolson : l'ordre doit être entre 1,9 et 2,1 |

Si vous laissez une case vide, l'agent la remplira à votre place avec ce qui lui paraît probable. Il ne vous le dira
pas toujours.

## L'exercice

Dans une session neuve, essayez d'abord la version courte :

> Vérifie que mon solveur est correct.

Notez ce qu'il fait : quel critère a-t-il choisi ? Vous l'a-t-il dit ? Puis fermez (`/exit`), annulez ses éventuelles
modifications, et relancez une session :

```bash
git status          # regardez d'abord ce qui a changé
git restore .       # remet les fichiers suivis dans leur état d'origine
```

Cette fois, écrivez vous-même la demande complète, avec les cinq cases. Ne lisez la suite qu'après avoir essayé.

<details>
<summary>Une version possible</summary>

> Lis chaleur.py et test_chaleur.py. Je veux mesurer l'ordre de convergence du solveur sur la solution exacte déjà
> présente dans le test. Prends N = 20, 40, 80, 160, 320, avec Δt = Δx. Affiche un tableau (N, erreur maximale à
> t = 1, ordre observé). Le schéma est Crank-Nicolson : l'ordre attendu est 2. Ne modifie pas chaleur.py. Si l'ordre
> n'est pas entre 1,9 et 2,1, ne corrige rien et dis-le-moi. Termine par ce que tu n'as pas vérifié.

</details>

## Ce que ça change en vrai

Un essai sur ce même problème, en partant de zéro, en Julia :

| | Échanges | Temps de l'agent | Prix |
|---|---|---|---|
| Demande vague, puis 5 corrections | 6 | 5 min 29 s | 1,57 $ |
| Demande précise, 15 lignes | 1 | 36 s | 0,20 $ |

Même erreur à l'arrivée. C'est un seul essai de chaque, pas une statistique.

> **À retenir.** Terminez vos demandes par « dis-moi ce que tu n'as pas vérifié ». C'est souvent la partie la plus
> utile de la réponse.

Suite : [3 · Vérifier](3-verifier.md)
