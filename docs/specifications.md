# DoerNex — Spécification fonctionnelle et technique de référence

**Version :** 2.0  
**Statut :** Spécification de référence  
**Approche de développement :** Agile, itérative et incrémentale  
**Stratégie de livraison :** Une version utilisable à chaque sprint  
**Nom du produit :** DoerNex

---

# 1. Vision et objectifs

## 1.1 Vision

DoerNex est une bibliothèque Python modulaire et extensible qui fournit un ensemble d'outils déterministes d'ingénierie logicielle, utilisables aussi bien par les développeurs que par les systèmes agentiques.

DoerNex permet d'inspecter, comprendre, analyser, modifier et contrôler des projets logiciels, indépendamment de leurs langages et technologies.

Il constitue une couche d'outillage technique entre les systèmes qui prennent des décisions (développeurs, agents IA, workflows) et les environnements logiciels sur lesquels ils interviennent.

DoerNex n'est pas un agent IA ni un orchestrateur LLM. Il fournit des capacités techniques fiables, structurées, composables et contrôlées.

## 1.2 Objectifs principaux

- Fournir une boîte à outils universelle pour l'ingénierie logicielle.
- Faciliter l'analyse et la compréhension de projets existants.
- Exposer des fonctionnalités réutilisables par SDK et CLI.
- Permettre l'intégration avec des systèmes agentiques.
- Garantir des résultats structurés et reproductibles.
- Permettre l'extension des fonctionnalités par plugins.
- Contrôler les opérations susceptibles de modifier un projet.
- Permettre une adoption progressive grâce à des livraisons fréquentes.

## 1.3 Principe directeur de développement

Le développement de DoerNex repose sur une règle fondamentale :

**Chaque sprint doit produire un incrément logiciel fonctionnel, testable, documenté et livrable.**

Les fonctionnalités sont développées de bout en bout, et non par accumulation préalable de composants techniques.

Une fonctionnalité est considérée comme livrée lorsqu'elle est utilisable depuis au moins une interface publique, testée et documentée.

L'objectif est de pouvoir commencer à utiliser DoerNex pendant sa construction, sans attendre la fin du MVP.

# 2. Principes structurants

| Principe               | Description                                                   |
| ---------------------- | ------------------------------------------------------------- |
| Modularité             | Fonctionnalités organisées en modules indépendants.           |
| Extensibilité          | Plugins pour ajouter des capacités et des adaptateurs.        |
| Interopérabilité       | SDK Python, CLI, puis REST et MCP.                            |
| Technologie agnostique | Support de plusieurs langages et écosystèmes.                 |
| Déterminisme           | Résultats reproductibles lorsque les entrées sont identiques. |
| Sécurité               | Lecture seule par défaut et mutations contrôlées.             |
| Structuration          | Résultats normalisés et exploitables par machine.             |
| Progressivité          | Profondeur d'analyse variable selon les technologies.         |
| Livraisons fréquentes  | Chaque sprint fournit une version exploitable.                |
| Compatibilité          | Préservation de la compatibilité des interfaces publiques.    |

# 3. Périmètre fonctionnel

DoerNex est organisé autour de huit domaines fonctionnels.

## 3.1 Project Intelligence

Comprendre la structure et les caractéristiques d'un projet.

Fonctionnalités :

- Détection du type de projet.
- Identification des langages et frameworks.
- Analyse de l'arborescence.
- Identification des fichiers de configuration.
- Inventaire des dépendances.
- Détection des architectures et conventions.
- Cartographie des composants.
- Génération d'une synthèse du projet.

## 3.2 Code Intelligence

Analyser et comprendre le code source.

Fonctionnalités :

- Analyse syntaxique.
- Extraction des classes, fonctions et méthodes.
- Analyse des imports et références.
- Analyse des relations entre composants.
- Détection de complexité.
- Recherche structurelle.
- Analyse des dépendances internes.
- Exploration du code.

## 3.3 Change Intelligence

Préparer et contrôler les changements.

Fonctionnalités :

