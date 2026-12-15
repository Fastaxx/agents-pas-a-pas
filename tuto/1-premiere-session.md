# 1 · Première session

**But :** installer Claude Code et lui faire lire un projet, sans qu'il y touche.

## Installer

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

D'autres méthodes (apt, Homebrew, npm, Windows) sont décrites dans la
[documentation](https://code.claude.com/docs/en/setup).

## Préparer un dossier d'essai

Travaillez sur une copie, avec un dépôt git tout neuf. Git est votre bouton « annuler ».

```bash
cp -r exercice ~/essai-chaleur
cd ~/essai-chaleur
git init && git add -A && git commit -m "Point de depart"
python3 test_chaleur.py
```

Vous devez voir :

```
erreur maximale, N = 20 : 9.72e-03
Test reussi.
```

Tout a l'air en ordre. Retenez bien ce « Test reussi ».

## Lancer Claude en mode « plan »

```bash
claude --permission-mode plan
```

Au premier lancement, il vous demande de vous connecter. En mode plan, il lit, il réfléchit, il propose, et il ne
modifie normalement pas vos fichiers.

Demandez-lui :

> Lis chaleur.py et test_chaleur.py. Explique-moi en dix lignes quelle équation est résolue, avec quel schéma, et ce
> que le test vérifie vraiment.

## Regardez ce qu'il fait

- Il **ouvre les fichiers**. Vous voyez chaque lecture s'afficher.
- Il vous **résume** le schéma. Comparez avec le code : est-ce que c'est exact ?
- Tapez `/context` pour voir ce qui remplit sa mémoire.

Il est possible qu'il remarque déjà quelque chose de louche dans le code. Ne corrigez rien pour l'instant : à l'étape
3, vous apprendrez à le **prouver**.

Pour quitter : `/exit`.

> **À retenir.** Dans un projet que vous ne connaissez pas, commencez toujours par faire lire et expliquer. C'est
> gratuit en risque, et vous voyez tout de suite s'il a compris.

Suite : [2 · Bien demander](2-bien-demander.md)
