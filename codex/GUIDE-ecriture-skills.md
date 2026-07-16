# Guide d'écriture des skills

> Doctrine pour écrire et refondre des skills Claude Code. Adapté de `writing-great-skills` de Matt Pocock (l'auteur du grill-me original).
> Référence externe : non chargée en contexte. À lire AVANT de créer ou refondre un skill, et comme grille d'audit pour `audit-workspace`.
> Les **termes en gras** sont des *leading words* : des mots précis à réutiliser tels quels (souvent en anglais, car ancrés dans le pré-entraînement du modèle).

---

## Le principe racine : Predictability

Un skill existe pour **arracher du déterminisme à un système stochastique**. La vertu racine n'est pas la qualité de la sortie, c'est la **prédictibilité du process** : l'agent suit le même *chemin* à chaque run (un skill de brainstorm doit prédictiblement diverger, ses tokens varient, son comportement non). Coût et maintenabilité sont des symptômes de cette vertu, pas des rivaux. Chaque levier ci-dessous sert la prédictibilité.

---

## 1. Invocation : les deux coûts

Deux choix, deux coûts opposés :

- **Model-invoked** : le skill garde son `description`. L'agent peut le déclencher seul, et d'autres skills peuvent l'atteindre. Prix : un **context load** permanent (la description est dans la fenêtre à chaque tour). Mécanique : pas de `disable-model-invocation`, description avec triggers riches ("Déclencher sur : ...").
- **User-invoked** : `disable-model-invocation: true`. Description retirée de la portée de l'agent, seul l’utilisateur peut le lancer en tapant son nom. **Zéro context load**, mais coûte du **cognitive load** : l’utilisateur devient l'index qui doit se souvenir que le skill existe.

**Règle** : model-invoked seulement si l'agent doit l'atteindre seul (ou qu'un autre skill doit). S'il ne se déclenche qu'à la main → user-invoked, on ne paie aucun context load.

Quand les skills user-invoked se multiplient au-delà de ce que l’utilisateur retient, la cure est un **router skill** : un skill user-invoked qui nomme les autres et quand les utiliser. (Notre `MEMO.md` joue déjà ce rôle d'index humain.)

---

## 2. Écrire la description

La description fait deux jobs : dire ce qu'est le skill, et lister les **branches** qui doivent le déclencher. Chaque mot coûte du context load, donc élagage encore plus dur que le corps :

- **Front-load le mot-clé du skill** : la description est là où il fait son travail d'invocation.
- **Un trigger par branche.** Des synonymes qui renomment une seule branche = **duplication** ("monter les vidéos … fais le montage" = une branche écrite deux fois). Garder seulement les branches réellement distinctes.
- **Couper l'identité déjà dans le corps.** La description = triggers, plus une clause "quand un autre skill a besoin de …" si pertinent.

---

## 3. Information hierarchy : où placer chaque contenu

Un skill mélange deux types de contenu : **steps** (actions ordonnées) et **reference** (définitions, règles, faits). L'échelle, du plus immédiat au moins :

1. **Step in-skill** (dans SKILL.md) : ce que l'agent fait, dans l'ordre. Chaque step finit sur un **completion criterion** (voir §5).
2. **Reference in-skill** : une définition/règle/fait consulté à la demande. Souvent un jeu plat de pairs légitime (toutes les règles d'un check sur un même barreau) : c'est bien, pas un défaut.
3. **Reference externe** : reference poussée hors de SKILL.md dans un fichier séparé, atteinte par un **context pointer**, chargée seulement quand le pointeur se déclenche. (Ce guide EST une reference externe.)

Trop peu poussé vers le bas → le haut gonfle. Trop poussé → on cache ce dont l'agent a besoin. Cette tension est toute la décision.

**Progressive disclosure** = le mouvement vers le bas de l'échelle (sortir de SKILL.md vers un fichier lié) pour garder le haut lisible. Test le plus propre : **inline ce dont toute branche a besoin, pousse derrière un pointeur ce que seules certaines branches atteignent.** Le *wording* d'un context pointer (pas sa cible) décide quand et avec quelle fiabilité l'agent atteint le contenu.

**Co-location** : une fois qu'un contenu a sa place, garder définition + règles + caveats d'un concept sous UN même titre, pas éparpillés. Lire une partie amène ses voisines.

---

## 4. Quand découper un skill

**Granularity** = à quel point on divise. Chaque coupe dépense un des deux loads, donc couper seulement si ça le vaut :

- **Par invocation** : sortir un skill model-invoked quand tu as un **leading word** distinct qui doit le déclencher seul (un mot que tu utilises vraiment dans tes prompts). Tu paies un context load pour la nouvelle description toujours chargée.
- **Par séquence** : découper une suite de steps quand les steps encore à venir (**post-completion steps**) tentent l'agent de bâcler celui d'avant (**premature completion**). Les garder hors de vue pousse à plus de **legwork** sur la tâche courante.

---

## 5. Completion criterion et legwork

Le **completion criterion** = la condition qui dit à l'agent qu'une unité de travail est finie. Deux propriétés en font un levier :

- **Clarté** (l'agent distingue-t-il fini de pas-fini ?) : résiste à la **premature completion**. Un critère flou ("compréhension atteinte") laisse l'agent se déclarer fini et filer. Le rendre *checkable*.
- **Exigence** (combien il demande) : règle le **legwork** (le boulot que l'agent fait dans une step : lire, explorer, creuser). "Chaque preset trié, gardé ou jeté" force le travail là où "produire une liste" ne le fait pas. Rendre *exhaustif* quand ça compte ("chaque X couvert", pas "un aperçu de X").

Les meilleurs critères sont à la fois checkables et exhaustifs. Ça vaut aussi pour un skill 100% reference : "chaque règle appliquée" borne le travail comme "chaque step faite".

---

## 6. Leading words

Un **leading word** (Leitwort) est un concept compact déjà présent dans le pré-entraînement du modèle, avec lequel l'agent pense pendant qu'il exécute le skill (ex : *lesson*, *fog of war*, *tracer bullets*, *red/green*, *tight loop*). Répété comme *token* (jamais comme phrase), il accumule une définition distribuée et ancre toute une région de comportement en un minimum de tokens, en recrutant des priors que le modèle a déjà.

Il sert la prédictibilité deux fois :
- **Dans le corps**, il ancre l'*exécution* : l'agent reprend le même comportement chaque fois que le mot apparaît.
- **Dans la description**, il ancre l'*invocation* : quand le même mot vit dans tes prompts, docs et code, l'agent lie ce langage partagé au skill et le déclenche plus fiablement.

**Réflexe** : chasser les passages à *collapse*. Un triptyque énoncé à trois endroits (duplication), une phrase qui gesticule autour d'une idée → un seul token. Exemples : "rapide, déterministe, léger" → *tight* ; "une boucle en laquelle tu crois" → *red* (état binaire observable). Tu gagnes deux fois : moins de tokens ET un meilleur crochet.

Inventer son propre mot marche *si* on le définit clairement, mais un mot inventé ne recrute aucun prior : tu paies en tokens de définition ce qu'un mot pré-entraîné donne gratis. Chercher un mot existant d'abord.

---

## 7. Élagage (pruning)

- **Single source of truth** : chaque sens vit à UN seul endroit faisant autorité. Changer le comportement = une édition à un endroit.
- **Relevance** : chaque ligne porte-t-elle encore sur ce que fait le skill ? Une ligne perd sa pertinence en n'ayant jamais porté (exposition pure) ou en devenant stale.
- **Chasse aux no-ops** phrase par phrase (pas ligne par ligne) : quand une phrase échoue au test no-op, supprimer la phrase entière, pas rogner des mots. Être agressif : la plupart de la prose qui échoue doit disparaître, pas être réécrite.

---

## 8. Failure modes (grille de diagnostic)

Utiliser pour diagnostiquer un skill qui déraille :

- **Premature completion** : finir une step avant qu'elle soit vraiment faite, l'attention glissant vers *être fini*. Défense, dans l'ordre : d'abord aiguiser le completion criterion (cheap, local) ; seulement s'il est irréductiblement flou ET que tu observes la précipitation, cacher les post-completion steps en découpant.
- **Duplication** : le même sens à plus d'un endroit. Coûte maintenance + tokens, et gonfle la prominence d'un sens au-delà de son rang réel.
- **Sediment** : couches obsolètes qui s'accumulent parce qu'ajouter semble sûr et retirer risqué. Le sort par défaut de tout skill sans discipline d'élagage.
- **Sprawl** : skill simplement trop long, même si chaque ligne est vive et unique. La cure = l'échelle : disclose la reference derrière des pointeurs, découpe par branche/séquence.
- **No-op** : une ligne que le modèle obéit déjà par défaut, tu paies du load pour ne rien dire. Test : ça change le comportement vs le défaut ? Un leading word trop faible (*be thorough* alors que l'agent l'est déjà) est un no-op ; le fix est un mot plus fort (*relentless*), pas une autre technique.

---

## Glossaire condensé

*Predictability* — même *process* à chaque run, pas même sortie. La vertu racine.
*Model-invoked* — garde sa description, l'agent + l'humain peuvent l'atteindre. Paie du context load.
*User-invoked* — description retirée, seul l'humain l'atteint. Zéro context load, coûte du cognitive load.
*Context load* — coût permanent d'une description sur la fenêtre (tokens + attention).
*Cognitive load* — ce que l'humain doit retenir (quels skills existent, quand les appeler). Prix de l'agentivité humaine, pas à minimiser à zéro.
*Router skill* — skill user-invoked qui pointe vers les autres. Cure du cognitive load.
*Context pointer* — référence en contexte qui nomme un contenu hors-contexte + la condition pour l'atteindre. Son wording décide de la fiabilité.
*Branch* — une façon distincte dont un skill peut être invoqué ; différents runs prennent différents chemins.
*Step* — action ordonnée que l'agent exécute. Finit sur un completion criterion.
*Reference* — matériel consulté à la demande (définitions, faits, règles).
*Completion criterion* — condition qui dit qu'une unité de travail est finie. Checkable + exhaustive = fort.
*Legwork* — le boulot que l'agent fait dans une step (lire, explorer, creuser). Monté par un leading word exigeant ou un critère exhaustif.
*Leading word* — concept pré-entraîné, répété comme token, qui ancre un comportement en peu de tokens.
*Progressive disclosure* — sortir de la reference vers un fichier lié pour garder le haut lisible.
*Co-location* — garder définition + règles + caveats d'un concept ensemble.
*Single source of truth* — chaque sens à un seul endroit faisant autorité.