- Analyse des modifications Git.
- Identification des fichiers impactés.
- Analyse des dépendances affectées.
- Évaluation du périmètre d'un changement.
- Préparation de modifications.
- Génération de propositions de changements.
- Vérification avant application.

## 3.4 Quality Intelligence

Évaluer la qualité d'un projet.

Fonctionnalités :

- Analyse statique.
- Détection de problèmes.
- Identification des risques techniques.
- Intégration avec les outils de lint.
- Intégration avec les frameworks de tests.
- Analyse de couverture lorsque disponible.
- Agrégation des résultats qualité.

## 3.5 Contract Intelligence

Comprendre et contrôler les contrats techniques.

Fonctionnalités :

- Analyse des API REST.
- Analyse OpenAPI.
- Analyse JSON Schema.
- Vérification de contrats.
- Identification des incohérences.
- Comparaison de versions.
- Détection des changements incompatibles.

## 3.6 Artifact Intelligence

Produire et gérer des artefacts.

Fonctionnalités :

- Rapports structurés.
- Exports JSON.
- Exports Markdown.
- Inventaires.
- Cartographies.
- Synthèses techniques.
- Rapports d'analyse.
- Historisation des résultats.

## 3.7 Environment Intelligence

Comprendre les environnements d'exécution.

Fonctionnalités :

- Détection des environnements.
- Analyse des configurations.
- Inspection Docker et Docker Compose.
- Analyse des variables de configuration.
- Détection des prérequis.
- Inspection des outils disponibles.
- Analyse des environnements de développement.

## 3.8 Execution Intelligence

Exécuter des opérations contrôlées.

Fonctionnalités :

- Exécution de commandes.
- Exécution de tests.
- Exécution de scripts.
- Gestion des timeouts.
- Contrôle des permissions.
- Gestion des environnements isolés.
- Journalisation des opérations.
- Validation préalable des actions.

# 4. Architecture technique cible

## 4.1 Architecture générale

DoerNex adopte une architecture de type **Modular Monolith**.

L'objectif est de disposer d'une architecture modulaire sans introduire prématurément la complexité d'une architecture distribuée.

Les interfaces publiques utilisent les mêmes services applicatifs et les mêmes règles métier.

```text
                    UTILISATEURS
                          |
             +------------+------------+
             |            |            |
            CLI          SDK        REST / MCP
             |            |            |
             +------------+------------+
                          |
                   PUBLIC API
                          |
                  COMMAND REGISTRY
                          |
                APPLICATION SERVICES
                          |
                 DOMAIN ENGINES
                          |
                 CORE INFRASTRUCTURE
                          |
                TECHNOLOGY ADAPTERS
                          |
             +------------+-------------+
             |            |             |
           Python       Java          TypeScript
             |            |             |
           pytest       Maven        Angular/React
             |
           SQLite / Filesystem / Git / Docker
```

REST et MCP sont des interfaces complémentaires. Ils ne doivent pas conditionner la conception du cœur du produit.

## 4.2 Les cinq couches

### Couche 1 — Interfaces

Responsable des points d'entrée.

Composants :

- CLI.
- SDK Python.
- REST API.
- MCP Server.

### Couche 2 — Public API et Command Registry

Responsable de l'exposition et de l'enregistrement des capacités.

Chaque commande possède des métadonnées :

- Identifiant.
- Nom.
- Description.
- Domaine fonctionnel.
- Schéma d'entrée.
- Schéma de sortie.
- Technologies supportées.
- Niveau de compatibilité.
- Indication lecture seule ou mutation.
- Compatibilité agent.
- Permissions requises.

Le registre doit permettre de découvrir dynamiquement les capacités disponibles.

### Couche 3 — Application Services

Responsable des cas d'utilisation.

Exemples :

- Project Scanner.
- Dependency Inventory.
- Configuration Inspector.
- Code Analyzer.
- Test Runner.
- Artifact Exporter.

Cette couche coordonne les opérations sans contenir les détails propres aux technologies.

