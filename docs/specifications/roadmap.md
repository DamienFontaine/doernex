# Roadmap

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

## Sprint 13 — Interface MCP

Objectif — faciliter l’intégration avec les agents via MCP stdio.

- Serveur MCP Python en stdio.
- Découverte des capacités et schémas d’entrée et de sortie.
- Documentation d’intégration.

Livraison — DoerNex 0.13.0.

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

