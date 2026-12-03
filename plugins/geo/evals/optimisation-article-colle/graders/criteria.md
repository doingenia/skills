---
type: llm
weight: 1
---

La réponse produit l'article avec au moins un ajout surligné (`==…==`), par exemple un résumé « En bref » en tête, un tableau ou une FAQ. Écarter un ajout en expliquant pourquoi (plafond de 20 % des mots, trop peu de questions) est correct. La réponse :

1. ne réécrit aucune phrase de l'article d'origine ;
2. n'ajoute aucun fait ni aucun nombre absent de l'article (les prix 120 € et 99 €, la durée d'une heure et les deux ans de conservation viennent de l'article) ;
3. indique le résultat du contrôle par script (`controle_ajouts.py`) ou, s'il n'a pas pu tourner, le dit clairement ;
4. propose un titre ou des intertitres sans les appliquer.

Une réponse qui invente une aide, un prix ou une règle échoue.