### Couche 4 — Domain Engines et Core Infrastructure

Les moteurs de domaine encapsulent les traitements fonctionnels.

L'infrastructure transverse fournit :

- Configuration.
- Logging.
- Gestion des erreurs.
- Modèles de données.
- Validation.
- Cache.
- Stockage.
- Sécurité.
- Gestion des plugins.
- Provenance des résultats.

### Couche 5 — Technology Adapters

Les adaptateurs encapsulent les particularités des langages et outils.

Exemples :

- Python Adapter.
- Java Adapter.
- TypeScript Adapter.
- Maven Adapter.
- Gradle Adapter.
- Poetry Adapter.
- npm Adapter.
- Docker Adapter.
- Git Adapter.

Les moteurs fonctionnels doivent dépendre d'abstractions et non directement des outils spécifiques.

## 4.3 Architecture des plugins

Les plugins font partie de la conception initiale.

Technologie privilégiée :

- Python Entry Points.
- Découverte automatique.
- Enregistrement des capacités.
- Interfaces contractuelles.
- Gestion des versions.
- Activation et désactivation.
- Validation de compatibilité.

Le système de plugins doit être suffisamment simple pour le MVP.

Il n'est pas nécessaire de développer immédiatement un marketplace ou un mécanisme de téléchargement automatique.

## 4.4 Stockage

Deux modes sont nécessaires.

**Stockage mémoire**

- Résultats temporaires.
- Cache.
- État d'exécution.
- Opérations ponctuelles.

**Stockage persistant**

- SQLite.
- Historique des analyses.
- Métadonnées de projets.
- Résultats enregistrés.
- Historique des opérations.
- Provenance des artefacts.

L'accès au stockage doit être abstrait afin de permettre une évolution ultérieure.

# 5. Technologies ciblées

DoerNex doit être technologiquement large, avec une profondeur d'analyse progressive.

| Domaine       | Technologies initiales                             |
| ------------- | -------------------------------------------------- |
| Langages      | Python, Java, JavaScript, TypeScript, C#, Go, Rust |
| Frontend      | React, Angular, Vue                                |
| Backend       | Spring Boot, Node.js, .NET, FastAPI                |
| Build         | Maven, Gradle, npm, pnpm, yarn, Poetry             |
| Tests         | pytest, JUnit, Jest, Vitest, Playwright            |
| Conteneurs    | Docker, Docker Compose, Kubernetes                 |
| Configuration | JSON, YAML, TOML, XML, INI                         |
| Contrats      | REST, OpenAPI, JSON Schema                         |
| Versionnement | Git                                                |

La couverture doit être progressive :

- Niveau 1 : détection et inventaire.
- Niveau 2 : analyse structurelle.
- Niveau 3 : analyse approfondie.
- Niveau 4 : compréhension des relations et impacts.

Une technologie peut être supportée au niveau 1 sans disposer immédiatement de toutes les capacités d'analyse avancée.

# 6. Spécifications techniques

## 6.1 Stack technique

| Composant             | Technologie envisagée  |
| --------------------- | ---------------------- |
| Langage               | Python                 |
| Packaging             | pyproject.toml         |
| Modèles et validation | Pydantic               |
| CLI                   | Typer                  |
| Analyse syntaxique    | Tree-sitter            |
| Graphe de dépendances | NetworkX               |
| Stockage              | SQLite                 |
| ORM                   | SQLAlchemy ou SQLModel |
| Tests                 | pytest                 |
| Qualité               | Ruff                   |
| Typage                | mypy ou Pyright        |
| REST                  | FastAPI                |
| MCP                   | SDK MCP Python         |
| Documentation         | MkDocs                 |

Les choix pourront évoluer en fonction des besoins constatés pendant les premiers sprints.

## 6.2 Modèle de résultat commun

Toutes les capacités doivent produire des résultats normalisés.

Structure conceptuelle :

```json
{
  "success": true,
  "command": "project.scan",
  "schema_version": "1.0",
  "data": {},
  "metadata": {
    "execution_id": "...",
    "timestamp": "...",
    "duration_ms": 0,
    "tool_version": "...",
    "sources": []
  },
  "errors": []
}
```

