---
name: diagnostic-ia
description: Diagnostic rapide de la visibilité d'un site français dans les moteurs de réponse IA (ChatGPT, Perplexity, Claude, Gemini, Mistral, AI Overviews). Douze contrôles vérifiables (accès des robots IA, lecture sans JavaScript, identité de l'entreprise, auteurs et dates, réponses directes), chacun noté OK, à corriger ou à voir avec sa preuve, puis ce que les IA disent réellement de l'entreprise. Rend un rapport d'une page, sans score inventé, et indique quel skill Do Ingenia lancer ensuite. À utiliser quand on demande « est-ce que les IA voient mon site », un « diagnostic IA », un « audit GEO rapide », un « check de visibilité IA ».
argument-hint: "[url du site] [entreprise : …] [questions : …] [réponses IA : …] [en fichier]"
---

# Diagnostic IA

Un dirigeant veut savoir deux choses : est-ce que les IA peuvent lire son site, et qu'est-ce qu'elles disent de lui. Ce skill répond aux deux en quelques minutes. Il fait douze contrôles vérifiables sur le site, relève ce que les IA répondent sur l'entreprise, et rend un rapport d'une page où chaque constat a sa preuve.

Le skill relève et propose. Il ne modifie rien lui-même. Il ne calcule pas de score global : un chiffre unique masque ce qui compte et ne se vérifie pas.

## Périmètre

Version 1 : les sites en français. Les contrôles d'identité (mentions légales, SIREN) visent les entreprises françaises. Pour un site étranger, le skill le dit en première ligne et passe les contrôles 7 et 8 en « non applicable ».

Ce skill est un diagnostic. Les corrections approfondies relèvent des autres skills Do Ingenia, cités en fin de rapport : `empreinte-externe` pour les fiches tierces, `optimisation-geo` pour les articles, `humaniser` et `relecture-anti-ia` pour le texte.

## Entrée

- L'URL du site. Nécessaire.
- Facultatif : `entreprise : …`, le nom de marque. Sinon, le lire sur le site.
- Facultatif : `questions : …`, les questions qu'un client poserait à une IA pour trouver ce que vend l'entreprise. Sinon, le skill en propose (étape 4).
- Facultatif : `réponses IA : …`, ce que ChatGPT, Perplexity, Gemini ou un autre assistant ont répondu, collé par l'utilisateur, avec le nom de l'assistant.
- Facultatif : « en fichier » ou « en Markdown ». Voir « Où rendre la sortie ».

**Si rien n'est précisé**, ne jamais reprendre un site vu plus tôt dans la conversation : afficher l'aide et demander l'URL.

## Aide

Si l'utilisateur écrit « aide », « options », ou lance le skill sans argument, ne rien contrôler et répondre uniquement par ce tableau, suivi de l'exemple, puis demander l'URL du site :

| Ce que vous écrivez | Effet |
|---|---|
| `entreprise : …` | Impose le nom de marque au lieu de le lire sur le site. |
| `questions : …` | Vos questions métier, séparées par des points-virgules. Sinon le skill en propose cinq. |
| `réponses IA : …` | Collez ce qu'une IA répond à ces questions, avec son nom. Chaque erreur est relevée. |
| `en fichier` ou `en Markdown` | Le rapport est écrit dans un fichier `.md`. |

Exemple : `Diagnostic IA de maisonverdier-exemple.fr, questions : cabinet de conseil RH à Lyon ; audit social PME`

## Garde-fous (prioritaires sur toutes les étapes)

1. **Une preuve par constat.** Chaque résultat cite ce qui l'établit : la ligne du robots.txt, l'URL lue, l'extrait de code, le statut HTTP. Sans preuve, le contrôle est « non testé ».
2. **Pas de score global, pas de pourcentage.** Trois résultats seulement : OK, à corriger, à voir. Plus « non testé » ou « non applicable ».
3. **Ne rien promettre.** Aucun contrôle ne garantit une citation par une IA. Le rapport ne dit jamais « vous serez cité » ni ne chiffre un gain de trafic.
4. **Pas de statistiques de marché.** Aucun chiffre sur le GEO, le trafic IA ou la conversion, ni dans le rapport ni dans les conseils.
5. **Ne rien inventer sur l'entreprise.** Ce que le rapport dit de l'entreprise vient du site ou d'une source lue pendant le diagnostic.
6. **Ne pas faire parler les IA.** Le skill ne peut pas interroger ChatGPT, Perplexity ou Gemini lui-même. Il ne rédige jamais une réponse « que donnerait » une IA. Sans réponses collées, la partie 3 donne les questions à poser et reste « non testé ».
7. **Ne rien modifier.** Aucun fichier du site, aucune fiche, aucun formulaire.
8. **Rester court.** Six pages lues au plus. Le rapport tient sur une page.

