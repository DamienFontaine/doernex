"""Identifier l’hébergement Git avant de sélectionner la configuration CI."""

import re
import subprocess
import sys
from urllib.parse import urlsplit


def main() -> int:
    try:
        result = subprocess.run(
            ["git", "remote", "get-url", "origin"],
            capture_output=True,
            text=True,
            check=False,
        )
    except FileNotFoundError:
        print("Git est introuvable.", file=sys.stderr)
        return 2

    if result.returncode != 0:
        print("Impossible de déterminer l’origine du dépôt Git.", file=sys.stderr)
        return 2

    origin = result.stdout.strip()
    scp_style = re.match(r"^[^/@:]+@([^/:]+):", origin)
    hostname = scp_style.group(1).lower() if scp_style else urlsplit(origin).hostname

    if not hostname:
        print("L’origine ne fournit aucun nom d’hôte identifiable.", file=sys.stderr)
        return 2

    print(f"Hébergement Git détecté : {hostname}")

    if hostname == "github.com":
        print("Plateforme confirmée : GitHub. GitHub Actions convient.")
        return 0

    print(
        "Plateforme CI à déterminer pour cet hébergement.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