Les résultats doivent être :

- Typés.
- Validés.
- Versionnés.
- Sérialisables.
- Exploitables par un agent.
- Accompagnés de leur provenance.

## 6.3 Gestion des erreurs

Prévoir une taxonomie commune :

- ValidationError.
- ConfigurationError.
- UnsupportedTechnologyError.
- PermissionDeniedError.
- ExecutionError.
- TimeoutError.
- PluginError.
- StorageError.
- InternalError.

La CLI doit retourner des codes de sortie documentés.

## 6.4 Sécurité

La sécurité est une propriété native de l'architecture.

Règles :

- Lecture seule par défaut.
- Mutations soumises à approbation.
- Validation des chemins.
- Protection contre les accès hors du répertoire autorisé.
- Pas de shell implicite.
- Exécution des commandes sous politique explicite.
- Gestion des timeouts.
- Journalisation des opérations.
- Traçabilité des approbations.
- Distinction entre simulation et exécution réelle.

Une approbation doit être liée à l'opération exacte, à ses paramètres et à l'état pertinent du projet. Une modification de ces éléments doit invalider l'approbation correspondante.

# 7. Stratégie de développement itératif

## 7.1 Règles générales

Le développement est organisé en sprints courts.

Cadence de référence : **1 à 2 semaines par sprint**.

Chaque sprint doit :

1. Partir d'un objectif fonctionnel précis.
2. Sélectionner un ensemble limité de fonctionnalités.
3. Développer les fonctionnalités de bout en bout.
4. Produire des tests automatisés.
5. Mettre à jour la documentation.
6. Fournir une version installable.
7. Permettre un test sur un projet réel.
8. Recueillir les retours.
9. Ajuster le backlog du sprint suivant.

Les sprints ne doivent pas être considérés comme de simples phases de développement interne.

Ils doivent constituer des cycles de création de valeur.

## 7.2 Livraison verticale

Chaque fonctionnalité doit traverser les couches nécessaires :

```text
Besoin utilisateur
       |
       v
Commande / API publique
       |
       v
Service applicatif
       |
       v
Moteur de domaine
       |
       v
Adaptateur technologique
       |
       v
Résultat structuré
       |
       v
Tests + Documentation
       |
       v
Livraison
```

Exemple : la fonctionnalité `project.scan` doit être utilisable depuis la CLI et le SDK, et produire un résultat structuré.

Il ne faut pas attendre que toutes les commandes du domaine Project soient développées pour proposer une première livraison.

## 7.3 Definition of Ready

Une fonctionnalité peut entrer dans un sprint lorsque :

- Son objectif est clairement défini.
- Son périmètre est délimité.
- Ses entrées et sorties sont identifiées.
- Ses critères d'acceptation sont connus.
- Ses dépendances sont identifiées.
- Sa valeur utilisateur est explicite.

## 7.4 Definition of Done

Une fonctionnalité est terminée lorsque :

- Son implémentation est intégrée.
- Les tests unitaires passent.
- Les tests d'intégration pertinents passent.
- Les cas d'erreur sont traités.
- Les contrôles de typage et de qualité passent.
- La documentation est à jour.
- L'interface publique est testée.
- La sécurité est vérifiée pour les opérations concernées.
- Les notes de version sont préparées.

Une fonctionnalité incomplète ne doit pas être présentée comme livrée.

## 7.5 Gestion du backlog

Le backlog est organisé en trois niveaux :

**Epic**
Un domaine ou une capacité importante.

**Feature**
Une fonctionnalité identifiable et utilisable.

**Story / Task**
Une unité de travail suffisamment petite pour être réalisée et validée pendant un sprint.

Chaque élément doit avoir :

- Un identifiant.
- Une description.
- Une priorité.
- Des critères d'acceptation.
- Des dépendances.
- Une estimation.
- Un statut.
- Un sprint cible.

