# Méthode Jarvis : Claude Code au quotidien

La façon dont je fais tourner mon Jarvis (Claude Code) tous les jours depuis des mois : le rythme
d'une session, les commandes, une mémoire qui tient dans la durée, et tout ce qui évite de cramer
ses tokens. Rien de magique : des réflexes, quelques fichiers bien placés, et des commandes qui
font le travail ingrat à ta place.

## Installation (5 minutes)

Ouvre ton workspace dans VS Code, lance Claude Code (**en Sonnet**, ça suffit : `/model sonnet`)
et colle :

```
Installe la méthode https://github.com/contactromanceagency-fr/jarvis-methode-claude-code en suivant son INSTALL.md
```

Ton Claude récupère le kit, regarde ce que tu as déjà, te pose 4 questions (prénom, projets,
domaines, objectifs) et **te demande avant de toucher à un fichier existant**. Marche sous Windows
et sur Mac.

Ensuite, **lis [`METHODE.md`](METHODE.md) une fois en entier** (20 min). C'est là qu'est tout le
pourquoi.

## Le rythme

```
/prime  →  une tâche par conversation  →  /commit  →  /push
```

| Moment | Tu tapes | Pourquoi |
|---|---|---|
| Tu arrives | `/prime` | Claude te résume la dernière session et ce qui reste à faire |
| Nouveau sujet | `/clear` | Repartir de zéro coûte moins cher et donne de meilleures réponses |
| Tâche qui s'allonge | `/compact` | Claude résume et repart léger sans perdre le fil |
| Grosse décision | « grill me » | Il t'interroge une question à la fois avant d'agir |
| Tu t'absentes, il bosse | `/caffeine 3h` | Le PC ne s'endort pas en plein travail |
| Tu pars | `/commit` puis `/push` | Il met à jour sa mémoire tout seul, puis sauvegarde sur GitHub |

## Dans le repo

| Fichier | Pour qui | C'est quoi |
|---|---|---|
| [`METHODE.md`](METHODE.md) | toi | Le guide complet : architecture, contexte, tokens, nos vrais chiffres d'usage, nos erreurs |
| [`INSTALL.md`](INSTALL.md) | ton Claude | La procédure d'installation |
| `template/` | ton Claude | CLAUDE.md, HISTORY, OBJECTIFS, MEMO et un codex de départ, à fusionner chez toi |
| `.claude/commands/` | toi | `/prime`, `/commit`, `/push`, `/caffeine` |
| `.claude/skills/` | Claude | `grill-me`, `audit-workspace`, `skill-creator` |
| `.claude/hooks/codex-router.py` | Claude | Lui rappelle de relire tes notes de pro quand tu parles d'un domaine |
| `.claude/scripts/anti-veille.ps1` | `/caffeine` | L'équivalent Windows de `caffeinate` |
| `extras/statusline.py` | toi | Barre du bas : modèle, contexte utilisé, limites 5 h et 7 jours |
| `codex/GUIDE-ecriture-skills.md` | Claude | Comment écrire un skill qui se déclenche et fait le job |
