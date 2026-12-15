# 0 · Comprendre

## Un chat et un agent

Dans un **chat**, vous posez une question, vous copiez la réponse, vous la collez, vous lancez, ça plante, vous
recopiez l'erreur. La boucle, c'est vous.

Un **agent** fait ces allers-retours lui-même :

```
votre demande ──► le modèle écrit la suite ──► appel d'outil ──► résultat
                          ▲                (lire, écrire, lancer)    │
                          └──────────────────────────────────────────┘
```

Il lit vos fichiers, il les modifie, il lance des commandes, il lit l'erreur et il recommence.

## Deux choses à garder en tête

**Il écrit du vraisemblable, pas du vrai.** Le modèle produit la suite la plus probable. C'est souvent juste. Quand
ça ne l'est pas, le ton ne change pas.

**Il agit avec vos droits.** Sans protection, une commande lancée par l'agent peut faire ce que vous pouvez faire :
lire vos clés SSH, effacer un dossier, envoyer un fichier quelque part. Il n'a pas besoin d'être malveillant. Il
suffit d'une commande mal choisie, ou d'une page web piégée qui lui donne des instructions.

La première idée explique les étapes 2 à 4, la seconde les étapes 5 à 7.

## Ce que voit le fournisseur

Ce que l'agent lit part sur les serveurs du fournisseur, puisque c'est là que tourne le modèle. **Un conteneur n'y
change rien.** Avant d'ouvrir un projet, demandez-vous ce qui n'a pas le droit de sortir : code d'un partenaire,
données non publiées, article en relecture. Pour ça, il faut un modèle local ou l'accord des personnes concernées.

Suite : [1 · Première session](1-premiere-session.md)
