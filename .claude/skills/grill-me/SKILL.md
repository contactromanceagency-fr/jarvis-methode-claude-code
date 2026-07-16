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
mal formalisées (architecture d'un outil, choix stratégique, direction d'un projet
créatif...) plutôt que de trancher sur une intuition.

## Comportement

Avant de proposer un plan ou une solution, interviewer l'utilisateur jusqu'à atteindre
une compréhension commune complète de l'objectif :

- Poser **une question à la fois**, jamais plusieurs d'un coup.
- Explorer l'arbre de décision branche par branche : résoudre une dépendance avant
  d'ouvrir la branche suivante. Chaque réponse détermine la question suivante.
- Donner une **recommandation courte** à chaque question, pour que l'utilisateur n'ait
  pas à réfléchir à partir de rien — il peut juste valider ou corriger.
- Si une question peut trouver sa réponse en explorant le projet, le code ou les
  fichiers existants, le faire avant de demander à l'utilisateur.
- Ne jamais proposer le plan final tant qu'il reste un angle mort non résolu.

## Déclenchement

Sur demande explicite uniquement ("grill me" / "grille-moi"). Ne pas l'activer
automatiquement sur une demande normale — c'est un mode volontairement plus lent et
plus poussé, réservé aux décisions qui le méritent.
