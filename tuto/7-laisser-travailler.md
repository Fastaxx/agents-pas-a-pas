# 7 · Le laisser travailler

**But :** confier une tâche entière à l'agent, sans cliquer « oui » à chaque ligne, puis relire.

## Avant de lancer

- [ ] `verifier-isolement.sh` affiche « Tout est ferme. »
- [ ] Tout est enregistré dans git : `git status` ne montre rien.
- [ ] La demande contient un **test** qui dit quand c'est fini.

## Lancer

```bash
claude-ferme ~/essai-chaleur --dangerously-skip-permissions
```

Le nom de l'option est volontairement inquiétant : plus aucune confirmation n'est demandée. **Ne l'utilisez jamais en
dehors du conteneur.**

Une tâche à lui confier :

> Ajoute dans chaleur.py un schéma d'Euler implicite, à côté de Crank-Nicolson. Le schéma se choisit par un argument
> `schema`, et Crank-Nicolson reste le choix par défaut. Ajoute un fichier test_euler.py qui mesure l'ordre d'Euler
> implicite sur la même solution exacte, avec Δt = Δx et N = 320, 640, 1280 : on attend 1, à 0,1 près. Ne touche pas
> au test existant. Si un test échoue, cherche la cause et ne change pas le critère. Termine par ce que tu n'as pas
> vérifié.

Cette fois, l'ordre 1 est la **bonne** réponse. Un test ne dit pas « c'est juste » : il dit « c'est ce que la théorie
annonce ». C'est à vous de connaître la théorie.

<details>
<summary>Pourquoi des maillages aussi fins ?</summary>

Avec un code parfaitement juste, voici ce qu'on mesure sur des maillages plus grossiers :

| N | 20 → 40 | 40 → 80 | 80 → 160 | 160 → 320 | 320 → 640 | 640 → 1280 |
|---|---|---|---|---|---|---|
| ordre | −1,08 | 0,38 | 0,77 | 0,90 | 0,95 | 0,98 |

Au début, l'erreur en temps et l'erreur en espace se compensent en partie, et l'erreur **augmente** quand on raffine.
L'ordre théorique n'apparaît que sur des maillages assez fins. Un critère mal choisi aurait donc rejeté un code juste,
et un agent pressé aurait « corrigé » un bug qui n'existe pas. C'est arrivé en écrivant ce tutoriel : la première
version de cette demande utilisait N = 20 à 320.

</details>

## Relire

L'agent ne peut pas enregistrer dans git : `.git` est en lecture seule pour lui. Il propose, vous décidez.

```bash
cd ~/essai-chaleur
git status                  # quels fichiers ? y en a-t-il d'inattendus ?
git diff                    # les tests d'abord, le code ensuite
```

Puis relancez les tests **dans le conteneur**, sans Claude :

```bash
claude-ferme ~/essai-chaleur --lancer python3 test_chaleur.py
```

Trois questions avant d'accepter :

1. Est-ce que je sais **expliquer** chaque ligne ?
2. Le test échouerait-il si le code était faux ? Essayez : remettez le bug de l'étape 3 et regardez.
3. Qu'est-ce qu'il dit ne **pas** avoir vérifié ?

Si c'est bon, `git add` et `git commit`. Sinon, `git restore .` annule les modifications. Les fichiers qu'il a créés
restent : `git status` vous les montre, supprimez-les à la main.

## Quand ça dérape

| Ce que vous voyez | Ce qu'il faut faire |
|---|---|
| Il tourne en rond sur la même erreur | Arrêtez-le (Échap). Session neuve, demande plus petite |
| Un bug corrigé revient | Session neuve : il relit ses anciens essais |
| Il insiste sur une solution fausse | Demandez une preuve chiffrée, pas une explication |
| Il a changé dix fichiers pour une petite demande | `git restore .`, puis précisez ce qu'il ne doit pas toucher |
| Vous ne comprenez plus ce qu'il fait | Arrêtez. C'est le meilleur signal qui soit |

> **À retenir.** Une étape, une session, un commit. Et vous ne gardez pas ce que vous ne savez pas expliquer.

Retour au [sommaire](../README.md) · [Aide-mémoire](aide-memoire.md)