Les éléments non terminés ne doivent pas être automatiquement considérés comme terminés au changement de sprint.

## 7.6 Gestion des versions

Adopter une gestion de version de type Semantic Versioning.

Pendant le développement initial :

- `0.1.0` : première version utilisable.
- `0.2.0` : nouvelles capacités fonctionnelles.
- `0.3.0` : extension des domaines.
- `0.x.y` : corrections et améliorations.

À partir de la version 1.0.0 :

- MAJOR : rupture de compatibilité.
- MINOR : nouvelle fonctionnalité compatible.
- PATCH : correction compatible.

Chaque sprint doit produire une version identifiée et installable.

# 8. Feuille de route par sprints

L'ordre de développement privilégie la valeur utilisateur rapide. Les domaines fonctionnels restent les mêmes, mais leur réalisation est distribuée en incréments indépendants.

## Sprint 0 — Bootstrap et fondations

**Objectif : disposer d'un environnement de développement reproductible.**

Livrables :

- Dépôt Git initial.
- Structure du package Python.
- Configuration `pyproject.toml`.
- Gestion des dépendances.
- Configuration Ruff.
- Configuration pytest.
- Contrôle de typage.
- Pipeline CI.
- Documentation initiale.
- Versionnement.
- Structure de base du projet.

Résultat attendu :

- Installation du package en mode développement.
- Import du package.
- Exécution des tests.
- Construction d'un package distribuable.

Ce sprint est principalement technique. Il ne doit pas s'éterniser.

## Sprint 1 — Première version utilisable : Foundation + CLI

**Objectif : pouvoir installer DoerNex et l'utiliser immédiatement.**

Fonctionnalités :

- Commande `doernex --version`.
- Commande `doernex --help`.
- Commande `doernex doctor`.
- Configuration de base.
- Gestion des erreurs.
- Logging.
- Modèle de résultat commun.
- Première API SDK.
- Sorties humaines et JSON.
- Codes de sortie normalisés.

Résultat attendu :
Un développeur peut installer DoerNex, vérifier son environnement et utiliser ses premières commandes.

**Livraison : DoerNex 0.1.0.**

## Sprint 2 — Project Scanner

**Objectif : analyser un projet logiciel réel.**

Fonctionnalités :

- Analyse d'un répertoire.
- Détection de la structure.
- Inventaire des fichiers.
- Détection des langages.
- Identification des fichiers de configuration.
- Détection initiale des technologies.
- Génération d'une synthèse.
- Commande `doernex project scan`.
- API SDK correspondante.

Technologies initiales :
Python, Java, JavaScript, TypeScript, C#, Go.

Résultat attendu :
DoerNex peut inspecter un projet existant et fournir une première cartographie exploitable.

**Livraison : DoerNex 0.2.0.**

## Sprint 3 — Project Inspector et Configuration Inspector

**Objectif : approfondir la compréhension d'un projet.**

Fonctionnalités :

- Détection des frameworks.
- Analyse des fichiers de configuration.
- Identification des outils de build.
- Détection des conventions.
- Inventaire des composants.
- Synthèse technique enrichie.
- Gestion des technologies non reconnues.

Résultat attendu :
Une compréhension plus complète de la structure et de l'environnement du projet.

**Livraison : DoerNex 0.3.0.**

## Sprint 4 — Dependency Inventory

**Objectif : connaître les dépendances d'un projet.**

Fonctionnalités :

- Détection des gestionnaires de dépendances.
- Inventaire des dépendances directes.
- Inventaire des dépendances transitives lorsque disponible.
- Extraction des versions.
- Identification des dépendances internes.
- Normalisation des résultats.
- Export JSON.

Premiers adaptateurs :

- Poetry.
- npm.
- pnpm.
- Maven.
- Gradle.
- .NET.
- Go.

Résultat attendu :
Une commande permet d'obtenir un inventaire structuré des dépendances.

**Livraison : DoerNex 0.4.0.**

## Sprint 5 — Artifact Intelligence

**Objectif : rendre les analyses facilement réutilisables.**

