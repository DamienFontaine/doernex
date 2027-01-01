# DoerNex — Architecture

## Vue d’ensemble

DoerNex est une bibliothèque Python d’outillage déterministe pour inspecter, analyser et contrôler des projets logiciels. Elle expose ses capacités via un SDK Python, une CLI et un serveur MCP local. Elle ne pilote pas de LLM.

- Architecture hexagonale, monolithe modulaire.
- Python >= 3.12, Windows 11 et Linux.
- Résultats structurés, versionnés et traçables.
- Lecture seule par défaut, mutations soumises à approbation.

DoerNex est distribué comme package installable. Le SDK est une interface publique de premier ordre. Les plugins étendent les capacités.

## Architecture hexagonale

| Élément              | Responsabilité                                                  |
| -------------------- | --------------------------------------------------------------- |
| Domaine              | Modèles et règles métier                                        |
| Application          | Cas d’utilisation et orchestration                              |
| Ports                | Contrats entre le cœur et les interfaces ou ressources externes |
| Adaptateurs entrants | CLI, SDK et MCP                                                 |
| Adaptateurs sortants | Fichiers, stockage et outils externes                           |
| Composition          | Assemblage des dépendances                                      |

```text
CLI / SDK / MCP stdio
        |
   Ports entrants
        |
 Application + domaine
        |
   Ports sortants
        |
 Fichiers / stockage / outils
```

DoerNex fournit des capacités aux développeurs et aux systèmes agentiques. Les dépendances du code pointent vers le cœur. Le domaine reste indépendant des frameworks et des adaptateurs. Les interfaces partagent les mêmes cas d’utilisation. Utiliser pathlib pour les chemins multiplateformes.

## Domaines

| Domaine                  | Responsabilité                                     |
| ------------------------ | -------------------------------------------------- |
| Project Intelligence     | Structure, technologies et dépendances des projets |
| Code Intelligence        | Syntaxe, symboles et relations du code             |
| Change Intelligence      | Modifications et impacts                           |
| Quality Intelligence     | Analyse statique et résultats de tests             |
| Contract Intelligence    | Contrats OpenAPI et JSON Schema                    |
| Artifact Intelligence    | Rapports, exports et historique                    |
| Environment Intelligence | Environnements et prérequis                        |
| Execution Intelligence   | Opérations contrôlées et suivi                     |

## Interfaces et échanges

Le registre de commandes décrit les capacités, leurs schémas et leurs permissions. Le SDK, la CLI et MCP s’appuient sur ce registre et retournent des résultats normalisés. Les données métier sont reproductibles à entrées et état identiques.

MCP utilise uniquement le transport stdio dans le périmètre initial. REST et MCP HTTP sont différés.

Les signatures, options CLI, codes de sortie et schémas détaillés relèvent des références d’interface.

## Technologies

| Usage                    | Choix                       |
| ------------------------ | --------------------------- |
| Projet et dépendances    | uv, pyproject.toml, uv.lock |
| Construction             | uv_build                    |
| Modèles                  | Pydantic                    |
| CLI / MCP                | Typer / SDK MCP Python      |
| Typage / qualité / tests | mypy / Ruff / pytest        |
| Syntaxe / graphes        | Tree-sitter / NetworkX      |
| Stockage                 | Mémoire et SQLite           |
| Documentation            | MkDocs                      |

La couverture des langages et outils progresse de la détection vers l’analyse des relations et impacts.

## Extensibilité et données

Les plugins utilisent Python Entry Points et des contrats versionnés. Le stockage passe par un port sortant. La mémoire sert aux résultats temporaires et SQLite à l’historique facultatif et à la provenance.

Les opérations sont contrôlées. Les mutations nécessitent une approbation liée à l’opération et à l’état pertinent du projet.

## Organisation du dépôt

```text
src/doernex/
├── domain/
├── application/
│   ├── use_cases/
│   └── ports/
├── adapters/
│   ├── inbound/
│   └── outbound/
├── core/
├── registry/
└── bootstrap/
```

La racine contient aussi pyproject.toml, uv.lock, README.md, CHANGELOG.md, docs/, examples/ et tests/. Les tests peuvent être répartis entre unit/, integration/, functional/, contracts/ et fixtures/.

Structure indicative. `bootstrap` assemble les dépendances. Les composants sont ajoutés selon les besoins.

## Documentation complémentaire

Les références dédiées précisent les commandes, les contrats de données, les erreurs, les règles d’inventaire, les plugins et les procédures de développement. Les choix détaillés restent dans ces documents. Le package suit SemVer et les schémas publics sont versionnés.