# /caffeine

> Garder l'ordi éveillé pendant que Claude bosse seul (l'utilisateur s'absente, un lot tourne).
> Usage : `/caffeine 3h`, `/caffeine 90min`, `/caffeine stop`, `/caffeine` (= 3h).

Argument reçu : $ARGUMENTS

Convertir la durée en secondes (défaut 3 h = 10800 ; accepter `3h`, `90min`, `2h30`). Détecter
l'OS (`uname` répond `Darwin` sur Mac ; sous Windows, `$OS` vaut `Windows_NT` ou `uname` contient
`MINGW`/`MSYS`).

---

## Windows

Script du workspace : `.claude/scripts/anti-veille.ps1` (même principe que `caffeinate -i` :
il bloque la veille par inactivité tant qu'il tourne, rien à installer).

### Lancer

```bash
powershell.exe -NoProfile -Command "Start-Process powershell -WindowStyle Hidden -ArgumentList '-NoProfile','-ExecutionPolicy','Bypass','-File','<chemin absolu Windows du script>','-Secondes','<secondes>'"
```

Le chemin absolu se construit depuis le dossier du projet (ex. `C:\Users\<nom>\...\.claude\scripts\anti-veille.ps1`,
`cygpath -w` le donne depuis Git Bash).

Vérifier qu'il tourne :

```bash
powershell.exe -NoProfile -Command "Get-CimInstance Win32_Process -Filter \"Name='powershell.exe'\" | Where-Object CommandLine -like '*anti-veille.ps1*' | Select-Object ProcessId, CreationDate"
```

### `stop`

```bash
powershell.exe -NoProfile -Command "Get-CimInstance Win32_Process -Filter \"Name='powershell.exe'\" | Where-Object CommandLine -like '*anti-veille.ps1*' | ForEach-Object { Stop-Process -Id \$_.ProcessId }"
```

### Capot

Sous Windows, on peut **fermer le capot sans que le PC s'endorme**, uniquement sur secteur :
Paramètres → Système → Alimentation → « Actions du capot » (ou Panneau de configuration → Options
d'alimentation → « Choisir l'action qui suit la fermeture du capot ») → **Ne rien faire** pour
« Sur secteur ». Ne jamais le ranger dans un sac fermé dans cet état (il chauffe).

---

## macOS

### Lancer

```bash
nohup caffeinate -ims -t <secondes> >/dev/null 2>&1 &
```

`-i` bloque la veille par inactivité, `-m` celle du disque, `-s` la veille système (sur secteur
seulement). L'écran peut s'éteindre, ça n'arrête rien. Vérifier : `pgrep -fl "caffeinate -ims"`.
Alimentation : `pmset -g batt | head -1`.

### `stop`

`pkill -f "caffeinate -ims"` (ne touche pas aux `caffeinate -i` qui protègent un script en cours).

### Capot

Un MacBook capot rabattu s'endort quand même, sauf branché sur secteur avec un écran externe.

---

## Réponse à l'utilisateur (3 lignes max)

```
PC éveillé jusqu'à [heure de fin].
[Capot : ouvert, ou fermé seulement si le réglage « Ne rien faire sur secteur » est en place.]
[Si sur batterie : branche le chargeur.] /caffeine stop en revenant.
```

Si une session anti-veille tourne déjà et qu'aucune durée n'est donnée : dire depuis quand, et
proposer de prolonger (stop puis relance avec la nouvelle durée).

## Ce que ça ne fait pas (à rappeler une fois si l'utilisateur semble l'ignorer)

- **Ça ne réveille pas un ordi déjà en veille** : ça empêche seulement qu'il s'endorme.
- **Si Claude attend une autorisation, il attendra tout le temps de l'absence.** Pour un vrai
  travail autonome : décisions prises avant (grill-me), plan écrit, mode qui n'attend pas une
  validation à chaque commande.
- Pour une tâche qui doit tourner **ordi éteint**, il faut le cloud (tâches planifiées claude.ai,
  ou un serveur), pas une astuce locale.