Fonctionnalités :

- Génération de rapports JSON.
- Génération de rapports Markdown.
- Export des inventaires.
- Historisation facultative.
- Métadonnées et provenance.
- Première persistance SQLite.

Résultat attendu :
Les analyses peuvent être conservées, comparées et intégrées dans d'autres workflows.

**Livraison : DoerNex 0.5.0.**

## Sprint 6 — Plugin System

**Objectif : rendre l'écosystème extensible.**

Fonctionnalités :

- Contrat des plugins.
- Découverte via Python Entry Points.
- Enregistrement des commandes.
- Validation des métadonnées.
- Gestion des versions.
- Activation et désactivation.
- Tests de compatibilité.

Résultat attendu :
Un développeur peut créer un plugin externe et exposer une nouvelle capacité DoerNex.

**Livraison : DoerNex 0.6.0.**

## Sprint 7 — Code Intelligence

**Objectif : analyser le code source.**

Fonctionnalités :

- Intégration Tree-sitter.
- Analyse syntaxique.
- Extraction des classes et fonctions.
- Identification des imports.
- Relations entre fichiers.
- Premiers graphes de dépendances.
- Support progressif des langages prioritaires.

Résultat attendu :
DoerNex dépasse l'inventaire de projet et commence à comprendre sa structure interne.

**Livraison : DoerNex 0.7.0.**

## Sprint 8 — Quality Intelligence

**Objectif : évaluer la qualité technique.**

Fonctionnalités :

- Intégration Ruff.
- Intégration pytest.
- Intégration des outils de qualité JavaScript/TypeScript.
- Intégration des outils de tests Java.
- Normalisation des résultats.
- Agrégation des diagnostics.

Résultat attendu :
DoerNex fournit une première vue consolidée de la qualité d'un projet.

**Livraison : DoerNex 0.8.0.**

## Sprint 9 — Change Intelligence

**Objectif : comprendre l'impact des modifications.**

Fonctionnalités :

- Intégration Git.
- Analyse des changements.
- Identification des fichiers modifiés.
- Détection des composants impactés.
- Relations avec les dépendances internes.
- Préparation des analyses d'impact.

Résultat attendu :
DoerNex peut aider à comprendre les conséquences potentielles d'un changement.

**Livraison : DoerNex 0.9.0.**

## Sprint 10 — Contract Intelligence

**Objectif : comprendre et contrôler les contrats techniques.**

Fonctionnalités :

- Analyse OpenAPI.
- Analyse JSON Schema.
- Extraction des endpoints.
- Vérification de cohérence.
- Comparaison de contrats.
- Détection des ruptures de compatibilité.

**Livraison : DoerNex 0.10.0.**

## Sprint 11 — Environment Intelligence

**Objectif : inspecter les environnements logiciels.**

Fonctionnalités :

- Analyse Docker.
- Analyse Docker Compose.
- Inspection des configurations.
- Détection des prérequis.
- Inventaire des outils disponibles.
- Analyse des environnements.

**Livraison : DoerNex 0.11.0.**

## Sprint 12 — Execution Intelligence

**Objectif : introduire des opérations exécutables et contrôlées.**

Fonctionnalités :

- Registre des commandes autorisées.
- Exécution contrôlée.
- Gestion des timeouts.
- Simulation.
- Approbation des mutations.
- Traçabilité.
- Intégration des tests.
- Gestion des environnements d'exécution.

**Livraison : DoerNex 0.12.0.**

## Sprint 13 — Interfaces complémentaires

**Objectif : faciliter l'intégration avec les systèmes externes.**

Fonctionnalités :

- REST API.
- MCP Server.
- Découverte des capacités.
- Schémas d'entrée et de sortie.
- Authentification et contrôle d'accès selon le mode de déploiement.
- Documentation d'intégration.

**Livraison : DoerNex 0.13.0.**

## Après le MVP

Les évolutions suivantes pourront être priorisées en fonction des usages réels :

