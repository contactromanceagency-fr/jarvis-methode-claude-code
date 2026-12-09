# /commit

> Commande unique de fin de session : met le contexte à jour **et** sauvegarde le tout dans Git,
> en un seul commit. L'utilisateur n'a rien à raconter : Claude était là, il sait ce qui a changé.

---

## Mission

Quand je lance `/commit`, exécute la séquence suivante. **L'ordre compte** : le contexte est mis
à jour AVANT le staging, sinon l'entrée d'historique atterrit dans le commit suivant.

### Étape 1 : Analyser les changements

Lance en parallèle :

- `git status --short` pour voir les fichiers modifiés ou non suivis
- `git diff --stat` pour le volume

### Étape 2 : Se demander si la session mérite un skill

**Prendre 30 secondes pour réfléchir seul :** dans ce qu'on vient de faire, y a-t-il quelque
chose qu'on va **refaire un jour** et qui gagnerait à devenir un skill (ou à enrichir un skill
existant) ?

Signaux :

- J'ai écrit un script jetable alors que la manip reviendra
- J'ai galéré sur un piège que je vais réoublier (format bizarre, ordre d'étapes, API capricieuse)
- L'utilisateur a refait à la main une manip déjà faite lors d'une session précédente
- La session a produit une méthode reproductible, pas juste un résultat ponctuel

Trois issues, à trancher moi-même :

1. **Rien à en tirer** → ne rien dire. La plupart des sessions ne méritent pas de skill.
2. **Un skill existant devrait être enrichi** → le dire en une ligne et proposer de le faire.
3. **Un nouveau skill se justifie** → le proposer (déclencheur + ce qu'il ferait), attendre
   validation, puis utiliser `skill-creator`.

### Étape 3 : Mettre le contexte à jour

Trois vérifications, à faire seul, **sans questionnaire**.

**3a. Infos périmées.** Un fait établi pendant la session contredit-il `CLAUDE.md`, `MEMO.md` ou
un fichier de `context/` (dont `OBJECTIFS.md` : jalon atteint, objectif révisé) ? Objectif qui
change, nouvel outil, décision qui en annule une autre : corriger et le signaler à l'étape 4. Un
skill ou une commande créé pendant la session = sa ligne dans `MEMO.md`.

**3b. Mémoire.** La session a-t-elle révélé une préférence, une règle implicite, un changement de
projet ou un apprentissage durable ? Si oui, écrire ou mettre à jour le fichier de mémoire
concerné **et sa ligne dans l'index `MEMORY.md`** (une mémoire absente de l'index n'est jamais
relue ; une ligne d'index = moins de 150 caractères, le détail va dans le fichier). Si un **codex** de domaine existe (`livrables/<domaine>/CODEX-*.md`) et que la session a
produit une pépite de pro (technique, chiffre mesuré, piège vécu), l'y ajouter.

**3c. Historique.** La session mérite-t-elle une entrée dans `context/HISTORY.md` ?

- **Oui** si elle a produit une décision, un livrable, un piège découvert, un changement durable.
- **Non** pour une correction mineure ou un simple lancement de skill.

Format : un titre `###` explicite sous la date `## AAAA-MM-JJ`, puis des paragraphes courts avec
du **gras sur les points clés**. Y mettre ce qu'un Claude futur ne pourra pas deviner : les
décisions **et leur raison**, les pièges et leur correctif, ce qui reste à faire.

**Rétention :** 3 dates maximum, le plus récent en haut. Plusieurs sessions le même jour = des
`###` sous la même date. Si l'ajout crée une 4e date, déplacer la plus ancienne en bas de
`context/history-archive.md` (le créer si besoin).

### Étape 4 : Présenter et proposer un message

```
Voici ce qui va être sauvegardé :

Contexte mis à jour :
- [ce qui a été corrigé, la mémoire écrite, l'entrée HISTORY, ou "rien à signaler"]

Fichiers modifiés :
- [groupés par thème si le volume est gros]

Message de commit proposé :
"[titre court]"

Je confirme et je commite ?
```

Message de commit : en français, moins de 70 caractères, décrit ce qui a changé. Sur une grosse
session, ajouter un corps qui explique **pourquoi**.

### Étape 5 : Commiter

Une fois validé :

1. Stager avec `git add` en ciblant les fichiers **par nom**. Jamais `git add -A` ni `git add .`,
   pour ne pas embarquer un secret par accident.
2. Vérifier que rien de sensible n'est stagé (doit ne rien renvoyer) :
   `git diff --cached --name-only | grep -E "\.env|settings\.local|credentials|\.key|\.pem"`
3. Créer le commit.

### Étape 6 : Confirmer

```
Sauvegardé. Commit [hash court] créé, [n] fichier(s).

Pour envoyer sur GitHub : /push
```

---

## Règles de sécurité

- Ne jamais stager `.env`, `.claude/settings.local.json`, ni un fichier de clés ou de mots de passe
- Si un de ces fichiers apparaît dans `git status`, l'ignorer et vérifier que `.gitignore` le couvre
- Ne jamais stager de gros médias (vidéos, rushes, exports) : ils n'ont rien à faire dans Git
- En cas de doute sur un fichier, demander avant de le stager
- Toujours demander confirmation avant de commiter
