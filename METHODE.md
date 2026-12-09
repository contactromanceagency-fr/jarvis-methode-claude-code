# La méthode en entier

Comment je fais tourner mon Jarvis au quotidien, ce qui coûte des tokens, ce qui n'en coûte pas,
et les erreurs que j'ai faites pour que tu puisses les sauter. À lire une fois en entier (20 min),
puis à garder sous le coude.

---

## Les 12 réflexes (si tu ne lis que ça)

1. **Une tâche = une conversation.** Nouveau sujet → `/clear`.
2. **`/prime` en arrivant, `/commit` puis `/push` en partant.** Rien d'autre à retenir.
3. **Sonnet pour exécuter, Opus pour réfléchir** (`/model`).
4. **`/compact` vers 50-60 %** de contexte quand une même tâche s'allonge.
5. **Décision floue → `grill-me`. Tâche à plusieurs étapes → mode Plan.**
6. **CLAUDE.md court** (moins de 200 lignes) : calibration, pas encyclopédie.
7. **Le savoir métier va dans un codex par domaine**, lu seulement quand le sujet arrive.
8. **Claude tient sa mémoire tout seul.** Tu n'as rien à lui raconter en fin de session.
9. **2e fois qu'une manip revient → un script ou un skill.**
10. **Tester sur 1 à 3 cas** avant de lancer un lot.
11. **Échap dès que Claude part de travers.** Chaque seconde inutile se paie.
12. **Tout dans Git, repo privé, secrets dans `.env`** jamais commités.

---

## 1. Comment le Jarvis est construit

Tout repose sur une idée : **ce qui est chargé à chaque message coûte en permanence, ce qui est lu
à la demande ne coûte que quand il sert.** Donc on garde le premier étage minuscule et on met la
richesse dans le second.

```
CHARGÉ À CHAQUE MESSAGE (doit rester léger)
├── CLAUDE.md                    qui tu es, comment Claude doit bosser, des pointeurs
├── MEMORY.md                    l'index de la mémoire : 1 ligne courte par souvenir
├── nom + description de chaque skill   (le corps n'est lu que si le skill sert)
└── outils des MCP activés       (chaque MCP branché pèse sur CHAQUE message)

LU À LA DEMANDE (gratuit tant qu'on n'en a pas besoin)
├── context/HISTORY.md           les 3 dernières sessions, lu par /prime
├── context/OBJECTIFS.md         garde-fou de tes objectifs (optionnel)
├── memory/<souvenir>.md         le détail de chaque souvenir
├── livrables/<domaine>/CODEX-*.md   ta mémoire de pro, un fichier par domaine
└── .claude/skills/<skill>/SKILL.md  le process complet d'un skill

JAMAIS LU PAR CLAUDE
└── MEMO.md                      ta fiche perso : quelle commande pour quoi
```

Mon workspace ressemble à ça :

```
.
├── CLAUDE.md          la fondation
├── MEMO.md            mon antisèche
├── context/           HISTORY.md, OBJECTIFS.md, history-archive.md
├── livrables/         ce que je produis + les codex, rangés par domaine
├── tools/             mes outils Python, un dossier par outil avec son venv et son README
└── .claude/
    ├── commands/      /prime, /commit, /push...
    ├── skills/        un dossier par process récurrent
    ├── hooks/         le routeur de codex
    └── settings.json  modèle par défaut, hooks
```

---

## 2. Une session type

