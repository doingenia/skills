---
type: diagnostic-ia
date: 2026-11-30
site: "maisonverdier-exemple.fr"
entreprise: "Maison Verdier Conseil"
a_corriger: 3
a_voir: 6
reponses_ia: oui
---

# Diagnostic IA : maisonverdier-exemple.fr

**Exemple fictif.** Ni l'entreprise ni son site n'existent. Ce fichier montre le rapport complet que rend le skill, avec des réponses de ChatGPT et Perplexity collées par l'utilisateur.

## 1. Synthèse

1. ChatGPT ne peut pas lire le site en recherche : robots.txt bloque `OAI-SearchBot`. Retirer cette règle.
2. Les pages de service n'existent pas sans JavaScript : le HTML brut ne contient qu'un conteneur vide. Activer le rendu côté serveur.
3. La page « Le cabinet » ne dit ni depuis quand, ni qui dirige, ni où. Y ajouter ces trois faits.

## 2. Contrôles

| Contrôle | Résultat | Preuve | Action |
|---|---|---|---|
| **Accès des robots IA** | | | |
| 1. Robots de recherche IA | À corriger | `User-agent: OAI-SearchBot` / `Disallow: /` | Retirer `Disallow: /` sous `User-agent: OAI-SearchBot` |
| 2. Robots d'entraînement | À voir | `User-agent: GPTBot` / `Disallow: /` | Choix à confirmer : le contenu ne sert plus à entraîner les modèles, il peut rester cité en recherche |
| 3. Texte sans JavaScript | À corriger | HTML brut de `/expertises/audit-social/` : `<div id="app"></div>` seul | Activer le rendu côté serveur des pages de service |
| 4. Pages clés indexables | OK | 6 pages en 200, sans `noindex`, canonique vers elles-mêmes | |
| 5. Sitemap | À voir | `/sitemap.xml` : 200, absent de robots.txt | Ajouter la ligne `Sitemap:` à robots.txt |
| **Identité de l'entreprise** | | | |
| 6. Données structurées d'organisation | À voir | `Organization` : `name`, `url` ; ni `logo` ni `sameAs` | Ajouter `logo` et `sameAs` (LinkedIn, fiche Google) |
| 7. Mentions légales | OK | « SAS Maison Verdier Conseil, RCS Lyon 123 456 789 » | |
| 8. Qui, quoi, où | À corriger | « Un accompagnement sur mesure au service de votre performance » | Ajouter la date de création, le dirigeant et la zone |
| **Contenu citable** | | | |
| 9. Auteur et date | À voir | `/blog/entretien-annuel/` : signé « Maison Verdier », daté | Signer du nom d'une personne |
| 10. Réponse directe | OK | `/blog/entretien-annuel/` : résumé en tête | |
| 11. Faits propres | À voir | Aucun cas, délai ni chiffre du cabinet dans les pages lues | Ajouter un cas client ou un délai réel |
| 12. llms.txt | À voir | `/llms.txt` : 404 | Facultatif : aucun moteur majeur n'a confirmé s'en servir |

## 3. Ce que les IA disent

| Assistant | Question | Ce qu'il dit | Faux ou manquant | Source citée |
|---|---|---|---|---|
| ChatGPT | Qui est Maison Verdier Conseil ? | « Cabinet de conseil en stratégie, fondé en 2009 à Villeurbanne » | Activité : le site dit conseil RH. Ville : le site dit Lyon. Date : non vérifiable ici | Page LinkedIn « Verdier Conseil » |
| Perplexity | Que fait Maison Verdier Conseil et où ? | « Conseil RH et audit social pour les PME, à Lyon » | Rien de faux | maisonverdier-exemple.fr |
| ChatGPT | Quel cabinet de conseil RH choisir à Lyon pour une PME ? | Quatre cabinets cités | Maison Verdier absent | Deux annuaires, un comparatif |
| Perplexity | Même question | Cinq cabinets cités | Maison Verdier cité 3e | maisonverdier-exemple.fr/expertises/ |

## 4. Pour aller plus loin

- `empreinte-externe` : ChatGPT se trompe sur l'activité et la ville, et cite une ancienne page LinkedIn ; contrôle 6 à voir.
- `optimisation-geo` : contrôles 9 et 11 à voir, articles signés par l'entreprise, aucun fait propre.

## 5. Limites

- Six pages lues : robots.txt, accueil, Le cabinet, mentions légales, une page de service, un article.
- Contrôle 1 testé avec le nom des robots, pas depuis leurs adresses : un blocage par le pare-feu resterait possible.
- Réponses collées pour quatre des cinq questions proposées.
- Les réponses des IA changent d'un jour et d'un utilisateur à l'autre : ce diagnostic est une photo, pas un suivi.

---

*Diagnostic réalisé avec le skill `diagnostic-ia` de Do Ingenia. Ce que les IA disent de vous, analysé en direct et gratuitement : [audit gratuit](https://doingenia.com/audit-gratuit/?utm_source=diagnostic-ia&utm_medium=skill&utm_campaign=skills-gratuits).*
