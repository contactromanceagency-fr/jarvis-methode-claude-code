#!/usr/bin/env python3
"""Barre d'état Claude Code : modèle actif, contexte utilisé, limites 5 h et 7 jours.

Exemple : Opus 5.5 | Ctx 74k/200k 37% | 5h 42% | 7j 18%
Les limites n'apparaissent qu'avec un abonnement Pro/Max.
"""

import json
import sys


def main() -> None:
    try:
        d = json.load(sys.stdin)
    except Exception:
        print("Ctx -")
        return

    parts = []

    model = (d.get("model") or {}).get("display_name")
    if model:
        parts.append(model)

    cw = d.get("context_window") or {}
    used, size, pct = (
        cw.get("total_input_tokens"),
        cw.get("context_window_size"),
        cw.get("used_percentage"),
    )
    if pct is not None and size:
        parts.append(f"Ctx {(used or 0) / 1000:.0f}k/{size / 1000:.0f}k {pct:.0f}%")
    else:
        parts.append("Ctx -")

    limits = d.get("rate_limits") or {}
    for key, label in (("five_hour", "5h"), ("seven_day", "7j")):
        p = (limits.get(key) or {}).get("used_percentage")
        if p is not None:
            parts.append(f"{label} {p:.0f}%")

    print(" | ".join(parts))


if __name__ == "__main__":
    main()
