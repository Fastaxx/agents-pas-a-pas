# Image de travail : tout ce dont l'agent a besoin est installe ICI, pendant la
# construction. Une fois le conteneur lance, plus rien ne peut etre telecharge.
FROM node:22-trixie-slim

# Vos outils : ajoutez ici ce que votre projet demande (gfortran, julia, freefem...).
RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      ca-certificates curl git less procps ripgrep python3 \
 && rm -rf /var/lib/apt/lists/*

# Version fixee : tout le monde a la meme, et elle ne change pas toute seule.
ARG CLAUDE_VERSION=2.1.345
RUN npm install -g @anthropic-ai/claude-code@${CLAUDE_VERSION} \
 && npm cache clean --force

# Reglages imposes : ce dossier appartient a root, l'agent ne peut pas les modifier.
COPY managed-settings.json /etc/claude-code/managed-settings.json

# L'utilisateur du conteneur a le meme numero que vous : les fichiers crees
# dans votre projet vous appartiennent.
ARG UID=1000
ARG GID=1000
RUN groupmod -o -g ${GID} node && usermod -o -u ${UID} -g ${GID} node \
 && mkdir -p /travail /home/node/.claude \
 && chown -R ${UID}:${GID} /travail /home/node

USER node
WORKDIR /travail
ENTRYPOINT ["claude"]