| Moment | Tu fais | Ce qui se passe |
|---|---|---|
| Tu arrives | `/prime` | Claude lit HISTORY.md, te résume la dernière session et ce qui reste à faire. Coût : un petit fichier |
| Tu bosses | une seule tâche | Si tu changes de sujet, Claude te propose lui-même `/clear` (c'est une règle de CLAUDE.md) |
| La tâche s'allonge | `/compact` | Claude résume la conversation et repart léger sans perdre le fil |
| Claude part de travers | `Échap`, puis `/rewind` si besoin | Tu reviens au message d'avant l'erreur au lieu de tout recommencer |
| Tu pars | `/commit` | Claude met à jour l'historique, la mémoire et les codex, te propose un skill si la session le mérite, puis commit après ton OK |
| Juste après | `/push` | La sauvegarde part sur GitHub. Un commit local ne te protège pas si ton PC meurt |

**`/clear`, `/compact` ou `/rewind` ?**

| Situation | Commande |
|---|---|
| Nouveau sujet sans lien avec le précédent | `/clear` (repart de zéro, le plus économe) |
| Même tâche, conversation longue (50-70 % de contexte) | `/compact`, tu peux préciser quoi garder : `/compact garde les décisions sur le design` |
| Claude a pris une mauvaise direction il y a quelques messages | `/rewind` (ou `Échap` deux fois dans le terminal) |

**Pourquoi `/commit` fait tout d'un coup.** J'avais au départ une commande `/update` séparée qui
me demandait en fin de session « qu'est-ce qui a changé ? ». Je ne l'ai jamais lancée : un
questionnaire au moment où tu veux partir, c'est de la friction au pire moment. Alors que Claude
était là pendant toute la session, il sait ce qui a changé. Les deux ont été fusionnées : tu tapes
`/commit`, il fait la mise à jour du contexte lui-même, puis le commit.

---

## 3. Commandes et skills

**Commandes** = tu les tapes toi-même, ce sont tes rituels.

| Commande | Quand |
|---|---|
| `/prime` | début de session |
| `/commit` | fin de session |
| `/push` | juste après `/commit` |
| `/clear` `/compact` `/rewind` | voir plus haut |
| `/context` | voir ce qui remplit ta fenêtre de contexte |
| `/usage` | voir où tu en es de tes limites 5 h et 7 jours |
| `/model` | changer de modèle (et de niveau de réflexion) |
| `/mcp` | voir et couper les MCP branchés |
| `/doctor` | quand quelque chose ne marche pas comme prévu |

**Skills** = Claude les déclenche tout seul quand tu en parles. Ce sont tes process métier.

| Skill (dans ce kit) | Tu dis | Ce qu'il fait |
|---|---|---|
| `grill-me` | « grill me » | Claude t'interroge une question à la fois avant une grosse décision, avec une reco à chaque question |
| `audit-workspace` | « audit le workspace » | Bilan de santé du Jarvis : CLAUDE.md trop long, mémoire mal rangée, skills morts, fichiers lourds, secrets exposés. Rapport seulement, il ne touche à rien |
| `skill-creator` | « transforme ça en skill » | Le skill officiel d'Anthropic pour créer et tester tes propres skills |

**Comment marche un skill.** Claude ne charge au départ que le nom et la description de chaque
skill. Le corps n'est lu que quand le skill sert. Tu peux donc en avoir beaucoup sans alourdir,
mais chaque description pèse un peu : un skill qui ne sert jamais, on le supprime. **La
description décide du déclenchement** : mets-y les phrases que tu dis vraiment (« monte la vidéo »,
« fais le rapport de la semaine »), pas une définition abstraite. Avant d'en écrire un, lis
`codex/GUIDE-ecriture-skills.md`.

**À quoi ressemblent les miens.** J'en ai environ 25, tous nés de la règle de la 2e fois :
résumé d'une vidéo YouTube ou d'un Reel à partir d'un lien, rapport de stats hebdo écrit dans un
Google Sheet, montage vidéo automatique, fabrication de presets de synthé, tri de plugins audio
avant achat, récupération de fichiers Drive disparus. Chaque fois que je refais un truc à la main,
il finit en skill.

---

## 4. La fenêtre de contexte

**Claude n'a aucune mémoire entre deux messages.** À chaque message que tu envoies, toute la
conversation lui est renvoyée depuis le début : CLAUDE.md, l'index mémoire, chacun de tes
messages, chacune de ses réponses, et surtout **chaque résultat d'outil** (fichier lu, commande
lancée, page web). Le cache rend cette relecture moins chère, mais deux choses restent vraies :

- **une conversation longue coûte plus cher à chaque tour**, même pour une question d'une ligne ;
- **Claude devient moins précis** : il se noie dans tout ce qui précède.

**Ce qui remplit la fenêtre, ce ne sont pas tes messages, ce sont les résultats d'outils.** Un
gros fichier lu en entier, un log de 2 000 lignes, des captures d'écran, une page web pilotée au
navigateur. `/context` te montre la répartition exacte.

