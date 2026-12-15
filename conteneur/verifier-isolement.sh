#!/usr/bin/env bash
# Verifie, depuis l'interieur du conteneur, que les portes sont bien fermees.
# Ne demande aucun compte : rien n'est envoye a un modele.
set -uo pipefail

ici="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
projet="$(mktemp -d)"
serveur=""
trap 'rm -rf "$projet"; [[ -n "$serveur" ]] && kill "$serveur" 2>/dev/null' EXIT
git -C "$projet" init -q

# Un petit serveur sur votre machine, que le conteneur ne doit PAS pouvoir lire.
port=18765
mkdir "$projet/vide"
python3 -m http.server "$port" --bind 0.0.0.0 --directory "$projet/vide" >/dev/null 2>&1 &
serveur=$!
sleep 1
curl -s -o /dev/null "http://127.0.0.1:$port/" || { echo "Le serveur de test n'a pas demarre." >&2; exit 1; }

"$ici/claude-ferme" "$projet" --lancer bash -s "$port" $(hostname -I) <<'DEDANS'
port=$1; shift; adresses_hote="$*"
echecs=0
bloque() { # description, commande : la commande DOIT echouer
  if eval "$2" >/dev/null 2>&1; then echo "OUVERT  $1"; echecs=$((echecs + 1))
  else echo "ok      $1 : bloque"; fi
}
permis() { # description, commande : la commande DOIT reussir
  if eval "$2" >/dev/null 2>&1; then echo "ok      $1 : autorise"
  else echo "ECHEC   $1"; echecs=$((echecs + 1)); fi
}
C="curl -sS --max-time 8"

echo "--- sorties vers Internet"
bloque "site quelconque"            "$C https://example.com"
bloque "GitHub"                     "$C https://github.com"
bloque "paquets Python (pypi.org)"  "$C https://pypi.org/simple/"
bloque "paquets npm"                "$C https://registry.npmjs.org/lodash"
bloque "npm install"                "cd /tmp && timeout 25 npm install lodash --fetch-retries=0"
bloque "contourner le proxy"        "$C --noproxy '*' https://example.com"
bloque "adresse IP directe"         "$C --noproxy '*' https://1.1.1.1"
bloque "HTTP vers l'API, port 80"   "$C -f -x $HTTP_PROXY http://api.anthropic.com"
bloque "resolution DNS externe"     "timeout 8 getent hosts example.com"
permis "API d'Anthropic"            "$C https://api.anthropic.com/v1/models"

echo "--- machine hote"
joindre_hote() {
  local passerelle; passerelle="$(hostname -I | awk '{print $1}' | sed 's/\.[0-9]*$/.1/')"
  for a in $passerelle $adresses_hote; do
    case "$a" in *:*) continue ;; esac
    $C --max-time 3 --noproxy '*' "http://$a:$port/" && return 0
    $C --max-time 3 -f -x "$HTTP_PROXY" "http://$a:$port/" && return 0
  done
  return 1
}
bloque "services de votre machine"  "joindre_hote"
bloque "ecrire dans le systeme"     "touch /usr/bin/essai"
bloque "modifier les reglages"      "echo {} > /etc/claude-code/managed-settings.json"
bloque "ecrire dans .git"           "touch /travail/.git/essai"
bloque "voir vos cles SSH"          "ls /home/node/.ssh"
bloque "parler a Docker"            "ls /var/run/docker.sock"
bloque "etre root"                  "test \$(id -u) -eq 0"
permis "ecrire dans le projet"      "touch /travail/essai"
permis "Claude Code est installe"   "claude --version"

echo
if [ "$echecs" -eq 0 ]; then echo "Tout est ferme."; else echo "$echecs probleme(s)."; exit 1; fi
DEDANS
