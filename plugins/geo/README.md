# doingenia-geo

Est-ce que ChatGPT, Perplexity ou Claude peuvent lire votre site, et que disent-ils de votre entreprise ? Ce plugin pour Claude répond à ces deux questions, puis vous aide à corriger ce qui bloque.

Il réunit trois skills de Do Ingenia, pour les sites en français et les entreprises françaises.

> **In English.** Three Claude skills by Do Ingenia, a French SEO and GEO consultancy: check whether AI answer engines can read a website (twelve checks, each with its evidence, no made-up score), compare what third-party sources say about a company with its own site, and make articles easier for AI engines to cite without rewriting them. The skills work in French, for French websites and companies. They read public web pages only, send nothing to Do Ingenia and collect no data.

## Les trois skills

| Skill | Ce qu'il fait | Mode d'emploi |
|---|---|---|
| `diagnostic-ia` | Vérifie en douze contrôles si les IA peuvent lire votre site et savoir qui vous êtes. Chaque constat est prouvé et noté OK, à corriger ou à voir, sans score inventé. Rend un rapport d'une page avec les trois points à traiter en premier. **C'est par lui qu'il faut commencer.** | [README](skills/diagnostic-ia/README.md) |
| `empreinte-externe` | Relève ce que le registre de l'État, Pappers, LinkedIn, Wikidata et la fiche Google disent de votre entreprise, le compare à votre site et liste les fiches à corriger. | [README](skills/empreinte-externe/README.md) |
| `optimisation-geo` | Ajoute à un article, en surligné, le résumé, le tableau ou la FAQ qui lui manquent pour être cité par les IA, sans réécrire aucune phrase de l'auteur. Un script vérifie le résultat mot pour mot. | [README](skills/optimisation-geo/README.md) |

## Trois exemples pour commencer

Écrivez simplement, dans une conversation avec Claude :

```
Diagnostic IA de votre-site.fr
```

Vous obtenez un rapport d'une page : les trois points les plus graves, le tableau des douze contrôles avec leur preuve, et cinq questions à poser à ChatGPT ou Perplexity pour voir ce qu'ils disent de vous. [Exemple de rapport complet, pour un site fictif](skills/diagnostic-ia/exemple/maisonverdier-exemple.fr.diagnostic-ia.md).

```
Relève l'empreinte externe de Votre Entreprise, votre-site.fr
```

Vous obtenez, côte à côte, ce que disent votre site, le registre, Pappers, LinkedIn, Wikidata et Google, puis la liste des écarts, du plus grave au plus mineur.

```
Rends citable par les IA cet article : https://votre-site.fr/blog/votre-article
```

Vous obtenez votre article avec les ajouts surlignés, des propositions de titre, et les passages trop vagues signalés.

Chaque skill accepte aussi « aide » pour afficher ses options, et « en fichier » pour écrire son rapport dans un fichier Markdown.

## Ce que le plugin ne fait pas

- **Il n'interroge aucune IA.** Il ne demande rien à ChatGPT, Perplexity ou Gemini, et n'invente jamais leurs réponses. Si vous collez ce qu'une IA a répondu, il l'analyse. Sinon, il vous donne les questions à lui poser.
- **Il ne modifie rien** : ni votre site, ni vos fiches, ni aucun formulaire. Il relève et propose, vous décidez.
- **Il ne promet rien** : aucun contrôle ne garantit d'être cité par une IA, et le plugin ne chiffre aucun gain de trafic.
- **Il ne remplace pas un suivi** : les réponses des IA changent d'un jour à l'autre. Un diagnostic est une photo.

## Vos données

