# INSTALL.md : instructions pour Claude

> Ce fichier s'adresse au Claude Code qui installe la méthode dans le workspace de l'utilisateur.
> Parle-lui en français, tutoiement, étape par étape, sans jargon. Réponses courtes.

## Règle d'or

**Ne jamais écraser un fichier existant de l'utilisateur sans lui montrer la différence et lui
demander.** Son workspace est à lui : on ajoute, on fusionne, on ne remplace pas en silence.

## 1. Récupérer le kit hors du workspace

```bash
KIT="$(mktemp -d)/jarvis-methode"
git clone --depth 1 https://github.com/contactromanceagency-fr/jarvis-methode-claude-code.git "$KIT"
```

Si le clone échoue pour une question d'accès (repo privé), le dire : il faut que la personne qui
a envoyé le lien lui donne l'accès, ou qu'il se connecte avec `gh auth login`.

## 2. État des lieux (lecture seule, en parallèle)

- **OS.** Sous Windows (Git Bash : `uname` contient `MINGW`), Python s'appelle `python` ou `py`,
  pas `python3`. Vérifier `python --version`. **Piège** : si la commande ouvre le Microsoft Store
  ou ne répond rien, Python n'est pas installé (c'est un raccourci vide) →
  `winget install Python.Python.3.12`, puis rouvrir VS Code.
- Ce qui existe déjà : `CLAUDE.md`, `context/`, `MEMO.md`, `.claude/commands/`, `.claude/skills/`,
  `.claude/hooks/`, `.claude/settings.json`.
- Dossier de mémoire automatique : `ls -d ~/.claude/projects/*/memory 2>/dev/null`.
- Git : `git status` (est-ce un repo ?), `git remote -v` (y a-t-il un GitHub ?).
- `claude mcp list` : les MCP branchés.

Résume en 5 lignes max ce que tu as trouvé.

## 3. Quatre questions (dans un seul message, il peut répondre en vrac)

1. Ton prénom, et ce que tu fais (activité, projets en cours) ?
2. Tes 2 à 4 domaines de travail récurrents (ex : dev web, montage, business, musique) ? Pour
   chacun, les mots que tu emploies quand tu en parles.
3. Tu veux le garde-fou d'objectifs ? Si oui : ton objectif principal et 2-3 étapes datées.
4. Ton workspace est sur GitHub en privé ? (si l'état des lieux l'a déjà montré, ne pas demander)

## 4. CLAUDE.md

- **Pas de CLAUDE.md** : créer à partir de `$KIT/template/CLAUDE.md`, remplir « Qui je suis » avec
  ses réponses, remplacer `{{PRENOM}}`.
- **CLAUDE.md existant** : le lire, puis proposer les sections du gabarit qui lui manquent (en bloc
  ou une par une selon sa préférence). Ne pas dupliquer une règle qu'il a déjà sous une autre forme.
  Garder ses sections à lui.
- **Sous Windows** : remplacer la dernière ligne des conventions (`caffeinate -i`) par
  « Run long = anti-veille : lancer `/caffeine` avec la durée du run avant un traitement de plus
  de quelques minutes. »
- Le résultat doit rester **sous 200 lignes**. Si sa liste de skills est recopiée dans son
  CLAUDE.md, proposer de la retirer (Claude Code l'injecte déjà) et de la déplacer dans `MEMO.md`.

## 5. Commandes et skills

Copier :

- `$KIT/.claude/commands/{prime,commit,push,caffeine}.md` → `.claude/commands/`
- `$KIT/.claude/scripts/anti-veille.ps1` → `.claude/scripts/` (utilisé par `/caffeine` sous Windows)
- `$KIT/.claude/skills/{grill-me,audit-workspace,skill-creator}` → `.claude/skills/`

Pour chaque élément qui **existe déjà** : résumer les deux versions et demander laquelle garder
ou proposer une fusion. Le reste se copie directement.

## 6. Contexte, antisèche, codex

- `context/HISTORY.md` : créer depuis le gabarit s'il manque. S'il existe avec un autre format,
  le garder.
- `context/OBJECTIFS.md` : seulement s'il a dit oui à la question 3, rempli avec ses jalons. Sinon
  ne pas le créer (`/prime` s'en passe).
- `MEMO.md` : créer depuis le gabarit, ou fusionner les lignes manquantes dans le sien.
- Codex : créer `livrables/claude-code/CODEX-claude-code.md` (depuis le gabarit) et un
  `livrables/<domaine>/CODEX-<domaine>.md` par domaine cité, avec le même en-tête.

## 7. Routeur de codex

1. Copier `$KIT/.claude/hooks/codex-router.py` → `.claude/hooks/`.
2. Ajouter une entrée `ROUTES` par domaine, avec **ses** mots (minuscules, sans accents, `\b`
   pour les mots courts qui risquent de matcher n'importe où).
3. Fusionner `$KIT/settings.example.json` dans `.claude/settings.json` (créer s'il n'existe pas,
   sinon ajouter les clés sans toucher au reste). Lui demander avant de poser `"model": "sonnet"`
   (modèle par défaut du projet, il passe sur Opus exprès avec `/model`). **Sous Windows** :
   `python` au lieu de `python3` dans la commande du hook.
4. Tester :
   `echo '{"prompt":"<une phrase avec un de ses mots-clés>"}' | python .claude/hooks/codex-router.py`
   doit afficher un JSON avec le chemin du codex. Une phrase sans mot-clé ne doit rien afficher.

## 8. Barre d'état (contexte + limites 5 h / 7 jours)

1. Copier `$KIT/extras/statusline.py` → `~/.claude/statusline.py`.
2. Ajouter dans `~/.claude/settings.json` (réglages utilisateur, pas ceux du projet) :

   ```json
   "statusLine": { "type": "command", "command": "python3 /chemin/absolu/.claude/statusline.py" }
   ```

   Chemin absolu avec des `/` (sous Windows : `python C:/Users/<nom>/.claude/statusline.py`).
3. Si l'écriture dans `~/.claude/settings.json` est bloquée (le mode auto protège ce fichier),
   donner le bloc à coller et le chemin du fichier, sans insister.
4. Test : `echo '{"context_window":{"total_input_tokens":50000,"context_window_size":200000,"used_percentage":25}}' | python ~/.claude/statusline.py`
   doit afficher `Ctx 50k/200k 25%`. La barre apparaît quand Claude Code tourne dans le terminal ;
   dans le panneau de l'extension, il utilisera `/context` et `/usage`.

## 9. Git

- Fusionner les lignes du `.gitignore` du kit dans le sien (en créer un s'il n'y en a pas).
- **Pas un repo git** : proposer `git init`, puis un repo GitHub **privé**
  (`gh repo create <nom> --private --source . --push` ; si `gh` manque :
  `winget install GitHub.cli` sous Windows, `brew install gh` sur Mac, puis `gh auth login`).
- **Sous Windows** : `git config core.autocrlf true` si ce n'est pas déjà réglé.

## 10. Finir

- Supprimer le clone temporaire (`rm -rf "$KIT"`).
- Résumer en 5 lignes max ce qui a été installé.
- Donner le rythme : **`/prime` en arrivant, une tâche par conversation, `/commit` puis `/push`
  en partant.**
- Lui dire de lire `METHODE.md` une fois en entier (sur GitHub, 20 min) : c'est là qu'est expliqué
  le pourquoi de tout ça.
- Proposer un `/commit` pour sauvegarder l'installation, puis **`/clear`** : l'install a rempli le
  contexte, il ne faut pas bosser par-dessus.
