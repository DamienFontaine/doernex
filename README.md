# doernex

Bibliothèque Python modulaire et extensible fournissant des outils déterministes d'ingénierie logicielle.

La spécification fonctionnelle et technique de référence se trouve dans [`docs/specifications.md`](docs/specifications.md).

## Configuration DevTool

Le fichier préparatoire [`docs/devtool/config.toml`](docs/devtool/config.toml) (destiné à devenir `.devtool/project.toml`) déclare la configuration DevTool du dépôt en s'appuyant sur les sections documentées dans [`docs/devtool/guide-utilisateur.md`](docs/devtool/guide-utilisateur.md) :

- **`[context]`** : référence `README.md` et `docs/specifications.md` comme documents de contexte (`documents`).
- **`[commands]`** : déclare les contrôles `format` (`uv run --locked ruff format --check .`) et `test` (`uv run --locked pytest -q`), prévus pour la stack Python cible.
- **`[workflow]`** : définit le workflow par défaut sur `feature` (`default = "feature"`).

Ces commandes ne seront exécutables qu'après la mise en place de l'environnement Python (Sprint 0), la copie du fichier vers `.devtool/project.toml` et la confirmation via `devtool project confirm-commands`.
