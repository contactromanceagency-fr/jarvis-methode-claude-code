# /commit

> Commande pour sauvegarder l'état actuel du workspace dans Git.

---

## Mission

Quand je lance `/commit`, exécute la séquence suivante :

### Étape 1 : Analyser les changements

Lance en parallèle :

- `git status` pour voir les fichiers modifiés ou non trackés
- `git diff` pour voir le détail des modifications

### Étape 2 : Présenter un résumé et proposer un message

Présente les changements de façon lisible :

```
Voici ce qui va être sauvegardé :

Fichiers modifiés :
- [liste des fichiers]

Message de commit proposé :
"[message court et descriptif]"

Je confirme et je commite ?
```

Règles pour le message de commit :

- En français
- Court (moins de 70 caractères)
- Décrit ce qui a changé, pas comment
- Exemples : "Ajout dossier livrables et organisation workspace", "Mise à jour contexte après session OFM"

### Étape 3 : Commiter

Une fois validé par l'utilisateur :

1. Stager les fichiers avec `git add` en ciblant les fichiers par nom (jamais `git add -A` ni `git add .` pour éviter d'inclure accidentellement des secrets)
2. Vérifier une dernière fois que `.env` et `settings.local.json` ne sont pas dans les fichiers stagés
3. Créer le commit

### Étape 4 : Confirmer

```
Sauvegardé. Commit [hash court] créé.
[nombre] fichier(s) modifié(s).

Pour pousser sur GitHub : /push (si configuré)
```

---

## Règles de sécurité

- Ne jamais stager `.env`, `.env.local` ou toute variante
- Ne jamais stager `.claude/settings.local.json`
- Si un de ces fichiers apparaît dans `git status`, l'ignorer silencieusement et vérifier que `.gitignore` est bien configuré
- En cas de doute sur un fichier, demander confirmation avant de le stager

---

## Règles générales

- Communication en français
- Pas de tirets longs (em dashes) dans les réponses
- Toujours demander confirmation avant de commiter