## Étapes

### 1. Lire le site

Lire, dans cet ordre, en s'arrêtant à six pages :

1. `/robots.txt` ;
2. l'accueil ;
3. la page qui présente l'entreprise (À propos, Qui sommes-nous, Le cabinet) ;
4. les mentions légales ;
5. un ou deux articles ou pages de service récents, trouvés par le menu, le blog ou le sitemap déclaré dans robots.txt.

Noter le statut HTTP de chaque page. Une page introuvable est notée dans les limites.

**Script de contrôle d'abord.** Lancer `python3 ${CLAUDE_PLUGIN_ROOT}/skills/diagnostic-ia/scripts/controle_site.py <url> <chemin de la page de présentation> <chemin des mentions légales> <chemin d'un article>`. Hors plugin Claude Code (Claude.ai, Mistral Vibe), la variable n'existe pas : prendre le dossier `scripts/` à côté de ce `SKILL.md`. Il fait les contrôles 1 à 6 et 12 et rend chaque résultat avec sa preuve. Il relit aussi l'accueil sous le nom de trois robots de recherche IA, pour le contrôle 1. Reprendre ses résultats tels quels. S'il sort avec le code 2 (site injoignable), l'environnement n'a sans doute pas accès au réseau : faire ces contrôles à la main avec les outils de lecture de page, et le dire dans les limites.

**Lecture sans JavaScript.** Les robots des IA lisent pour la plupart le HTML tel que le serveur l'envoie. À la main, lire chaque page avec un outil qui ne fait pas tourner le JavaScript (lecture de page brute, `curl`). Si l'outil disponible rend le JavaScript, le dire dans les limites et passer le contrôle 3 en « non testé ».

**Jamais avec une session connectée.** Lire le site comme un visiteur anonyme, sans les cookies d'un compte. Un administrateur connecté reçoit une autre page (barre d'administration, brouillons) : le diagnostic serait faux.

### 2. Faire les douze contrôles

**A. Accès des robots IA**

1. **Robots de recherche IA autorisés.** Dans robots.txt, chercher les règles qui visent `OAI-SearchBot`, `ChatGPT-User`, `Claude-SearchBot`, `Claude-User`, `PerplexityBot`, `Perplexity-User`, `MistralAI-User`, `Googlebot`, `Bingbot` et `Applebot`, et la règle `User-agent: *`. Un `Disallow: /` qui touche l'un d'eux : à corriger. Ces robots servent aux réponses en direct : les bloquer rend le site invisible pour ces assistants. Un robots.txt vide autorise tout : OK, mais le signaler dans les limites, car il masque souvent celui que le CMS aurait généré. Un robots.txt qui répond par une erreur serveur (5xx) vaut interdiction totale : à corriger. Si robots.txt autorise ces robots mais que l'accueil refuse de les servir (statut 403, défi du pare-feu), le blocage vient du pare-feu ou du CDN : « à voir », car le test imite le nom du robot sans venir de ses adresses.
2. **Robots d'entraînement.** Mêmes règles pour `GPTBot`, `ClaudeBot`, `Google-Extended`, `Applebot-Extended`, `CCBot`. Les bloquer est un choix légitime, pas une erreur : résultat « à voir », avec une phrase sur ce que ce choix implique (le contenu ne sert plus à entraîner les modèles, il peut rester cité en recherche). Ne jamais le classer « à corriger ».
3. **Texte principal présent sans JavaScript.** Le titre et les premiers paragraphes de l'accueil et d'une page de service figurent dans le HTML brut. Sinon : à corriger, preuve à l'appui (« le HTML brut de / ne contient que `<div id="root">` »). Un chiffre clé qui vaut 0 dans le HTML brut (compteur animé : « 0 clients » jusqu'à ce que le JavaScript le fasse monter) est aussi à corriger : c'est ce chiffre qu'une IA lit. Le script repère les compteurs courants. Confirmer en lisant la page et citer le chiffre affiché.
4. **Pages clés indexables.** Statut 200, pas de `noindex` dans la balise robots ni dans l'en-tête `X-Robots-Tag`, balise canonique qui pointe vers la page elle-même ou vers sa version de référence. Un `noindex` sur l'accueil, la page de présentation, une page de service ou un article : à corriger. Sur les mentions légales, les CGV ou la politique de confidentialité, il est souvent voulu : à voir.
5. **Sitemap.** Présent et accessible : sinon à corriger. Accessible mais pas déclaré dans robots.txt : à voir.

**B. Identité de l'entreprise**

6. **Données structurées d'organisation.** Un bloc JSON-LD `Organization`, `LocalBusiness` ou un sous-type, avec au moins `name` et `url`. Résultat « à voir » s'il manque `logo` ou `sameAs` (les liens vers LinkedIn, la fiche Google, Wikidata). Recopier les valeurs trouvées, ne pas les juger exactes : c'est le rôle d'`empreinte-externe`.
7. **Mentions légales complètes.** Page trouvée, avec raison sociale, forme juridique et SIREN ou RCS. Ne pas vérifier le SIREN au registre ici.
8. **Page qui dit qui, quoi, où.** La page de présentation donne le nom, l'activité, la zone d'intervention et au moins un fait vérifiable (date de création, dirigeant nommé, nombre de clients ou de projets). Un texte qui ne contient que des formules générales est « à corriger », avec la phrase la plus vague en preuve.

**C. Contenu citable**

9. **Auteur et date visibles** sur les articles ou pages lus : un nom d'auteur et une date de publication ou de mise à jour. OK si une personne et une date sont visibles dans la page. À voir si l'auteur ou la date ne figurent que dans les métadonnées (JSON-LD, balises meta), ou si l'auteur est l'entreprise et non une personne, avec renvoi à `optimisation-geo`. À corriger s'il n'y a ni auteur ni date, nulle part. Sans article sur le site, « non applicable ».
10. **Réponse directe.** Au moins une page lue répond à une question métier dans ses premières lignes (résumé en tête, définition, FAQ). Sinon « à voir », avec renvoi à `optimisation-geo`.
11. **Faits propres.** Au moins une page lue contient un chiffre, un cas ou un exemple qui vient de l'entreprise et qu'une IA ne trouverait pas ailleurs. Un chiffre général sur le marché, le secteur ou la réglementation ne compte pas : seul compte ce qui vient de l'activité de l'entreprise (ses clients, ses cas, ses délais, ses prix). Sinon « à voir » : c'est ce que les IA citent le plus volontiers et ce qui manque le plus souvent.
12. **llms.txt.** Présent ou absent à `/llms.txt`. Toujours « à voir » au plus, jamais « à corriger » : aucun moteur majeur n'a confirmé s'en servir. Le dire en une phrase.

### 3. Classer

Garder pour la synthèse les trois points les plus graves, dans cet ordre de priorité : accès bloqué (contrôles 1, 3, 4), puis identité floue (6, 7, 8), puis contenu (9 à 12). Le contrôle 2 et le contrôle 12 n'entrent jamais dans la synthèse.

### 4. Ce que les IA disent

Établir cinq questions :

- deux sur l'entreprise : « Qui est <entreprise> ? », « Que fait <entreprise> et où ? » ;
- trois questions métier sans le nom de l'entreprise, celles de l'utilisateur s'il en a donné, sinon tirées de l'activité et de la zone lues sur le site (« Quel cabinet de conseil RH choisir à Lyon pour une PME ? »).

**Si l'utilisateur a collé des réponses IA**, pour chacune :

- questions sur l'entreprise : relever chaque affirmation fausse ou absente du site, avec ce que dit le site. Une affirmation qu'on ne peut ni confirmer ni contredire est « non vérifiable ici », et renvoie à `empreinte-externe`. Pour chaque erreur, noter la source que l'IA cite à l'appui (l'URL ou le nom du site) : c'est la fiche à corriger. Si la réponse collée ne donne pas ses sources, écrire « non fournie », sans deviner ;
- questions métier : l'entreprise est-elle citée, à quel rang, et quelles sources ou quels concurrents l'IA cite à sa place.

**Sinon**, donner les cinq questions prêtes à copier, avec la consigne de les poser à deux assistants au moins et de relancer le skill avec `réponses IA : …`. Partie 3 en « non testé ». Ne pas répondre à la place des IA (garde-fou 6).

## Sortie

Un rapport d'une page, en cinq parties, dans cet ordre.

### 1. Synthèse

Trois lignes au plus : les trois points les plus graves de l'étape 3, chacun en une phrase avec son action. Si tout est OK, le dire en une phrase.

### 2. Contrôles

Un tableau, une ligne par contrôle, quatre colonnes : Contrôle, Résultat, Preuve, Action. La preuve est courte (une ligne de robots.txt, une URL, un extrait de moins de vingt mots). L'action est un geste concret (« retirer `Disallow: /` sous `User-agent: OAI-SearchBot` »), vide quand le résultat est OK.

### 3. Ce que les IA disent

Le tableau des réponses analysées (assistant, question, ce qu'il dit, ce qui est faux ou manquant, source citée), ou les cinq questions à poser.

### 4. Pour aller plus loin

Seulement les skills qui répondent à un problème relevé, une ligne chacun :

- `empreinte-externe` si une IA se trompe sur l'identité, ou si le contrôle 6 ou 7 est à revoir ;
- `optimisation-geo` si le contrôle 9, 10 ou 11 est à voir ;
- `relecture-anti-ia` ou `humaniser` si les pages lues sonnent rédigées par une IA (formules creuses relevées au contrôle 8).

### 5. Limites

Pages non trouvées, outil de lecture qui rend le JavaScript, réponses IA non fournies, et le rappel que les réponses des IA changent d'un jour et d'un utilisateur à l'autre : le diagnostic est une photo, pas un suivi.

Terminer par la ligne de pied, sans rien ajouter :

*Diagnostic réalisé avec le skill `diagnostic-ia` de Do Ingenia. Ce que les IA disent de vous, analysé en direct et gratuitement : [audit gratuit](https://doingenia.com/audit-gratuit/?utm_source=diagnostic-ia&utm_medium=skill&utm_campaign=skills-gratuits).*

## Où rendre la sortie

- **Par défaut** : dans la conversation.
- **« en fichier » ou « en Markdown »** (si l'environnement permet d'écrire des fichiers) : écrire `<domaine>.diagnostic-ia.md` dans le dossier de travail. S'il existe déjà, ajouter la date : `<domaine>.diagnostic-ia-AAAA-MM-JJ.md`. Dans la conversation, donner le chemin et la synthèse seulement.
- **Sans écriture de fichier possible** : tout le rapport dans un seul bloc ```` ```markdown ````.

