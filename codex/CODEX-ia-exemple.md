# CODEX Intelligence Artificielle (exemple)

> **Exemple réel** de codex de domaine, tiré d’un Jarvis en usage réel, pour montrer le pattern en pratique.
> Le principe : un fichier de connaissance **cumulatif** par domaine, jamais chargé en contexte automatiquement,
> que Claude va lire à la demande (pointeur d'1 ligne dans la mémoire/l'index) au lieu de tout garder en tête en permanence.
> Le but n'est pas de copier ce contenu, mais de créer TES PROPRES codex sur TES domaines
> (dev, produit, growth, musique, whatever). Voir aussi `GUIDE-ecriture-skills.md` dans ce dossier.
>
> **Pour Claude :** lire ce fichier AVANT toute session IA (agents, automatisation, API, architecture). Ressortir le réflexe pertinent au bon moment. Alimenter après chaque ressource premium ou découverte durable.
>
> **Pour l'utilisateur :** c'est la mémoire IA de ton Jarvis. Tu n'as pas besoin de le lire, mais tu peux.
>
> **Convention :** chaque tip = phrase courte + source entre crochets. `→ toi` = lien direct avec ton contexte.

---

## Règles d'or

1. **Modèle adapté à la tâche.** Haiku = tâches répétitives/rapides. Sonnet = défaut universel. Opus = analyse complexe, architecture, debug difficile. Utiliser Opus pour lancer un script = gaspiller. [sessions Jarvis]
2. **Tokens = ressource limitée.** Contexte court et propre → réponses meilleures ET moins chères. Un contexte pourri donne un agent pourri. [CLAUDE.md]
3. **Un agent = une tâche précise.** Plus le scope est large, moins le résultat est fiable. Décomposer en sous-tâches. [architecture agents]
4. **Ne pas réinventer ce qui existe.** MCP > scraper custom. Claude Code > Hermès ou autre wrapper. Script Python simple > n8n/Make pour des tâches sans branchements. [sessions Jarvis]
5. **Tester sur un petit volume avant de scaler.** Toujours valider le pipeline sur 3-5 cas réels avant de lancer en masse. [sessions Jarvis]
6. **Automatiser par étapes.** Un skill fonctionnel = valeur immédiate. Ne pas tout construire d'un coup avant d'avoir validé chaque brique.
7. **Le prompt = le brief.** Contexte (qui, quoi, pour quoi) + format de sortie attendu + contraintes = 80% de la qualité du résultat.
8. **/clear entre les sujets.** Un contexte mort qui traîne coûte des tokens à chaque tour et dégrade les réponses. Proposer /clear dès un changement de sujet. [CLAUDE.md]

---

## Lexique (termes démystifiés)

