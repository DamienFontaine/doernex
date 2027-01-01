# Contrats techniques

La stack et les frontières architecturales sont définies dans ../architecture.md.

## Registre de commandes

Chaque commande expose un identifiant, un nom, une description, un domaine, des schémas d’entrée et de sortie, les technologies prises en charge, le niveau de compatibilité, le caractère lecture seule ou mutation, la compatibilité agent et les permissions requises. Le registre permet la découverte dynamique.

## Plugins et stockage

Les plugins sont découverts par Python Entry Points. Ils enregistrent leurs capacités selon des contrats versionnés. Le système gère la validation de compatibilité et l’activation ou désactivation. Aucun marketplace ni téléchargement automatique n’est requis pour le MVP.

Le stockage mémoire couvre les résultats temporaires et l’état d’exécution. SQLite conserve les analyses, métadonnées de projets, opérations et provenance des artefacts. L’accès au stockage passe par une abstraction.

## Modèle de résultat commun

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

## Gestion des erreurs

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

## Sécurité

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