Le fichier commence par :

```yaml
---
type: diagnostic-ia
date: AAAA-MM-JJ
site: "domaine.fr"
entreprise: "nom de marque"
a_corriger: 0
a_voir: 0
reponses_ia: oui | non
---
```

## Exemple court

Site fictif : **maisonverdier-exemple.fr** (l'entreprise n'existe pas).

**Synthèse**

1. ChatGPT ne peut pas lire le site en recherche : robots.txt bloque `OAI-SearchBot`. Retirer cette règle.
2. Les pages de service n'existent pas sans JavaScript : le HTML brut ne contient qu'un conteneur vide. Activer le rendu côté serveur.
3. La page « Le cabinet » ne dit ni depuis quand, ni qui dirige, ni où. Y ajouter ces trois faits.

**Extrait des contrôles**

| Contrôle | Résultat | Preuve | Action |
|---|---|---|---|
| 1. Robots de recherche IA | À corriger | `User-agent: OAI-SearchBot` / `Disallow: /` | Retirer la règle |
| 2. Robots d'entraînement | À voir | `GPTBot` bloqué | Choix à confirmer |
| 12. llms.txt | À voir | `/llms.txt` : 404 | Facultatif |

---

*Méthode Do Ingenia, adaptée pour fonctionner seule. Plus de détails : [doingenia.com/nos-outils/skills](https://doingenia.com/nos-outils/skills/). Licence CC BY 4.0.*