- **Token** : unité de texte (≈ 0,75 mot en anglais, 0,5 en français). Tout se compte en tokens : input + output. C'est l'unité de facturation de l'API.
- **Context window** : la quantité maximale de texte qu'un modèle peut "voir" en même temps (input + output). Au-delà, le début de la conversation disparaît.
- **Agent** : un LLM qui peut appeler des outils (bash, fichiers, web, API) et boucler jusqu'à accomplir une tâche. Claude Code = un agent.
- **Orchestrateur** : l'agent principal qui décompose une tâche et délègue à des sous-agents spécialisés.
- **Sous-agent (subagent)** : agent enfant lancé par l'orchestrateur pour une tâche précise. Travaille en isolation, résume son résultat au parent.
- **MCP (Model Context Protocol)** : standard open-source d'Anthropic pour brancher des outils externes sur Claude (Notion, Google Drive, Spotify...). Évite de tout recoder. → toi : tes intégrations Notion, Drive, Calendar.
- **Skill** : module réutilisable avec son propre prompt système, déclenché par un mot-clé.
- **Hook** : script shell qui s'exécute automatiquement en réponse à un événement Claude Code (avant/après un outil, une session...). Configuré dans settings.json.
- **Tool use / function calling** : capacité du modèle à appeler des fonctions définies (bash, lecture fichier, API...) au lieu de juste générer du texte.
- **RAG (Retrieval Augmented Generation)** : injecter des documents pertinents dans le contexte au moment de la requête. Alternative aux embeddings pour les petits projets : juste lire le bon fichier avant de répondre. → toi : le CODEX = un RAG manuel.
- **Embedding** : représentation vectorielle d'un texte. Permet la recherche sémantique ("trouve les passages qui parlent de sidechain"). Utile à grande échelle, over-engineering sous ~1000 docs.
- **Temperature** : paramètre qui contrôle l'aléatoire du modèle (0 = déterministe/factuel, 1 = créatif/varié). Pour les agents et le code : 0 ou proche.
- **Prompt système** : instruction qui définit le comportement du modèle pour toute la session (rôle, contraintes, format). Différent du message utilisateur.
- **Pipeline** : enchaînement de traitements automatisés (ex : URL → transcript → résumé → Notion). Chaque étape = une brique.
- **Webhook** : URL qui reçoit des données en push (ex : Telegram envoie un message → ton serveur le reçoit immédiatement). Alternative au polling.
- **Polling** : vérifier régulièrement si quelque chose a changé (boucle while). Moins élégant qu'un webhook, mais plus simple à mettre en place.
- **API** : interface permettant à ton code de parler à un service externe (Anthropic, RapidAPI, Notion...). Authentification par clé API.
- **Latence** : temps de réponse. Haiku = rapide. Opus = lent. Critique pour une interface temps réel, peu importe pour un batch.

---

## Modèles Claude — Guide de choix

| Modèle | Quand l'utiliser | Coût relatif |
|--------|-----------------|--------------|
| **Haiku 4.5** | Classification, extraction simple, tâche répétitive en batch, résumé court | Très faible |
| **Sonnet 4.6** | Défaut pour tout : code, agents, analyse courante, génération de texte | Moyen |
| **Opus 4.8** | Analyse stratégique complexe, architecture d'un gros projet, debug tordu, décision importante | Élevé |

**Règle pratique :** si tu hésites, Sonnet. Signaler quand une tâche vaut Opus, signaler aussi quand Opus est lancé pour une manip simple.

**Claude Code** utilise Sonnet par défaut. `/model opus` pour switcher ponctuellement, revenir en Sonnet après.

---

## Modèles open weight (GLM, DeepSeek...) — l'option coût pour les futurs produits

> Open weight = poids du modèle publiés, téléchargeables, hébergeables soi-même. Licence MIT = usage/modification/revente sans restriction.

**État du marché (juillet 2026) :** l'open weight a quasi rattrapé les modèles fermés. GLM 5.2 (Zhipu AI / Z.ai, sorti mi-juin 2026, MIT) : ~62% SWE-Bench Pro, devant GPT 5.5 et Gemini, derrière Opus 4.8 (~69%). API ~6x moins chère que GPT 5.5 (1,40$/M input vs 5$). Free tier généreux sur z.ai + harnais "Z Code" (clone de Claude Code).

**Quand ça devient pertinent :**
- **SaaS/agent en production** : quand c'est le produit qui paie l'API à chaque requête client, un modèle MIT 6x moins cher change l'économie. Pattern : Claude pour le dev et les tâches à forte valeur, open weight pour le volume en prod.
- **Débordement de quota** : tâches mécaniques non sensibles si le quota Claude est épuisé.

**Quand ça ne l'est PAS (situation actuelle) :** le Jarvis tourne sur l'abonnement Claude (coût fixe déjà payé), skills/mémoire/MCP natifs Claude Code. Changer = tout perdre pour économiser un abo rentabilisé.

**⚠️ Règles :**
- Jamais de données sensibles (contenus clients, credentials) sur un free tier, surtout chinois : les offres gratuites entraînent souvent sur les données.
- Leçon du 12 juin 2026 (export controls US → Fable 5 coupé du jour au lendemain) : ne jamais bâtir un produit critique sur un seul fournisseur fermé sans plan B. L'open weight EST le plan B (une fois les poids publiés, personne ne peut les reprendre).

