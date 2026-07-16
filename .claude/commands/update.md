# /update

Mettre à jour le contexte après une session importante ou un changement significatif.

---

## Séquence

### Étape 1 : Identifier ce qui a changé

Demander :

```
On va mettre à jour ton contexte. Réponds simplement :

1. Qu'est-ce qui a changé depuis la dernière mise à jour ?
   (Nouveau projet, objectif, décision, résultat, changement de situation...)

2. Y a-t-il des infos dans CLAUDE.md qui ne sont plus exactes ?

3. Veux-tu ajouter une entrée dans HISTORY.md pour cette session ?
```

### Étape 2 : Proposer les modifications

Pour chaque changement, identifier quel fichier mettre à jour (`CLAUDE.md` ou `HISTORY.md`) et quelle section.

Présenter un plan avant d'écrire :

```
Voici ce que je vais faire :

1. Mettre à jour CLAUDE.md, section [nom] :
   - Avant : [ancien contenu]
   - Après : [nouveau contenu]

2. Ajouter dans HISTORY.md :
   [aperçu de l'entrée]

Tu valides ?
```

### Étape 3 : Exécuter

Une fois validé :

1. Modifier les fichiers concernés
2. Ajouter l'entrée dans HISTORY.md (format ci-dessous)
3. **Archivage automatique :** si HISTORY.md contient déjà 3 entrées ou plus, déplacer la plus ancienne dans `context/history-archive.md` avant d'ajouter la nouvelle

Format d'entrée HISTORY.md :

```
## [Date AAAA-MM-JJ]

### [Titre court]
- [Bullet 1]
- [Bullet 2]
- [Bullet 3]
```

Format d'entrée history-archive.md : identique, entrées ajoutées en bas du fichier.

### Étape 4 : Confirmer

```
C'est fait. Voici ce que j'ai mis à jour :
- [Liste des modifications]

Contexte à jour. Tu peux relancer /prime à ta prochaine session.
```

---

## Règles

- Ne jamais modifier un fichier sans plan validé
- HISTORY.md : le plus récent en haut, 3 entrées max
- CLAUDE.md : rester synthétique, si une section grossit trop, créer un fichier dans `context/import/`
- Français, tutoiement, pas de tirets longs