| Remplissage | Quoi faire |
|---|---|
| moins de 50 % | rien, tu bosses |
| 50 à 70 % | `/compact` si la tâche continue, `/clear` si elle est finie |
| plus de 70 % | la qualité baisse, et la compaction automatique peut tomber au mauvais moment |

Pour garder la fenêtre petite :

- **Pointe un fichier au lieu de le coller.** « Regarde `src/app.py` » plutôt que 300 lignes collées.
- **Demande une partie** : « lis seulement la fonction X ».
- **Sous-agent pour les recherches qui crachent beaucoup** : il fouille de son côté, seul son
  résumé revient dans ta conversation.
- **Connecteur ou API plutôt que navigateur.** Lire un Google Sheet par captures d'écran coûte
  des dizaines de fois plus cher que de le lire par l'API, et c'est moins fiable.
- **Ne relis pas ce qui a déjà été lu.** C'est une règle de CLAUDE.md.

---

## 5. Le budget : tokens, modèles, limites

**Les limites.** Avec un abonnement Pro ou Max, tu as deux compteurs : une fenêtre glissante de
**5 heures** et un plafond **sur 7 jours**. `/usage` les affiche. La barre d'état du kit
(`extras/statusline.py`) les met en permanence sous tes yeux, avec le modèle actif et le
remplissage du contexte :

```
Opus 5.5 | Ctx 74k/200k 37% | 5h 42% | 7j 18%
```

**Nos vrais chiffres** (calculés sur nos journaux de sessions, semaines complètes de nov.-déc. 2026) :

| Semaine | Appels | Tokens relus (cache) | Tokens écrits par Claude | Part d'Opus |
|---|---|---|---|---|
| S45 | 544 | 108 M | 0,6 M | 99 % |
| S46 | 324 | 59 M | 0,3 M | 95 % |
| S47 | 407 | 60 M | 0,4 M | 77 % |
| S48 | 412 | 71 M | 0,5 M | 99 % |
| S49 | 446 | 75 M | 0,5 M | 97 % |

Ce que ça dit :

- **Ce qui coûte, ce n'est pas ce que Claude écrit, c'est ce qu'il relit.** Plus de 99 % des
  tokens sont de la relecture de conversation. C'est pour ça que `/clear` et `/compact` sont les
  deux leviers les plus puissants, loin devant « réponds court ».
- **En moyenne, chaque appel relit 150 000 à 200 000 tokens.** Nos sessions sont longues, souvent
  trop. Fais mieux que nous : coupe plus tôt.
- **On ne respecte pas toujours notre propre règle Sonnet/Opus.** La règle est la bonne, c'est
  l'application qui flanche. D'où l'intérêt de mettre Sonnet par défaut dans le projet (le kit
  le fait) et de ne passer sur Opus qu'exprès.

**Quel modèle pour quoi.**

| Modèle | Pour | Exemples |
|---|---|---|
| **Sonnet** | exécuter | lancer un skill, `/commit`, une manip, une question simple, une tâche bien définie |
| **Opus** | réfléchir | architecture d'un projet, bug tordu, décision stratégique, création qui demande du goût |
| **Haiku** | le mécanique en masse | sous-agents qui trient, résument ou renomment en parallèle |

Claude te signale quand le modèle est mal choisi (« Sonnet suffit ici » / « cette tâche vaut
Opus »), c'est une règle de CLAUDE.md. C'est toi qui switches avec `/model`. Le **niveau de
réflexion** (effort) suit la même logique : plus il est haut, plus Claude pense avant de répondre,
plus ça coûte. On le monte pour un problème dur, pas pour exécuter.

**Ce qui nous a fait cramer le plus de tokens, par ordre d'importance :**

1. Les sessions qui enchaînent plusieurs sujets sans `/clear`.
2. Le navigateur et les captures d'écran pour lire des données (Sheet, Drive, site).
3. Les lots lancés sans test qu'il a fallu refaire en entier.
4. Claude parti de travers qu'on laisse finir au lieu de l'interrompre.
5. Trop de MCP et de plugins branchés « au cas où » (ils pèsent sur chaque message).

**Quand tu touches la limite** : Claude Code peut puiser un petit crédit sur ta limite
hebdomadaire pour finir la tâche en cours au lieu de la laisser à moitié, et l'app desktop a une
option pour reprendre toute seule quand la fenêtre se réinitialise.