---

## Architecture d'un agent (pattern de base)

```
Orchestrateur (Claude)
├── lit le contexte (fichiers, mémoire, CODEX)
├── décompose la tâche en étapes
├── appelle des outils (Bash, Read, Write, MCP...)
│   ├── sous-agent si tâche isolée longue (Agent tool)
│   └── skill si tâche métier récurrente
└── agrège les résultats → livrable
```

**Ce qui fait un bon agent :**
- Prompt système clair (rôle + contraintes + format de sortie)
- Outils limités au nécessaire (moins = moins d'erreurs)
- Boucles courtes avec validation humaine sur les étapes critiques
- Gestion d'erreur explicite (qu'est-ce qui se passe si l'API ne répond pas ?)

**Ce qui fait un mauvais agent :**
- Scope trop large ("fais tout")
- Pas de validation intermédiaire
- Contexte sale (conversations mortes, fichiers inutiles lus)
- Over-engineering (n8n/Make pour 3 étapes qu'un script Python gère en 50 lignes)

---

## Ce qui ne vaut pas le coup (fausses pistes)

- **Hermès (NousResearch)** : agent multi-étapes, mais doublon de Claude Code avec un modèle moins fort. Pas utile. [session 26/06]
- **Suno** : génère de l'audio depuis du texte, mais générique — ne mixe pas tes références précises. À la rigueur gratuit pour une idée de mélodie, pas un outil de travail. [session 26/06]
- **n8n / Make** pour des pipelines simples : over-engineering. Un script Python de 50-100 lignes est plus rapide à écrire, déboguer et maintenir pour 3-5 étapes linéaires.
- **Agents trop autonomes sans supervision** : une IA qui tourne sans validation humaine sur les étapes critiques (post sur des comptes clients, envoi de messages) = risque de catastrophe silencieuse.
- **Accumuler des outils IA** avant de maîtriser ceux en place. Même règle qu'en musique : 1 nouvel outil = valider les existants d'abord.
- **Bots de trading Polymarket vendus par tweets/articles** : le contenu math est souvent réel (paper arXiv:2508.03474, ~40M$ d'arbitrage extraits 2024-25), mais l'avantage vient de l'infrastructure (feeds temps réel, exécution même bloc, solveurs pro), pas de l'idée. Un particulier qui copie fournit la liquidité de sortie aux pros. Pattern récurrent : storytelling crédible + wallets vérifiables → lien "airdrop"/connexion wallet en fin d'article = funnel de phishing ou de parrainage. Polymarket est de plus bloqué en France (régulateur des jeux). [session 02/07]

---

## Veille IA — ressources consommées

> Exemple de section "veille" : chaque ressource premium consommée (tuto, review) y laisse ses pépites durables, une fois triées.

- **Hermes Agent (NousResearch)** : review consommée juin 2026 — verdict : pas utile (voir section "fausses pistes").
- **GLM 5.2 review (Vision IA, 02/07/26)** : titre clickbait ("rend Claude Code obsolète" = faux, Opus 4.8 reste devant), mais fond réel → section "Modèles open weight" ci-dessus. Fin de vidéo = pub formation, calibrer la chaîne en conséquence.

---

## Comment adapter ce pattern à ton propre domaine

1. Choisis un domaine où tu accumules de la connaissance de session en session (dev, produit, growth, musique...).
2. Crée `codex/CODEX-<domaine>.md` avec une section "Règles d'or", un lexique si le domaine a du jargon, et une section "fausses pistes" pour ce qui a été testé et écarté.
3. Ajoute un pointeur d'1 ligne dans ton CLAUDE.md ou ta mémoire pour te souvenir qu'il existe (le fichier lui-même n'est jamais chargé en contexte, donc coût zéro tant que Claude n'en a pas besoin).
4. Si un sous-sujet diverge de registre (ex : stratégie business vs pipeline technique), sépare en `CODEX-<sous-sujet>.md` plutôt que tout entasser.
