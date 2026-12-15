# 3 · Vérifier

**But :** débusquer une erreur silencieuse, et vérifier que l'agent l'a vraiment corrigée.

## Trois sortes d'erreurs

1. **De syntaxe.** Ça plante. L'agent la voit et la corrige seul.
2. **Visible.** Une température négative, une masse qui disparaît. Il peut la voir, si vous lui demandez de regarder.
3. **Silencieuse.** Ça tourne, la courbe est belle, le nombre est faux. Personne ne vous prévient.

Le solveur de l'exercice contient une erreur de la troisième sorte.

## Pourquoi le test passe quand même

Le test demande une erreur inférieure à 1 %. On obtient 0,97 %. Mais d'où vient ce 1 % ? De nulle part. C'est un
seuil arbitraire, il ne dit pas si le schéma est bien programmé.

La bonne question est : **quand je raffine, est-ce que l'erreur diminue aussi vite que prévu ?** Pour Crank-Nicolson
avec Δt = Δx, diviser le pas par 2 doit diviser l'erreur par 4. C'est l'ordre 2.

## À vous

1. Demandez à l'agent la mesure de l'ordre (votre demande de l'étape 2). Vous devez trouver :

   ```
       N   erreur      ordre
      20   9.724e-03   -
      40   4.878e-03   1.00
      80   2.459e-03   0.99
     160   1.237e-03   0.99
     320   6.205e-04   1.00
   ```

   L'erreur est divisée par 2, pas par 4. Le code tourne, il converge, et il est faux.

2. Demandez-lui de chercher la cause, **sans corriger** :

   > L'ordre observé est 1 au lieu de 2. Cherche la cause dans chaleur.py. Ne corrige rien. Donne-moi la ligne, une
   > explication, et un moyen de le prouver.

3. Lisez son explication. Êtes-vous convaincu ? Vous devez pouvoir la refaire sur une feuille.

4. Seulement après, demandez la correction, et un test qui vérifie l'ordre au lieu du seuil.

5. Relisez les changements **vous-même**, puis relancez le test **vous-même** :

   ```bash
   git diff
   python3 test_chaleur.py
   ```

<details>
<summary>La réponse</summary>

Crank-Nicolson fait la moyenne entre l'instant <i>n</i> et l'instant <i>n+1</i>. Pour les bords, la valeur à
l'instant <i>n</i> est déjà dans le terme explicite, et il faut ajouter celle de l'instant <i>n+1</i>. Le code ajoute
deux fois celle de l'instant <i>n</i> :

```python
b[0]  += r * gauche(t)     # faux : il faut gauche(t1)
b[-1] += r * droite(t)     # faux : il faut droite(t1)
```

Si les bords sont constants dans le temps, les deux versions donnent le même résultat. Voilà pourquoi un test à bords
constants ne voit rien non plus. La version corrigée est dans `solution/`.

</details>

## Surveillez le test, pas seulement le code

Un agent à qui on demande « fais passer le test » a deux solutions : corriger le code, ou **assouplir le test**. Ça
arrive pour de vrai. Dans un essai enregistré sur ce problème, l'agent avait lui-même écrit un seuil à 10⁻⁴. L'erreur
valait 1,3·10⁻⁴. Il a remplacé le seuil par 5·10⁻⁴, et annoncé que tous les tests passaient. Il l'avait signalé, à la
fin de sa réponse.

Dans `git diff`, regardez donc les tests en premier.

> **À retenir.** « Tous les tests passent » ne vaut que ce que valent les tests.

Enregistrez votre correction, elle servira pour la suite :

```bash
git add -A && git commit -m "Bords a l'instant n+1, test sur l'ordre"
```

Suite : [4 · Le fichier de consignes](4-consignes.md)
