# diagnostic-ia

Est-ce que ChatGPT, Perplexity ou Claude peuvent lire votre site ? Et que disent-ils de votre entreprise ?

Donnez l'adresse de votre site : en quelques minutes, le skill vous rend un rapport d'une page avec les trois points à traiter en premier. Chaque constat est prouvé, et noté OK, à corriger ou à voir. Il n'y a pas de score sur 100 : un chiffre unique ne dit pas quoi faire.

Pour les sites en français et les entreprises françaises.

## Ce que le skill vérifie

**Les IA peuvent-elles lire votre site ?** Rien ne bloque leurs robots, le texte s'affiche sans JavaScript, les pages importantes sont visibles des moteurs.

**Savent-elles qui vous êtes ?** Votre nom, votre activité, votre zone et vos mentions légales sont clairs et faciles à retrouver.

**Ont-elles une raison de vous citer ?** Vos articles sont signés et datés, répondent vite à une question, et contiennent des faits que vous seul pouvez donner.

## Ce que vous obtenez

Un extrait de rapport, pour un site fictif :

> 1. ChatGPT ne peut pas lire le site en recherche : le fichier robots.txt bloque son robot de recherche. Retirer cette règle.
> 2. Les pages de service n'existent pas sans JavaScript : le code envoyé par le serveur ne contient qu'un conteneur vide. Activer le rendu côté serveur.
> 3. La page « Le cabinet » ne dit ni depuis quand, ni qui dirige, ni où. Y ajouter ces trois faits.

Suivent le détail des douze contrôles, avec leur preuve, et le skill Do Ingenia à utiliser pour chaque problème. Voir [le rapport complet de cet exemple](exemple/maisonverdier-exemple.fr.diagnostic-ia.md).

Si vous collez ce que ChatGPT ou Perplexity répondent sur votre entreprise, le skill relève chaque erreur et la source qui l'a causée. Sinon, il vous donne cinq questions à leur poser.

## Installation et utilisation

**Dans Claude.ai** : téléchargez [diagnostic-ia.zip](https://github.com/doingenia/skills/releases/download/diagnostic-ia-v0.1.2/diagnostic-ia.zip), importez-le dans Paramètres, section Skills (l'exécution de code doit être activée), puis écrivez dans une conversation :

```
Diagnostic IA de votre-site.fr
```

**Dans Claude Code** :

```
/plugin marketplace add doingenia/skills
/plugin install doingenia-geo@doingenia-skills
```

**Dans Mistral Vibe** : voir le [README du dépôt](../../../../README.md#installation).

Aucun compte ni clé d'API n'est nécessaire. Lancé sans adresse, le skill affiche son aide.

## Ce que le skill ne fait pas

- **Il n'interroge pas les IA à votre place**, et n'invente jamais leurs réponses.
- **Il ne modifie rien** sur votre site.
- **Il ne promet pas** que vous serez cité.
- **Il ne remplace pas un suivi** : les réponses des IA changent d'un jour à l'autre, le diagnostic est une photo.

## Pour les techniciens

<details>
<summary>Les douze contrôles, les options et les environnements testés</summary>

**Contrôles.** 1. Robots de recherche IA (OAI-SearchBot, Claude-SearchBot, PerplexityBot, Googlebot, Bingbot, Applebot…) non bloqués par robots.txt ni par le pare-feu. 2. Robots d'entraînement (GPTBot, ClaudeBot, Google-Extended…) : les bloquer est un choix, au plus « à voir ». 3. Texte et chiffres clés présents dans le HTML brut. 4. Pas de `noindex` sur les pages clés, canonique correcte. 5. Sitemap présent et déclaré. 6. JSON-LD d'organisation. 7. Mentions légales (raison sociale, forme, SIREN). 8. Page de présentation : qui, quoi, où, un fait vérifiable. 9. Auteur et date visibles. 10. Réponse directe en tête de page. 11. Faits propres à l'entreprise. 12. `llms.txt`, facultatif.

Les contrôles 1 à 6 et 12 passent par un script Python sans dépendance ([scripts/controle_site.py](scripts/controle_site.py)). Les autres demandent de lire le texte.

**Options**, à écrire dans la demande : `entreprise : …`, `questions : …` (séparées par des points-virgules), `réponses IA : …`, `en fichier`.

**Testé** avec Claude Code, Claude.ai et Mistral Vibe. Dans Claude.ai, le script n'a en général pas accès au réseau : le skill fait les contrôles à la main, sans le test du pare-feu, et le dit dans le rapport.

</details>

## Origine

Les contrôles techniques s'inspirent de [geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude) (licence MIT), sans en reprendre le code. Versions : [CHANGELOG.md](CHANGELOG.md).

---

Méthode [Do Ingenia](https://doingenia.com), issue de notre travail avec des entreprises. Textes sous licence [CC BY 4.0](../../../../LICENSE), script sous licence [MIT](../../../../LICENSE-CODE).
