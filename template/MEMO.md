# MEMO : mon antisèche

> Pour moi, pas pour Claude : ce fichier n'est jamais chargé, il ne coûte rien. Claude y ajoute une
> ligne à chaque skill ou commande créé.

## Le rythme

`/prime` → une tâche par conversation → `/commit` → `/push`

## Commandes (je les tape)

| Commande | Quand | Ce qu'elle fait |
|---|---|---|
| `/prime` | en arrivant | résume la dernière session et ce qui reste à faire |
| `/commit` | en partant | met à jour historique, mémoire, codex, puis commit après mon OK |
| `/push` | après `/commit` | envoie la sauvegarde sur GitHub |
| `/caffeine 3h` | je m'absente, Claude bosse | empêche le PC de s'endormir ; `/caffeine stop` en revenant |
| `/clear` | nouveau sujet | repart de zéro, le plus économe |
| `/compact` | même tâche, contexte à 50-70 % | résume et repart léger |
| `/rewind` | Claude est parti de travers | revient à un message précédent |
| `/context` | ça rame ou ça coûte | ce qui remplit la fenêtre |
| `/usage` | budget | limites 5 h et 7 jours |
| `/model` | changer de modèle | Sonnet pour exécuter, Opus pour réfléchir |

## Skills (Claude les déclenche quand j'en parle)

| Skill | Je dis | Fréquence |
|---|---|---|
| `grill-me` | « grill me » | avant chaque grosse décision |
| `audit-workspace` | « audit le workspace » | une fois par mois |
| `skill-creator` | « transforme ça en skill » | à la 2e fois qu'une manip revient |

## Entretien

- `claude update` de temps en temps (la CLI et l'extension VS Code ne se suivent pas)
- `/doctor prompt-audit` à chaque nouveau modèle
