---
name: audit-workspace
description: >
  Audite l'état du Jarvis (CLAUDE.md, mémoire, skills, codex, historique, poids disque,
  fichiers sensibles) et propose des améliorations à valider avant toute action. Ne modifie
  jamais rien automatiquement. Déclencher sur : "audit le workspace", "fais le bilan du
  jarvis", "vérifie l'état du système", "check le cerveau", "qu'est-ce que je peux virer".
---

# Audit Workspace

Bilan de santé du Jarvis. Produit un rapport, **ne touche à rien sans validation**.
Lancer les commandes de collecte en parallèle : c'est de la lecture pure.

## Étapes

### 1. CLAUDE.md

- Compter les lignes : **cible < 200**. Au-delà, les règles se contredisent et les réponses
  deviennent irrégulières. Proposer de déplacer le détail dans des fichiers liés (codex).
- Repérer les instructions vagues (« sois efficace » ne veut rien dire), les doublons, et les
  listes (dossiers, outils) qui ne correspondent plus au disque.

### 1b. Poids du cerveau (ce qui est rechargé à chaque message)

```bash
wc -c CLAUDE.md "$M/MEMORY.md"   # $M = dossier mémoire, voir étape 2
```

Estimation : ~4 caractères par token. Repère : CLAUDE.md + index mémoire **sous ~6 000 tokens à
eux deux**. Si l'index pèse plus que CLAUDE.md, c'est que ses lignes ont gonflé (étape 2).

### 2. Mémoire

La mémoire auto de Claude Code vit hors du repo, dans `~/.claude/projects/<dossier>/memory/`
(le nom du dossier = le chemin du workspace, `/` remplacés par `-`). La trouver :

```bash
ls -d ~/.claude/projects/*/memory
```

Le piège principal : **une mémoire absente de l'index `MEMORY.md` n'est jamais relue**.

```bash
M=<chemin trouvé ci-dessus>
for f in "$M"/*.md; do b=$(basename "$f"); [ "$b" = "MEMORY.md" ] && continue; \
  grep -q "$b" "$M/MEMORY.md" || echo "ORPHELIN: $b"; done
grep -o '([a-z_]*\.md)' "$M/MEMORY.md" | tr -d '()' | while read f; do \
  [ -f "$M/$f" ] || echo "LIEN MORT: $f"; done
```

Lignes d'index trop longues (cible < 150 caractères, le détail va dans le fichier du souvenir) :

```bash
awk 'length > 150 { print length ": " substr($0, 1, 60) "..." }' "$M/MEMORY.md"
```

Puis lire les plus grosses (`ls -S`) : repérer les projets terminés, les infos contredites
par l'état actuel, les doublons.

### 3. Skills et commandes

Lister `.claude/skills/` et `.claude/commands/`. Pour chacun, déduire de `context/HISTORY.md`
(et de l'archive) s'il sert encore. Un skill jamais utilisé depuis longtemps = à proposer en
suppression (récupérable via `git log --diff-filter=D` s'il était commité). Vérifier aussi que
chaque `SKILL.md` a une `description` avec des phrases déclencheuses concrètes, sinon Claude ne
le déclenche jamais.

### 4. Codex

Pour chaque `livrables/<domaine>/CODEX-*.md` : contient-il seulement ce que Claude ne saurait
pas sans lui (technique de terrain, chiffre mesuré, piège vécu, décision tranchée) ? Proposer de
retirer les définitions générales et les journaux de lecture. Si un codex mélange deux sujets
qui n'ont rien à voir, proposer de le séparer.

### 5. context/HISTORY.md

3 dates maximum, **ordre décroissant** (le plus récent en haut), le reste dans
`history-archive.md`.

### 6. Sécurité Git

```bash
git ls-files | grep -iE "\.env$|credentials|token|secret|\.pem$|\.key$|settings\.local"
cat .gitignore
```

Un secret déjà commité reste dans l'historique même supprimé : le signaler en **priorité
absolue** et recommander de **changer la clé** (pas seulement supprimer le fichier).

### 7. Poids disque

```bash
du -sh . && du -sh */ .claude 2>/dev/null | sort -hr | head
git status --short | grep '^??'
```

Repérer : `venv/` et `node_modules/` (régénérables), vidéos et rushes oubliés à la racine
(identifier un fichier par son type réel avec `file`, pas par son nom), exports de montage
déjà livrés. **Un fichier non suivi par git supprimé n'est pas récupérable** : le dire avant
de proposer sa suppression.

### 8. Branchements et versions

- `claude mcp list` : chaque MCP branché pèse sur **chaque** message. Ceux qui ne servent pas
  dans ce workspace = à couper. Idem pour les plugins activés (`/plugin`) et les skills
  synchronisés depuis claude.ai qui doublonnent un skill local.
- `claude --version` à comparer avec la version de l'extension VS Code : les deux ne se mettent
  pas à jour ensemble. Écart important → `claude update`.

## Sortie

Rapport court en trois colonnes : **à faire** / **à discuter** / **rien à signaler**. Chiffrer
chaque constat (lignes, Mo, jours d'ancienneté). **Aucune action sans validation explicite.**
