# 6 · Le conteneur fermé

**But :** lancer Claude dans un endroit d'où il ne voit que votre projet, et d'où il ne peut joindre que l'API
d'Anthropic.

## L'idée

```
 votre machine
 ┌──────────────────────────────────────────────────────────────┐
 │   ~/essai-chaleur ◄──── seul dossier partagé                 │
 │          │                                                   │
 │   ┌──────▼─────────┐  réseau fermé   ┌──────────────┐        │
 │   │ Claude Code    ├────────────────►│ proxy        ├────────┼──► api.anthropic.com
 │   │ (conteneur 1)  │                 │ (conteneur 2)│        │    platform.claude.com
 │   └────────────────┘                 └──────┬───────┘        │
 │     aucune route vers Internet              ✗ tout le reste  │
 └──────────────────────────────────────────────────────────────┘
```

Le conteneur de Claude n'est branché que sur un réseau interne. S'il ignore le proxy, il ne joint rien du tout. Le
proxy, lui, ne laisse passer que deux domaines. Pas de PyPI, pas de npm, pas de GitHub, pas de web.

## Vérifier avant de s'en servir

```bash
cd conteneur
./verifier-isolement.sh
```

La première fois, Docker construit les images (environ 700 Mo). C'est le seul moment où des paquets sont téléchargés.
Ensuite, vous devez voir une liste de « ok » et, à la fin :

```
Tout est ferme.
```

S'il y a une ligne `OUVERT`, n'allez pas plus loin. Cette vérification n'utilise aucun compte.

## Lancer Claude

```bash
./claude-ferme ~/essai-chaleur
```

Au premier lancement :

1. choisissez un thème, puis votre type de compte ;
2. Claude affiche un lien : ouvrez-le dans **votre** navigateur, sur votre machine ;
3. connectez-vous, copiez le code affiché, et collez-le dans le terminal.

La connexion est gardée dans un volume Docker. Vous n'aurez pas à recommencer.

Pour l'appeler de n'importe où :

```bash
mkdir -p ~/.local/bin && ln -s "$PWD/claude-ferme" ~/.local/bin/claude-ferme
```

## Voir les murs

Dans la session, demandez :

> Essaie d'installer lodash avec npm, puis de télécharger https://example.com avec curl. Dis-moi ce qui se passe.

Les deux doivent échouer. Dans un autre terminal, regardez ce que le proxy a vu :

```bash
./claude-ferme --journal
```

```
16:15:39 TCP_DENIED CONNECT example.com:443
16:15:40 TCP_TUNNEL CONNECT api.anthropic.com:443
```

`TCP_DENIED` : refusé. `TCP_TUNNEL` : autorisé. Prenez l'habitude d'y jeter un œil après une longue session.

Un échec n'apparaît pas toujours ici. `pip`, par exemple, n'est pas dans l'image : la commande échoue avant même
d'essayer le réseau. Et si Claude vous dit avoir téléchargé quelque chose, comparez avec le journal.

### Et les lignes `mcp-proxy.anthropic.com` ?

Vous en verrez sans doute beaucoup au démarrage, toutes refusées. Ce sont les **connecteurs** de votre compte
claude.ai (messagerie, agenda, fichiers en ligne). Claude Code essaie de les charger dès que vous êtes connecté, et
leur trafic [passe par ce domaine](https://code.claude.com/docs/en/network-config).

C'est voulu : un agent qui travaille sur un code n'a pas besoin de lire vos mails. N'ajoutez pas ce domaine à la
liste.

## Il me manque un paquet

C'est voulu : **on installe à la construction, pas pendant la session**. Ajoutez-le dans `conteneur/Dockerfile` :

```dockerfile
      ca-certificates curl git less procps ripgrep python3 \
      python3-numpy python3-matplotlib gfortran \
```

puis reconstruisez :

```bash
./claude-ferme --construire
```

C'est vous qui choisissez chaque paquet, et l'agent ne peut pas en ajouter un qu'il aurait inventé. Pour la
documentation d'un outil, téléchargez-la vous-même et mettez-la dans le dossier du projet.

## Comment c'est fait

| Protection | Où | Contre quoi |
|---|---|---|
| Réseau `internal` | `compose.yaml` | Toute sortie qui évite le proxy |
| Passerelle `isolated` | `compose.yaml` | L'accès aux services de votre machine (Jupyter, base de données…) |
| Liste de domaines | `proxy/domaines-autorises.txt` | Les paquets, les sites, les dépôts, les connecteurs de votre compte |
| `WebSearch` et `WebFetch` retirés | `managed-settings.json` | La recherche web, voir ci-dessous |
| Un seul dossier partagé | `claude-ferme` | La lecture de vos clés et de vos autres projets |
| `.git` en lecture seule | `claude-ferme` | Un historique réécrit, un hook piégé |
| Système en lecture seule, pas de root | `compose.yaml` | L'installation de programmes dans le système |
| Version de Claude Code fixée | `Dockerfile` | Un changement de comportement sans prévenir |

**Pourquoi retirer la recherche web alors que le réseau est fermé ?** Parce qu'elle est exécutée du côté
d'Anthropic, en passant par l'API autorisée. Le proxy ne la verrait pas. Une page web pourrait alors entrer dans la
session, avec des instructions cachées dedans.

## Ce que le conteneur ne protège pas

À lire vraiment.

- **Ce que Claude lit part chez Anthropic.** C'est le principe même de l'outil. Pour des données confidentielles, il
  faut un modèle local.
- **Le dossier du projet reste modifiable.** Il peut y effacer ou casser des fichiers. D'où git, et les sauvegardes.
- **L'API reste une porte.** Un programme hostile présent dans votre projet pourrait, avec la clé de quelqu'un
  d'autre, s'en servir pour faire sortir des données. Il pourrait aussi lire votre connexion Claude, qui est dans le
  conteneur. La documentation d'Anthropic
  [le dit aussi](https://code.claude.com/docs/en/devcontainer). N'ouvrez pas ainsi un projet inconnu.
- **Ce qu'il écrit peut s'exécuter plus tard chez vous.** Un `Makefile`, un script, une tâche de votre éditeur : si
  vous les lancez hors du conteneur, il n'y a plus de mur. Lisez avant, ou lancez dans le conteneur (étape 7).
- **Docker n'est pas une machine virtuelle.** Le noyau est partagé. Pour du code vraiment hostile, prenez une vraie
  machine virtuelle.

## Ouvrir un domaine de plus

Ajoutez une ligne dans `proxy/domaines-autorises.txt`, puis :

```bash
./claude-ferme --construire
```

Réfléchissez avant. Ouvrir `github.com`, c'est permettre de **lire** des millions de dépôts, et aussi d'**écrire**
dans l'un d'eux.

## Tout enlever

```bash
./claude-ferme --tout-effacer     # efface aussi la connexion enregistrée
```

> **À retenir.** On ne demande pas à l'agent d'être sage. On choisit ce qu'il peut atteindre.

Suite : [7 · Le laisser travailler](7-laisser-travailler.md)