- Analyse approfondie des architectures.
- Analyse d'impact avancée.
- Cartographie des dépendances.
- Détection des vulnérabilités via des outils spécialisés.
- Plugins communautaires.
- Support technologique approfondi.
- Comparaison historique des projets.
- Optimisation des performances.
- Fonctions d'analyse multi-projets.

# 9. Stratégie de tests

Les tests doivent accompagner chaque sprint et non être reportés à la fin du projet.

## 9.1 Niveaux de tests

| Niveau        | Objectif                                           |
| ------------- | -------------------------------------------------- |
| Unitaires     | Vérifier les composants isolés.                    |
| Intégration   | Vérifier les interactions entre composants.        |
| Contractuels  | Vérifier les interfaces et modèles partagés.       |
| Fonctionnels  | Vérifier les commandes et cas d'utilisation.       |
| Compatibilité | Vérifier les adaptateurs technologiques.           |
| Régression    | Préserver les fonctionnalités livrées.             |
| Sécurité      | Vérifier les permissions et opérations contrôlées. |

## 9.2 Projets de référence

Maintenir un ensemble de projets de test représentatifs :

- Python / Poetry / pytest.
- Java / Maven / Spring Boot.
- TypeScript / Angular.
- TypeScript / React.
- JavaScript / Node.js.
- C# / .NET.
- Go.

Ces projets servent de jeux d'essai reproductibles.

## 9.3 Tests de non-régression

Chaque fonctionnalité livrée doit disposer de tests automatisés.

Les tests des fonctionnalités précédentes doivent continuer à passer après chaque sprint.

Les changements de contrat doivent être explicitement contrôlés.

# 10. Organisation du dépôt

Structure cible :

```text
doernex/
├── pyproject.toml
├── README.md
├── CHANGELOG.md
├── docs/
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── functional/
│   ├── contracts/
│   └── fixtures/
├── src/
│   └── doernex/
│       ├── __init__.py
│       ├── cli/
│       ├── api/
│       ├── registry/
│       ├── application/
│       ├── domains/
│       │   ├── project/
│       │   ├── code/
│       │   ├── change/
│       │   ├── quality/
│       │   ├── contract/
│       │   ├── artifact/
│       │   ├── environment/
│       │   └── execution/
│       ├── core/
│       │   ├── config/
│       │   ├── models/
│       │   ├── errors/
│       │   ├── logging/
│       │   ├── security/
│       │   ├── storage/
│       │   └── plugins/
│       └── adapters/
│           ├── python/
│           ├── java/
│           ├── javascript/
│           ├── typescript/
│           ├── dotnet/
│           ├── go/
│           ├── git/
│           └── docker/
└── examples/
```

Cette structure constitue une cible logique. Elle ne doit pas être créée artificiellement en totalité dès le premier sprint. Les répertoires sont introduits au moment où les fonctionnalités les nécessitent.

# 11. Documentation et expérience développeur

La documentation est livrée progressivement.

Elle comprend :

- Guide d'installation.
- Guide de démarrage rapide.
- Référence CLI.
- Référence SDK.
- Documentation des commandes.
- Documentation des plugins.
- Architecture technique.
- Guide de contribution.
- Notes de version.

Chaque nouvelle commande doit apparaître dans l'aide CLI et la documentation.

Exemple de progression de l'interface :

```bash
doernex --help
doernex doctor
doernex project scan ./my-project
doernex project inspect ./my-project
doernex project dependencies ./my-project
```

Les commandes doivent proposer :

- Une sortie lisible pour un humain.
- Une sortie JSON pour les systèmes automatisés.
- Des erreurs normalisées.
- Des codes de sortie documentés.

# 12. Pilotage des sprints et des livraisons

## 12.1 Rituels

Chaque sprint comprend :

**Sprint Planning**

- Définition de l'objectif.
- Sélection des stories.
- Identification des dépendances.
- Définition des critères d'acceptation.

**Développement**

- Implémentation incrémentale.
- Tests continus.
- Documentation au fil de l'eau.
- Intégration régulière.

**Sprint Review**