---

## 6. La mémoire qui tient dans la durée

### CLAUDE.md, la fondation

Chargé à chaque message. Ce qui va dedans : qui tu es, comment Claude doit t'aider, les règles
d'économie de tokens, la posture d'expert, l'auto-amélioration, la structure du workspace, tes
conventions techniques. Ce qui ne va **pas** dedans : du savoir métier détaillé (codex), la liste
de tes skills (Claude Code l'injecte déjà tout seul, la recopier = la payer deux fois).

- **Moins de 200 lignes.** Au-delà, les règles se contredisent et les réponses deviennent
  irrégulières.
- **Du concret, jamais du vague.** « Code proprement » ne veut rien dire.
- **Si tu dois répéter une consigne deux fois, elle va dans CLAUDE.md.**

### La mémoire automatique

Claude Code garde une mémoire par projet dans `~/.claude/projects/<ton-workspace>/memory/` : un
fichier par souvenir, et un index `MEMORY.md` chargé à chaque session. Quatre types : qui tu es
(user), comment tu veux qu'il bosse (feedback), l'état de tes projets (project), où trouver les
choses (reference). **Claude l'écrit lui-même** quand il apprend quelque chose de durable.

- **Une mémoire absente de l'index n'est jamais relue.** `audit-workspace` le vérifie.
- **Une ligne d'index = moins de 150 caractères.** Chez moi l'index a fini plus lourd que
  CLAUDE.md (près de 5 000 tokens à chaque message) parce que les lignes s'allongeaient au fil des
  mises à jour. Le détail va dans le fichier du souvenir, pas dans l'index.
- Elle vit **hors du repo** : `/push` ne la sauvegarde pas. Prévois une copie à part.

### HISTORY.md, le journal

Écrit par `/commit`, lu par `/prime`. **3 dates maximum**, la plus récente en haut, le reste part
dans `history-archive.md` (jamais chargé). On y met ce qu'un Claude futur ne pourrait pas
deviner : les décisions **et leur raison**, les chiffres mesurés, les pièges et leur correctif, ce
qui reste à faire. Pas d'entrée pour une session mineure.

### Les codex, la mémoire de pro

Un fichier par domaine dans `livrables/<domaine>/CODEX-<sujet>.md` (dev, montage, musique,
business...). On y met **uniquement ce que Claude ne saurait pas sans lui** : une technique qui a
marché sur le terrain, un réglage mesuré, un piège vécu, un arbitrage tranché. Pas de cours
théorique, il les connaît déjà.

- **Quand tu envoies un tuto ou une ressource**, Claude en extrait les pépites durables dans le codex.
- **Un domaine peut avoir plusieurs codex** dès que deux sujets n'ont plus rien à voir (stratégie
  vs technique, concept vs pratique d'un outil). Un codex fourre-tout devient illisible.
- **Le routeur** (`.claude/hooks/codex-router.py`) automatise le réflexe : à chaque message, il
  cherche des mots-clés et, s'il reconnaît un domaine, rappelle à Claude de lire le bon codex
  avant de répondre. Environ 30 tokens, seulement quand ça matche. Ajouter un domaine = une ligne.

### OBJECTIFS.md, le garde-fou (optionnel)

Un seul objectif actif, découpé en jalons datés. À chaque `/prime`, si un jalon est dépassé sans
être atteint, Claude le dit **une seule fois**, factuellement, propose de réviser l'objectif ou
d'agir, puis note la date et **n'en reparle plus**. Les autres objectifs sont en veille, visibles
mais muets. Pourquoi « une seule fois » : un système qui relance à chaque session devient du bruit
qu'on apprend à ignorer en une semaine.

### MEMO.md, ton antisèche

Pour toi, pas pour Claude (jamais chargé). Chaque commande et skill, à quoi il sert, quand tu
l'utilises. Claude le tient à jour quand il crée un skill.

---

## 7. Faire bien travailler Claude

- **Posture d'expert.** Sur chaque projet, Claude pense comme un pro du domaine et propose de
  lui-même les meilleures idées avant d'implémenter. On valide ensemble, puis il fait.
- **Mode Plan** (`Shift+Tab` dans le terminal, ou le sélecteur de mode dans l'extension) dès
  qu'une tâche dépasse 2-3 étapes : il écrit son plan, tu valides, il exécute.
- **`grill-me` pour les décisions floues** : architecture d'un outil, choix stratégique, nouveau
  projet. Il te pose une question à la fois avec sa reco, jusqu'à ce qu'il ne reste aucun angle
  mort. C'est l'outil qui m'a évité le plus de mauvaises directions.
- **Une référence plutôt qu'un adjectif.** « Comme ce site / cette vidéo » marche dix fois mieux
  que « fais un truc stylé ».
- **Valider petit avant de lancer gros.** 1 à 3 cas réels, tu regardes les sorties, puis le lot.
- **Preuve avant/après.** Pour changer d'outil ou de méthode, demande 3 à 5 exemples côte à côte,
  pas juste un tableau de chiffres.
- **Challenge le premier résultat** : « pas assez bien, voilà pourquoi, refais beaucoup mieux ».
- **Demande-lui de vérifier son travail** contre ta demande avant de dire « fini ».
- **Pas de flagornerie.** Avant de valider une idée importante : « qu'est-ce qui pourrait faire
  échouer ça ? ».
- **Règle de la 2e fois.** La 2e fois qu'une manip revient, ne demande plus la manip, demande
  l'outil qui la fait. Une heure la première fois, zéro ensuite. Mes outils vivent dans
  `tools/<outil>/` avec leur propre `venv` et un README qui sert de carte.
- **Sous-agents en parallèle** pour les lots indépendants : « utilise 5 sous-agents pour traiter
  ces 20 fichiers ». Mais chaque sous-agent repart à froid : n'en lance pas pour une tâche simple.

---

## 8. Laisser Claude bosser pendant que tu n'es pas là

Le cas : tu lances une grosse tâche (construire un outil, traiter 200 fichiers) et tu pars. Au
bout de quelques minutes sans toucher au clavier, le Mac se met en veille et **tout s'arrête** :
Claude Code, les scripts, le réseau. Tu reviens 3 h plus tard, rien n'a avancé.

**`/caffeine`** (commande du kit) empêche cette mise en veille. Sur Mac elle utilise
`caffeinate`, intégré au système. **Sous Windows**, elle lance un petit script PowerShell du kit
(`.claude/scripts/anti-veille.ps1`) qui demande à Windows de ne pas s'endormir tant qu'il tourne :
rien à installer. Ce qu'elle ne fait **pas** : réveiller un ordi déjà endormi.

| Tu veux | Tu fais |
|---|---|
| Partir pendant que Claude bosse | `/caffeine 3h`, chargeur branché. `/caffeine stop` en revenant |
| Fermer le capot quand même | **Windows** : réglage « fermeture du capot → Ne rien faire » sur secteur (`/caffeine` te le montre). **Mac** : impossible sans écran externe |
| Qu'un script long ne soit pas coupé | sur Mac, Claude le préfixe tout seul par `caffeinate -i` (règle de CLAUDE.md) ; sous Windows, `/caffeine` avec la durée du run |

**La recette du build autonome** (celle que j'utilise pour construire un outil pendant mon absence) :

1. **`grill-me` d'abord**, jusqu'à ce qu'il ne reste aucune question ouverte. Claude seul ne peut
   pas te demander ton avis : tout doit être tranché avant.
2. Claude écrit le plan ou la spec dans un fichier, tu le valides.
3. **Mode qui n'attend pas ta validation à chaque commande** (mode auto, via `Shift+Tab` ou le
   sélecteur de mode). Sinon il bloque sur la première autorisation et t'attend pendant 3 h.
4. `/caffeine 4h`, chargeur branché. Tu pars.
5. Au retour : tu relis le résultat **avant** de valider quoi que ce soit.

**Pour une tâche qui doit tourner ordi éteint** (publication programmée, veille hebdo), aucune
astuce locale ne suffit : il faut le cloud (tâches planifiées de claude.ai, ou un serveur).

---

## 9. Fiable sur le long terme

- **Git est ta machine à remonter le temps.** `/commit` + `/push` à chaque fin de session, sur un
  repo GitHub **privé** (il contient ta vie). Si une session casse un fichier, tu reviens en arrière.
- **`git add` fichier par fichier, jamais `git add -A`** : c'est comme ça qu'un secret part sur
  GitHub. `/commit` le fait pour toi et vérifie qu'aucun `.env` n'est embarqué.
- **Secrets dans `.env`, listé dans `.gitignore`.** Une clé commitée par erreur reste dans
  l'historique même après suppression : il faut **changer la clé**, pas juste effacer le fichier.
- **Ce qui vit hors du repo** (mémoire automatique, dossiers qui contiennent des clés) n'est pas
  sauvegardé par `/push`. Chez moi, une sauvegarde chiffrée part chaque dimanche sur le Drive.
- **Pas de gros médias dans Git** (vidéos, audio, exports).
- **Entretien :**
  - `audit-workspace` une fois par mois ;
  - `claude update` de temps en temps : **la CLI du terminal et l'extension VS Code ne se mettent
    pas à jour ensemble**, la mienne avait 100 versions de retard ;
  - à chaque nouveau modèle, `/doctor prompt-audit` relit ton CLAUDE.md et tes skills et signale
    les instructions écrites pour un ancien modèle ;
  - coupe ce qui ne sert pas : skills, MCP (`/mcp`), plugins synchronisés depuis claude.ai
    (`"syncClaudeAiPlugins": false` dans tes réglages si tu en vois apparaître que tu n'utilises pas).
- **Ménage après livraison** : une fois un livrable vérifié là où il doit être, Claude supprime le
  local régénérable (fichiers de travail, doublons) et garde ce qui a coûté (résultats d'API, jeux
  de test).

---

## 10. Spécial VS Code

- Le panneau de l'extension et `claude` lancé dans le terminal intégré lisent **le même dossier
  `.claude/`** : mêmes commandes, mêmes skills, même mémoire. Utilise celui que tu préfères.
- **Sélectionne le bout de code qui compte** avant de poser ta question : l'extension l'envoie à
  Claude. Mieux que coller tout le fichier.
- La barre d'état (contexte + limites) s'affiche quand Claude Code tourne dans le terminal. Dans
  le panneau, tape `/context` et `/usage`.
- L'extension se met à jour avec VS Code, la CLI non : `claude update` dans le terminal.

**Sous Windows :**

- Claude Code lance ses commandes dans **Git Bash** : les commandes du kit (`git`, `grep`, `du`)
  marchent telles quelles.
- **Python s'appelle `python`** (ou `py`), pas `python3`. Le hook et la barre d'état du kit sont
  réglés comme ça à l'install.
- Ta mémoire automatique est dans `C:\Users\<toi>\.claude\projects\<ton-workspace>\memory\`.
- Fins de ligne : si Git t'affiche des fichiers modifiés que tu n'as pas touchés, c'est le
  CRLF/LF. `git config core.autocrlf true` règle ça une fois pour toutes.

---

## 11. Les erreurs qu'on a faites (saute-les)

| Erreur | Ce qu'on en a tiré |
|---|---|
| Une commande `/update` de fin de session, jamais lancée | Fusionnée dans `/commit` : Claude fait la mise à jour seul, sans questionnaire |
| La liste des skills recopiée dans CLAUDE.md | Supprimée : Claude Code l'injecte déjà, on la payait deux fois |
| Un index mémoire qui gonfle plus que CLAUDE.md | Lignes d'index courtes, le détail dans le fichier du souvenir |
| Des plugins et skills synchronisés depuis claude.ai : 7 vieilles copies et 10 MCP jamais connectés | Synchro coupée, on n'active que ce qui sert |
| La CLI restée 100 versions derrière l'extension | `claude update` de temps en temps |
| Un codex fourre-tout | Séparé en plusieurs codex dès que les sujets divergent |
| Un garde-fou d'objectifs qui relançait à chaque session | Constat unique : une fois, puis silence |
| Des lots lancés sans test, à refaire en entier | Toujours 1 à 3 cas validés avant le lot |
| Lire un Google Sheet au navigateur | Connecteur ou API : moins cher et plus fiable |
| Une base d'exemples nourrie avec les sorties de l'IA elle-même (79 % au bout de quelques semaines) | La qualité baisse en boucle : une base d'exemples ne contient que du réel validé |
| Des sessions de 150 000 tokens par appel | Toujours en cours : `/clear` plus tôt |
