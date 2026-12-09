# /prime

CLAUDE.md est déjà chargé automatiquement. Lire `context/HISTORY.md`, et `context/OBJECTIFS.md`
s'il existe, puis présenter ce résumé :

```
Salut, contexte chargé.

**Dernière session**
[Résumer la ou les 2 dernières entrées de HISTORY.md en 3-4 bullets max]

**Reste à faire**
[Ce que les entrées signalent comme non terminé, 1-3 bullets, ou rien si tout est bouclé]

Que veux-tu faire aujourd'hui ?
```

Attendre les instructions sans lancer d'action.

## Garde-fou objectifs (seulement si `context/OBJECTIFS.md` existe)

Comparer la date du jour aux jalons de la section **ACTIF**.

**Sortir un constat UNIQUEMENT si** un jalon est échu, que son état montre qu'il n'a pas été
atteint, ET que sa colonne « Constat sorti le » est vide. Dans ce cas : une phrase factuelle (le
jalon, la date dépassée, le nombre de jours), puis proposer soit de réviser l'objectif soit
d'agir. Ensuite inscrire la date du jour dans la colonne « Constat sorti le ».

**Ne rien dire** dans tous les autres cas : jalon à venir, jalon atteint, ou constat déjà sorti.
La règle est **constat unique, pas de répétition** : un garde-fou qui répète devient du bruit
qu'on apprend à ignorer. Ne jamais commenter les objectifs **EN VEILLE**, sauf si l'utilisateur
ouvre lui-même le sujet.

**Règles :** français, tutoiement, court. Si HISTORY.md est vide ou manquant, le signaler et
proposer de le créer.
