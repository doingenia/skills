# relecture-anti-ia

Votre texte sonne comme s'il sortait de ChatGPT ? Le skill le relit et retire les tics d'écriture qui trahissent une IA, sans inventer de faits et sans perdre le mot-clé visé.

Là où il manque de la matière (un cas vécu, une nuance, une position), il ne comble pas le vide : il vous dit quelle question vous poser.

## Ce que vous obtenez

1. **Un diagnostic** : chaque problème relevé, avec l'extrait et la correction. Par exemple, sur une phrase fictive :

   | Extrait | Problème | Correction |
   |---|---|---|
   | « Dans un monde de plus en plus connecté, la cybersécurité est devenue un enjeu majeur. » | Ouverture de décor : supprimée, le texte ne perd rien | Ouvrir sur un cas concret, ou `[À COMPLÉTER]` |
   | « Ce n'est pas un coût, c'est un investissement. » | Fausse opposition : personne ne disait le contraire | Affirmer directement l'idée |

2. **Une version corrigée**, prête à copier. Votre original n'est jamais modifié.
3. **La matière à fournir** : ce que votre texte apporte qu'une IA ne pourrait pas écrire seule, et les questions à vous poser pour combler les manques.

## Installation et utilisation

**Dans Claude Code** :

```
/plugin marketplace add doingenia/skills
/plugin install doingenia-ecriture@doingenia-skills
```

Puis collez votre texte ou donnez un fichier :

```
Relis @article.md avec relecture-anti-ia
```

**Dans Mistral Vibe ou un autre outil** : voir le [README du dépôt](../../../../README.md#installation).

Aucun compte ni clé d'API n'est nécessaire. Lancé sans texte, le skill affiche son aide.

## Ce que le skill ne fait pas

- **Il n'invente rien** : ni cas client, ni chiffre, ni anecdote.
- **Il ne touche pas aux citations.**
- **Il ne réécrit pas votre voix** : votre vocabulaire et votre registre restent les vôtres.
- **Il ne rend pas un texte vide intéressant.** Si le fond manque, il vous le dit.

## Avec humaniser

Pour aller plus loin sur la prose, lancez d'abord relecture-anti-ia en `diagnostic seul`, corrigez votre texte, puis passez-le à [humaniser](../humaniser/README.md).

## Pour les techniciens

<details>
<summary>Les 18 règles, les options et l'enchaînement avec humaniser</summary>

**Les 18 règles**, en sept familles (détail dans [SKILL.md](SKILL.md)) :

- **Ouverture** : les phrases qui posent un décor général au lieu d'entrer dans le sujet.
- **Typographie** : le tiret cadratin (—) en incise, rare en français écrit à la main.
- **Rythme et structure** : la symétrie mécanique, les phrases toutes de même longueur, les formules ternaires, les énumérations décoratives.
- **Transitions** : les liaisons passe-partout et les textes trop lisses.
- **Répétitions et tournures** : la formule martelée, la fausse opposition (« ce n'est pas X, c'est Y »).
- **Clôtures** : la punchline à chaque fin de section, la conclusion qui résume.
- **Incarnation et position** : l'absence de prise de position ou de nuance, les cas listés au lieu d'être racontés, la présentation d'entreprise en encart, les affirmations sans preuve.

**Options**, à écrire en langage courant dans la demande :

| Ce que vous écrivez | Effet |
|---|---|
| `diagnostic seul` | Le tableau des problèmes et la matière à fournir, sans réécriture. À utiliser avant `humaniser`. |
| `en fichier` ou `en Markdown` | La sortie est écrite dans un fichier `.md`. Automatique quand vous fournissez un fichier. |
| `mot-clé : …` | Le mot-clé principal à protéger. Sinon, il est déduit du titre. |
| `c'est une page de service`, `c'est un post LinkedIn`… | Le type de texte. Sinon, il est déduit. |
| `pour des dirigeants de PME`… | Le public visé (facultatif). |

Dans Claude Code, le skill se lance aussi comme une commande : `/doingenia-ecriture:relecture-anti-ia @article.md diagnostic seul, mot-clé : traduction assermentée`. L'aide s'affiche à tout moment avec `relecture-anti-ia aide`.

**Sortie.** Avec un fichier, elle est écrite dans `<nom-du-fichier>.relecture.md`, à côté de l'original.

**Avec humaniser, pourquoi le diagnostic seul.** La version corrigée du mode complet est déjà une réécriture, et humaniser en ferait une seconde, dont l'effet sur la voix n'est pas mesuré. Dans l'autre ordre, la relecture modifierait la structure qu'humaniser a laissée intacte.

**Installation par Agent Skills** : `npx skills add doingenia/skills`.

</details>

## Versions

Voir [CHANGELOG.md](CHANGELOG.md).

---

Méthode [Do Ingenia](https://doingenia.com), issue de la relecture des contenus produits pour nos clients. Licence [CC BY 4.0](../../../../LICENSE).