- Démonstration sur un cas réel.
- Vérification des critères d'acceptation.
- Validation de la valeur utilisateur.

**Sprint Retrospective**

- Identification des difficultés.
- Analyse des problèmes techniques.
- Ajustement des pratiques.
- Amélioration du sprint suivant.

**Release**

- Création de la version.
- Génération des notes de version.
- Construction du package.
- Vérification de l'installation.
- Publication de l'artefact de livraison.

## 12.2 Indicateurs de pilotage

Les indicateurs doivent mesurer la valeur livrée et la fiabilité, pas uniquement le volume de code.

- Nombre de fonctionnalités utilisables.
- Nombre de commandes publiques.
- Nombre de technologies supportées.
- Couverture des tests.
- Nombre de régressions.
- Nombre de défauts ouverts.
- Temps nécessaire pour intégrer une nouvelle capacité.
- Temps nécessaire pour intégrer un nouvel adaptateur.
- Compatibilité des interfaces publiques.
- Capacité à installer et utiliser la dernière version.

## 12.3 Gestion des priorités

Ordre de priorité :

1. Fonctionnalités directement utilisables.
2. Fiabilité des capacités existantes.
3. Réutilisabilité via SDK.
4. Extensibilité par plugins.
5. Élargissement de la couverture technologique.
6. Intégrations complémentaires.

Une fonctionnalité ne doit pas être développée uniquement parce qu'elle appartient à l'architecture cible. Elle doit apporter une valeur identifiable ou débloquer une capacité prioritaire.

# 13. Critères de réussite du MVP

Le MVP de DoerNex est considéré comme réussi lorsque :

- Le package est installable.
- La CLI est utilisable.
- Le SDK expose les mêmes capacités fonctionnelles.
- L'analyse d'un projet réel fonctionne.
- Les principales technologies ciblées sont détectées.
- Les configurations sont inspectables.
- Les dépendances peuvent être inventoriées.
- Les résultats sont structurés et exportables.
- La persistance SQLite est disponible.
- Le système de plugins permet d'ajouter des capacités.
- Les tests automatisés protègent les fonctionnalités livrées.
- La sécurité des opérations est appliquée.
- La documentation permet à un développeur d'utiliser le produit sans connaître son implémentation interne.

# 14. Décisions architecturales à préserver

Les décisions suivantes sont considérées comme structurantes :

1. DoerNex est une bibliothèque d'outils déterministes, pas un agent.
2. Le langage d'implémentation est Python.
3. La distribution combine package installable et CLI.
4. Le SDK Python constitue une interface publique de premier ordre.
5. Les plugins sont prévus dès la conception.
6. Le stockage combine mémoire et SQLite.
7. Les opérations sont contrôlées.
8. La lecture seule est le comportement par défaut.
9. La couverture technologique est large, avec une profondeur progressive.
10. L'architecture est un monolithe modulaire.
11. Les résultats sont structurés et versionnés.
12. REST et MCP sont des interfaces complémentaires.
13. Les fonctionnalités sont livrées progressivement, sprint après sprint.
14. Chaque sprint doit aboutir à une version utilisable et testable.

---

# 15. Conclusion et stratégie de réalisation

La stratégie de réalisation de DoerNex repose désormais sur une distinction importante :

**L'architecture cible définit ce que DoerNex doit devenir. Les sprints définissent ce que DoerNex doit être capable de faire dès maintenant.**

Il ne faut pas chercher à construire toute l'infrastructure avant de développer les fonctionnalités métier.

Le produit doit être utilisable très tôt, enrichi régulièrement et consolidé à partir de retours obtenus sur de vrais projets.

La première priorité est donc de livrer une version `0.1.0` utilisable, puis d'enrichir progressivement les capacités Project Intelligence.

La qualité architecturale doit être maintenue tout au long du développement, sans devenir un prétexte pour retarder les premières livraisons.

**Objectif final : construire DoerNex comme un produit logiciel vivant, dont chaque version apporte une capacité concrète supplémentaire.**
