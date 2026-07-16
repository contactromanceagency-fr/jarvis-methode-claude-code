# /push

> Commande pour envoyer les commits locaux sur GitHub.

---

## Mission

Quand je lance `/push`, exécute la séquence suivante :

### Étape 1 : Vérifier l'état

Lance en parallèle :

- `git status -sb` pour voir la branche et l'avance/retard par rapport au remote
- `git remote -v` pour confirmer qu'un remote `origin` est configuré

### Étape 2 : Présenter la situation

Cas possibles :

- **Rien à pousser** (branche à jour avec origin) : le signaler et s'arrêter. Ne rien faire.
- **Des commits locaux en avance** : lister les commits concernés (`git log origin/main..HEAD --oneline`) et présenter :

```
Prêt à pousser sur GitHub :

- [hash] [message]
- ...

J'envoie sur origin/[branche] ?
```

- **Pas de remote configuré** : le signaler clairement et proposer d'en ajouter un, sans rien forcer.
- **Des changements non commités traînent** : le signaler et suggérer un /commit d'abord, sans pousser à la place.

### Étape 3 : Pousser

Une fois validé par l'utilisateur :

1. `git push origin [branche courante]`
2. Si la branche n'a pas d'upstream, utiliser `git push -u origin [branche]`

### Étape 4 : Confirmer

```
Poussé sur GitHub. [branche] est à jour.
[plage de commits] envoyée.
```

---

## Règles de sécurité

- Ne jamais utiliser `git push --force` ni `--force-with-lease` sans demande explicite et confirmation claire de ma part
- Ne jamais pousser sur une autre branche que la branche courante sans me le demander
- Si le push est rejeté (le remote a des commits que je n'ai pas), ne pas forcer : m'expliquer qu'il faut d'abord récupérer (`git pull`) et me demander quoi faire

---

## Règles générales

- Communication en français
- Pas de tirets longs (em dashes) dans les réponses
- Toujours demander confirmation avant de pousser
