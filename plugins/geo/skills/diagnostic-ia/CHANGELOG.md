# diagnostic-ia : journal des versions

## 0.1.3

- Dans le plugin Claude Code, le script est appelé par `${CLAUDE_PLUGIN_ROOT}/skills/diagnostic-ia/scripts/`. Ailleurs (Claude.ai, Mistral Vibe), il reste pris dans le dossier `scripts/` à côté du `SKILL.md`.
- Retrait d'un fichier Python compilé (`__pycache__`) publié par erreur.

## 0.1.2

- Le lien du pied de rapport précise aussi le support et la campagne (`utm_medium=skill`, `utm_campaign=skills-gratuits`), pour que Google Analytics et Matomo rangent ces visites correctement.
- Exemple de rapport complet, pour un site fictif : `exemple/maisonverdier-exemple.fr.diagnostic-ia.md`. L'extrait du README reprend la même synthèse.

## 0.1.1

- Le pied de rapport renvoie vers l'audit gratuit de Do Ingenia, avec un lien qui indique sa provenance (`utm_source=diagnostic-ia`).
- README simplifié pour un lecteur non technicien.

## 0.1.0

- Première version : diagnostic de la visibilité d'un site français dans les moteurs de réponse IA, en douze contrôles notés OK, à corriger ou à voir, chacun avec sa preuve. Pas de score global.
- Script `controle_site.py` (contrôles 1 à 6 et 12) : robots.txt pour les robots de recherche et d'entraînement, blocage par le pare-feu ou le CDN, texte et compteurs animés lus sans JavaScript, noindex et canonique, sitemap, JSON-LD d'organisation, llms.txt.
- Robots d'entraînement et llms.txt : « à voir » au plus, jamais « à corriger ».
- Noindex : à corriger sur les pages clés, à voir sur les mentions légales, CGV et politique de confidentialité.
- Contrôles lus par le modèle : mentions légales, page de présentation, auteur et date, réponse directe, faits propres.
- Partie « Ce que les IA disent » à partir des réponses collées par l'utilisateur. Sinon, cinq questions à poser. Le skill ne répond jamais à la place d'une IA.
- Chaque erreur d'une IA sur l'entreprise est notée avec la source qu'elle cite, ou « non fournie ».
- Renvoi vers `empreinte-externe`, `optimisation-geo`, `humaniser` et `relecture-anti-ia` selon les problèmes relevés.
- Sortie dans la conversation, ou dans un fichier Markdown sur demande.
- Testé avec Claude Code, Claude.ai (contrôles à la main, le script n'ayant pas accès au réseau) et Mistral Vibe.
