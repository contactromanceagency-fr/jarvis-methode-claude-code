---
name: audit-workspace
description: >
  Audite l'état du workspace Jarvis (CLAUDE.md, memory/, skills, structure) et propose
  des améliorations à valider avant toute action. Ne modifie jamais rien automatiquement.
  Déclencher sur : "audit le workspace", "fais le bilan du jarvis", "vérifie l'état du
  système", "audit du système", "check le cerveau", "audit auto".
---

# Audit Workspace

Auto-diagnostic périodique du système Jarvis. Produit un rapport, ne touche à rien sans
validation explicite de l'utilisateur.

## Étapes

1. **CLAUDE.md** — Compter les lignes (cible < 200, alerter si dépassé). Repérer les
   instructions vagues ou les sections qui dupliquent ce que Claude Code injecte déjà
   automatiquement (skills, commandes).
2. **memory/** — Lire `MEMORY.md` et les fichiers liés. Repérer les mémoires qui
   semblent obsolètes (projet terminé, info contredite par l'état actuel du repo) ou
   les doublons potentiels entre fichiers.
3. **Skills** (`.claude/skills/` + `.claude/commands/`) — Pour chaque skill, déduire de
   `context/HISTORY.md` et de la conversation s'il a été utilisé récemment. Un skill
   jamais utilisé depuis longtemps = à proposer en suppression.
4. **codex/ (ou livrables/)** — Vérifier que chaque domaine actif a son CODEX à jour, repérer les
   dossiers qui grossissent sans structure claire. Lire chaque CODEX et vérifier qu'il
   ne mélange pas des registres différents (ex : stratégie business et pipeline
   technique, concept et pratique d'outil, statut ponctuel et savoir durable). Si un
   sous-sujet diverge ou qu'une section duplique une mémoire `memory/` déjà à jour,
   proposer de le séparer en `CODEX-<sous-sujet>.md` (voir CLAUDE.md §"Cerveau vs Mémoire").
5. **context/HISTORY.md** — Vérifier qu'il ne dépasse pas 3 entrées (au-delà, la plus
   ancienne devrait être archivée dans `history-archive.md`).

## Sortie

Rapport synthétique en réponse directe (pas de fichier, sauf si l'utilisateur le demande
explicitement), classé en trois colonnes : **à faire** / **à discuter** / **rien à
signaler**. Ne jamais appliquer une action sans validation explicite.

## Fréquence

Déclenchement manuel uniquement (pas de cadence automatique persistante en place).
