#!/usr/bin/env python3
"""Routeur de codex : hook UserPromptSubmit.

Lit chaque message, repère le ou les domaines concernés par mots-clés, et rappelle à Claude de
lire le codex correspondant AVANT de répondre. Coût : ~30 tokens, seulement quand un domaine est
détecté. Silencieux sinon.

Ajouter un domaine = une entrée dans ROUTES. Les mots-clés s'écrivent en minuscules et SANS
accents (le message est normalisé avant la recherche). \b = début ou fin de mot.
"""

import json
import re
import sys
import unicodedata

# (chemin du codex, ce qu'il contient, mots-clés déclencheurs en regex)
ROUTES = [
    (
        "livrables/claude-code/CODEX-claude-code.md",
        "commandes, contexte, skills, hooks, sous-agents, réglages",
        r"claude ?code|\bskills?\b|sous-?agent|subagent|settings\.json|\bhooks?\b|"
        r"mode plan|\bcompact\b|\bcontexte\b|\bcodex\b|\bmcp\b",
    ),
    # Exemple à dupliquer pour chacun de tes domaines :
    # (
    #     "livrables/video/CODEX-montage.md",
    #     "pipeline montage, réglages d'export, pièges ffmpeg",
    #     r"montage|ffmpeg|\bexport\b|sous-?titre|\b9:16\b",
    # ),
]

MAX_CODEX = 2  # au-delà, le rappel devient du bruit


def strip_accents(s: str) -> str:
    return "".join(
        c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn"
    )


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return
    prompt = strip_accents(str(payload.get("prompt", ""))).lower()
    if not prompt:
        return

    hits = [(path, what) for path, what, pat in ROUTES if re.search(pat, prompt)]
    if not hits:
        return

    lines = [f"- `{path}` ({what})" for path, what in hits[:MAX_CODEX]]
    context = (
        "Réflexe CODEX (routeur automatique) : ce message touche un domaine couvert. "
        "Lis le(s) codex ci-dessous AVANT de répondre, et alimente-le si la session "
        "produit une pépite durable (technique de terrain, chiffre mesuré, piège vécu, "
        "arbitrage tranché) :\n" + "\n".join(lines)
    )
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "UserPromptSubmit",
                    "additionalContext": context,
                }
            }
        )
    )


if __name__ == "__main__":
    main()
