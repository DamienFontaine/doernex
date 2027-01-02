# doernex

Bibliothèque Python modulaire et extensible fournissant des outils déterministes d’ingénierie logicielle.

Le Sprint 0 établit les fondations du package installable, les frontières de l’architecture hexagonale et les contrôles qualité. Voir [l’architecture](docs/architecture.md) et les [notes de version](CHANGELOG.md).

## Installation en développement

Prérequis

- Python 3.12 ou version ultérieure.
- uv installé et disponible dans le terminal.
- Git pour récupérer le dépôt.

Depuis la racine du dépôt, synchroniser les dépendances et installer le package en mode développement.

```sh
uv sync --locked
```

Vérifier l’import du package installé.

```sh
uv run --locked python -c "import doernex"
```

## Validation

Exécuter les contrôles depuis la racine du dépôt.

```sh
uv run --locked ruff format --check .
uv run --locked ruff check .
uv run --locked mypy src
uv run --locked pytest -q
```

Pour appliquer le formatage Ruff aux fichiers Python, utiliser `uv run --locked ruff format .`.

Les tests couvrent les imports, les frontières de dépendances et l’installation de la distribution dans un environnement isolé. La configuration CI prévoit une exécution sous Windows et Linux.

## Construction

Construire les distributions du package.

```sh
uv build
```

Les fichiers produits sont placés dans `dist/`.

## Structure du package

```text
src/doernex/
├── domain/                 # Modèles et règles métier
├── application/
│   ├── use_cases/          # Cas d’utilisation
│   └── ports/              # Contrats de l’application
├── adapters/
│   ├── inbound/            # Emplacement des interfaces SDK, CLI et MCP
│   └── outbound/           # Emplacement des adaptateurs de ressources
├── core/                   # Éléments communs
├── registry/               # Emplacement du registre des capacités
└── bootstrap/              # Composition des dépendances
```

Les composants du Sprint 0 contiennent les initialisations nécessaires à ces frontières. Les interfaces fonctionnelles seront ajoutées dans les sprints suivants.

Les tests sont répartis entre `tests/unit/` et `tests/integration/`. Les documents de référence se trouvent dans `docs/`.

## Configuration DevTool

Le fichier préparatoire [`docs/devtool/project.toml`](docs/devtool/project.toml) contient la configuration DevTool du dépôt.

- `[context]` déclare les documents de contexte.
- `[commands]` définit les contrôles `format` et `test`, exécutés avec les dépendances verrouillées.
- `[workflow]` définit `feature` comme workflow par défaut.

Après la synchronisation Python, activer la configuration en copiant le fichier préparatoire vers `.devtool/project.toml`. Créer le répertoire `.devtool/` si nécessaire et vérifier toute configuration existante avant de la remplacer.

Confirmer ensuite les commandes avec DevTool.

```sh
devtool project confirm-commands
```

Pour les conventions de développement et de versionnement, consulter [le guide de pilotage](docs/specifications/pilotage.md).
