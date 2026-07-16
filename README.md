# Méthode Claude Code — Jarvis perso

Kit de départ extrait d'un workspace Claude Code utilisé au quotidien depuis plusieurs mois. Pas un
produit fini : une base méthodologique à copier puis personnaliser.

## Ce qu'il y a dedans

- **`CLAUDE.md`** : template annoté. C'est le fichier chargé automatiquement à chaque session Claude
  Code — calibration (qui tu es, comment Claude doit t'aider) + règles d'efficacité tokens + posture
  "expert du domaine" + architecture cerveau/mémoire. Sections `Qui je suis` / `Comment tu dois
  m'aider` sont à remplir avec TON contexte.
- **`.claude/commands/`** : commandes perso (`/prime`, `/commit`, `/push`, `/update`) — voir le détail
  de chacune dans son fichier.
- **`.claude/skills/`** :
  - `skill-creator` : pour créer/auditer/benchmarker tes propres skills
  - `audit-workspace` : auto-diagnostic périodique du système (rapport seulement, jamais d'action
    sans validation)
  - `grill-me` : interroge à fond avant une décision floue ou importante, une question à la fois
- **`codex/`** :
  - `CODEX-ia-exemple.md` : exemple réel de "codex de domaine" — un fichier de connaissance
    cumulative sur un sujet, jamais chargé en contexte automatiquement, lu à la demande. Sert de
    modèle pour créer tes propres codex (dev, produit, growth, musique...).
  - `GUIDE-ecriture-skills.md` : doctrine pour écrire de bons skills Claude Code (invocation,
    hiérarchie de l'information, completion criteria, failure modes). À lire avant de créer/refondre
    un skill.

## L'idée centrale : cerveau vs mémoire

Deux étages, à ne jamais mélanger :

- **Cerveau** (chargé à chaque session) = `CLAUDE.md` + `context/` + l'index de ta mémoire. Doit
  rester léger et à jour : calibration + pointeurs, jamais de savoir métier détaillé.
- **Mémoire profonde** (jamais chargée automatiquement) = `codex/`. Riche, cumulative, lue à la
  demande. Un pointeur d'1 ligne dans le cerveau suffit à la faire resurgir au bon moment.

Détail complet dans `CLAUDE.md` section "Cerveau vs Mémoire".

## Pour démarrer

1. Copie ce dossier comme base de ton propre workspace Claude Code
2. Remplis les sections `Qui je suis` / `Comment tu dois m'aider` dans `CLAUDE.md`
3. Lance `/prime` en début de session, `/commit` + `/push` pour sauvegarder ton travail
4. Crée ton premier codex dans `codex/` dès que tu accumules du savoir sur un domaine récurrent
