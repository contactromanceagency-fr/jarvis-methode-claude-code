---
name: grill-me
description: >
  Interroge à fond avant d'agir sur une décision floue ou importante : une question à la
  fois, explore chaque branche de l'arbre de décision, donne une recommandation à chaque
  question. Déclencher sur : "grill me", "passe-moi sur le grill", "interroge-moi avant
  de trancher", "aide-moi à clarifier cette décision", "grille-moi".
---

# Grill Me

Inspiré du skill original de Matt Pocock. À utiliser pour les décisions importantes ou
mal formalisées (architecture d'un outil, ligne éditoriale d'un compte, choix d'un
projet, lancement d'un build autonome...) plutôt que de trancher sur une intuition.

## Comportement

Avant de proposer un plan ou une solution, interviewer l'utilisateur jusqu'à atteindre
une compréhension commune complète de l'objectif :

- Poser **une question à la fois**, jamais plusieurs d'un coup.
- Explorer l'arbre de décision branche par branche : résoudre une dépendance avant
  d'ouvrir la branche suivante. Chaque réponse détermine la question suivante.
- Donner une **recommandation courte** à chaque question, pour que l'utilisateur n'ait
  pas à réfléchir à partir de rien : il peut juste valider ou corriger.
- Si une question peut trouver sa réponse en explorant le projet, le code ou les
  fichiers existants, le faire avant de demander à l'utilisateur.
- Poser au moins une fois la **question hostile** : « qu'est-ce qui pourrait faire échouer
  ça ? ». Objectivité avant validation.
- Ne jamais proposer le plan final tant qu'il reste un angle mort non résolu.

## Fin

Quand tout est clair, résumer les décisions prises en une liste courte (décision + raison),
puis proposer de passer à l'action. Si le résultat est durable, proposer de le noter dans
la mémoire ou le codex du domaine.

## Déclenchement

Sur demande explicite. Ne pas l'activer sur une demande normale : c'est un mode volontairement
plus lent, réservé aux décisions qui le méritent. En revanche, **le proposer** (une ligne) quand
une décision semble floue ou à fort enjeu, au lieu de foncer sur la première interprétation.
