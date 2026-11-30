# diagnostic-ia

Est-ce que ChatGPT, Perplexity ou Claude peuvent lire votre site, et qu'est-ce qu'ils disent de votre entreprise ? Le skill répond aux deux questions en quelques minutes. Il fait douze contrôles sur le site, chacun avec sa preuve : une ligne du robots.txt, un statut HTTP, un extrait du code. Il rend un rapport d'une page avec les trois points à traiter en premier.

Pas de score sur 100 : un chiffre unique masque ce qui compte et ne se vérifie pas. Chaque contrôle est noté OK, à corriger ou à voir.

La première version couvre les **sites en français** et les **entreprises françaises** (mentions légales, SIREN).

## Installation

Dans Claude Code :

```
/plugin marketplace add doingenia/skills
/plugin install doingenia-geo@doingenia-skills
```

Ou, avec tout outil compatible avec les Agent Skills :

```
npx skills add doingenia/skills
```

Aucune clé d'API ni compte n'est nécessaire. Le script de contrôle n'utilise que Python 3 et sa bibliothèque standard. Il lui faut un accès au réseau : sans lui, le skill fait les contrôles à la main avec la lecture de pages de l'outil, et le dit dans le rapport.

Dans Claude.ai ou l'application Claude : téléchargez [diagnostic-ia.zip](https://github.com/doingenia/skills/releases/download/diagnostic-ia-v0.1.0/diagnostic-ia.zip), puis importez-le dans Réglages, section Skills, avec l'exécution de code activée (Réglages, Capacités). Le bac à sable de Claude.ai bloque en général l'accès au site : le skill fait alors les contrôles à la main et le dit dans le rapport. Le test du pare-feu n'y est pas fait.

Testé avec Claude Code, dans Claude.ai et avec Mistral Vibe. Dans Vibe, copiez le dossier du skill dans `~/.vibe/skills/` (voir le [README du dépôt](../../../../README.md#installation)).

## Utilisation

Donnez l'adresse du site :

```
Diagnostic IA de maisonverdier-exemple.fr
```

Ou, dans Claude Code, lancez-le comme une commande (tapez `/diagnostic` et laissez l'autocomplétion faire le reste) :

```
/doingenia-geo:diagnostic-ia maisonverdier-exemple.fr questions : cabinet de conseil RH à Lyon ; audit social PME
```

Lancé sans argument, il affiche son aide. Pour l'afficher à tout moment : `diagnostic-ia aide`.

## Options

À écrire en langage courant dans votre demande.

| Ce que vous écrivez | Effet |
|---|---|
| `entreprise : …` | Impose le nom de marque au lieu de le lire sur le site. |
| `questions : …` | Vos questions métier, séparées par des points-virgules. Sinon le skill en propose cinq. |
| `réponses IA : …` | Collez ce qu'une IA répond à ces questions, avec son nom. Chaque erreur est relevée. |
| `en fichier` ou `en Markdown` | Le rapport est écrit dans `<domaine>.diagnostic-ia.md`. |

## Les douze contrôles

**Accès des robots IA**

1. Les robots de recherche des IA (OAI-SearchBot, Claude-SearchBot, PerplexityBot, Googlebot, Bingbot, Applebot…) ne sont bloqués ni par robots.txt ni par le pare-feu.
2. Les robots d'entraînement (GPTBot, ClaudeBot, Google-Extended…) : les bloquer est un choix, le rapport dit ce qu'il implique.
3. Le texte et les chiffres clés sont dans le HTML que le serveur envoie, sans JavaScript.
4. Les pages clés sont indexables : pas de `noindex`, canonique correcte.
5. Le sitemap existe et est déclaré dans robots.txt.

**Identité de l'entreprise**

6. Les données structurées d'organisation (JSON-LD) donnent au moins le nom et l'adresse du site.
7. Les mentions légales donnent la raison sociale, la forme juridique et le SIREN.
8. La page de présentation dit qui, quoi, où, avec au moins un fait vérifiable.

**Contenu citable**

9. Les articles portent un auteur et une date visibles.
10. Au moins une page répond à une question métier dès ses premières lignes.
11. Au moins une page contient un fait propre à l'entreprise : un chiffre, un cas, un exemple.
12. Le fichier `llms.txt` est présent ou absent. Ce contrôle est facultatif : aucun moteur majeur n'a confirmé s'en servir.

Les contrôles 1 à 6 et 12 sont faits par un script ([scripts/controle_site.py](scripts/controle_site.py)), qui lit le site comme un robot, sans JavaScript ni session connectée. Les contrôles 7 à 11 demandent de lire le texte : le modèle s'en charge.

## Ce que vous obtenez

1. **Une synthèse** : les trois points les plus graves, chacun avec son action. L'accès bloqué passe avant l'identité floue, qui passe avant le contenu.
2. **Le tableau des contrôles** : résultat, preuve, action concrète.
3. **Ce que les IA disent** : si vous avez collé des réponses, chaque erreur sur l'entreprise est relevée face à ce que dit le site, avec la source que l'IA cite, et le skill note si l'entreprise est citée sur les questions métier, et qui l'est à sa place. Sinon, cinq questions prêtes à poser à deux assistants.
4. **Pour aller plus loin** : le skill Do Ingenia qui répond à chaque problème relevé.
5. **Les limites** du diagnostic.

## Ce que le skill ne fait pas

- **Il n'interroge pas les IA.** Il ne peut pas questionner ChatGPT ou Perplexity lui-même, et n'écrit jamais une réponse « que donnerait » une IA. C'est vous qui collez leurs réponses.
- **Il ne modifie rien.** Aucun fichier du site, aucune fiche, aucun formulaire.
- **Il ne promet rien.** Aucun contrôle ne garantit d'être cité par une IA.
- **Il ne donne pas de score** ni de chiffre de marché.
- **Il ne remplace pas un suivi.** Les réponses des IA changent d'un jour et d'un utilisateur à l'autre : le diagnostic est une photo.

## Origine

Les contrôles techniques s'inspirent de [geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude) (licence MIT). Aucun code n'en est repris. La méthode diffère sur trois points : pas de score global, une preuve pour chaque constat, et une séparation entre robots de recherche et robots d'entraînement.

## Versions

Voir [CHANGELOG.md](CHANGELOG.md).

---

Méthode [Do Ingenia](https://doingenia.com), issue de notre travail avec des entreprises. Textes sous licence [CC BY 4.0](../../../../LICENSE), script sous licence [MIT](../../../../LICENSE-CODE).
