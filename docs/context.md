# DoerNex

## Vision

DoerNex est une bibliothèque Python modulaire et extensible qui fournit des outils déterministes d’ingénierie logicielle aux développeurs et aux systèmes agentiques.

Elle permet d’inspecter, comprendre, analyser, modifier et contrôler des projets logiciels, quels que soient leurs langages et technologies. Elle fournit les capacités techniques aux systèmes qui prennent les décisions. DoerNex ne pilote pas de LLM et ne constitue pas un agent autonome.

## Objectifs

- Fournir une boîte à outils généraliste pour l’ingénierie logicielle.
- Faciliter l’analyse et la compréhension des projets existants.
- Exposer des fonctionnalités réutilisables par SDK et CLI.
- Permettre l’intégration avec les systèmes agentiques.
- Garantir des résultats structurés et reproductibles.
- Étendre les capacités par plugins.
- Contrôler les opérations susceptibles de modifier un projet.
- Permettre une adoption progressive grâce à des livraisons fréquentes.

## Index

Charger uniquement les références utiles à la demande. Les liens sont relatifs à docs/. Pour une question ciblée, lire la section concernée si possible.

| Demande | Référence |
| --- | --- |
| Vision, objectifs et positionnement | [Vision](specifications/01-vision.md) |
| Structure, dépendances, choix techniques | [Architecture](architecture.md) |
| Project Intelligence | [Project](specifications/domains/project.md) |
| Code Intelligence | [Code](specifications/domains/code.md) |
| Change Intelligence | [Change](specifications/domains/change.md) |
| Quality Intelligence | [Quality](specifications/domains/quality.md) |
| Contract Intelligence | [Contract](specifications/domains/contract.md) |
| Artifact Intelligence | [Artifact](specifications/domains/artifact.md) |
| Environment Intelligence | [Environment](specifications/domains/environment.md) |
| Execution Intelligence | [Execution](specifications/domains/execution.md) |
| Technologies ciblées | [Technologies](specifications/technologies.md) |
| Résultats, erreurs, registre, plugins, stockage | [Contrats](specifications/contrats-techniques.md) |
| Planification des versions | [Roadmap](specifications/roadmap.md), sprint concerné |
| Tests | [Stratégie de tests](specifications/tests.md) |
| Documentation développeur | [Documentation](specifications/documentation.md) |
| Méthode de développement, versions, pilotage | [Développement](specifications/pilotage.md) |
| Utilisation de ai-devtool-kit | [Guide](devtool/guide-utilisateur.md), rubrique concernée |
| Configuration du devtool | [Configuration](devtool/project.toml) |

Les choix techniques actuels figurent dans architecture.md. Le sommaire complet des besoins est disponible dans specifications.md. Consulter le code et les tests liés à la tâche. Élargir la lecture si nécessaire.