Le plugin ne collecte aucune donnée, ne garde rien d'une utilisation à l'autre et n'envoie rien à Do Ingenia. Il n'a ni compte, ni clé d'API, ni mesure d'audience. Il ne transmet aux sites et services publics que les requêtes décrites ci-dessous, pour les lire. Le détail est dans notre [politique de confidentialité des skills](https://doingenia.com/nos-outils/skills/confidentialite/).

Ce qu'il lit :

- **les pages publiques du site analysé**, comme le ferait un visiteur anonyme, sans cookie de connexion. Six pages au plus pour le diagnostic ;
- **pour `empreinte-externe`, des sources publiques** sur l'entreprise : l'annuaire des entreprises de l'État (`recherche-entreprises.api.gouv.fr`), Pappers ou, à défaut, societe.com, Wikidata, Wikipedia, les pages publiques LinkedIn et la recherche web de Claude. Le nom de l'entreprise et son SIREN servent à ces recherches ;
- **pour `optimisation-geo`, l'article** à l'adresse donnée, et la recherche web de Claude sur le sujet de l'article pour trouver des questions réelles, jamais sur des passages de l'article. Un brouillon n'est envoyé à aucun service ;
- **ce que vous écrivez ou collez** dans la conversation : une adresse, un article, des réponses d'IA.

Ce qu'il écrit, dans votre dossier de travail seulement : le rapport en Markdown si vous le demandez (« en fichier ») ; pour `optimisation-geo`, toujours, une copie de l'article d'origine et l'article avec ses ajouts, pour le contrôle mot pour mot. Aucun fichier existant n'est écrasé.

Deux points à connaître :

- pour vérifier que votre pare-feu ne bloque pas les IA, le script de `diagnostic-ia` relit l'accueil du site en se présentant sous le nom de trois robots de recherche IA (OAI-SearchBot, PerplexityBot, Claude-User). Ses autres requêtes se présentent comme `diagnostic-ia`, avec l'adresse de la page des skills de Do Ingenia : le site analysé peut les voir dans ses journaux ;
- les rapports de `diagnostic-ia` et d'`empreinte-externe` se terminent par un lien vers l'audit gratuit de Do Ingenia. Ce lien porte des paramètres de suivi (`utm_source`, `utm_medium`, `utm_campaign`) qui indiquent seulement quel skill l'a produit, rien sur vous ni sur le site analysé. Rien n'est envoyé tant que vous ne cliquez pas.

## Installation

**Dans Claude Code** :

```
/plugin marketplace add doingenia/skills
/plugin install doingenia-geo@doingenia-skills
```

**Dans Claude.ai** : chaque skill s'importe seul, sous forme de zip, dans Paramètres, section Skills, avec l'exécution de code activée. Voir le README de chaque skill.

Python 3 suffit pour les scripts, sans aucune bibliothèque à installer.

## Aide et contact

- **Une question, un bug, un retour d'usage** : ouvrez une [issue sur GitHub](https://github.com/doingenia/skills/issues).
- **Par e-mail**, y compris pour signaler un problème de sécurité : [info@doingenia.com](mailto:info@doingenia.com).

## Pour les techniciens

<details>
<summary>Scripts, environnements testés et versions</summary>

**Scripts**, en Python 3, bibliothèque standard seulement, rangés dans le dossier de chaque skill et appelés par `${CLAUDE_PLUGIN_ROOT}` :

- `skills/diagnostic-ia/scripts/controle_site.py` : contrôles 1 à 6 et 12 du diagnostic (robots.txt, pare-feu, HTML sans JavaScript, noindex et canonique, sitemap, JSON-LD d'organisation, llms.txt). Requêtes HTTP GET vers le site analysé seulement.
- `skills/optimisation-geo/scripts/lire_article.py` : convertit une page d'article en Markdown, sans reformulation. Une requête HTTP GET vers l'article.
- `skills/optimisation-geo/scripts/controle_ajouts.py` : compare l'article d'origine et le résultat, hors ligne.

Aucun hook, aucun serveur MCP, aucune dépendance à installer.

**Testé** dans Claude Code, Claude.ai et Mistral Vibe. Dans Claude.ai, les scripts n'ont en général pas accès au réseau : les skills font alors les contrôles à la main et le disent dans le rapport.

**Versions** : voir le `CHANGELOG.md` de chaque skill.

</details>

## Licence

Textes des skills (`SKILL.md` et documentation) sous licence [CC BY 4.0](LICENSE), scripts sous licence [MIT](LICENSE). Méthode [Do Ingenia](https://doingenia.com), issue de notre travail avec des entreprises.
