# Mini-projet CI

Un verificateur de dossier fictif, avec une CI complete.

## Lancer les controles sur ton ordinateur

    python -m venv .venv
    source .venv/bin/activate      # Windows : .venv\Scripts\activate
    pip install -e ".[dev]"
    ruff format --check . && ruff check . && mypy src && pytest

## Qui verifie quoi

| Outil | Role |
|---|---|
| ruff format | Mise en forme identique pour tous |
| ruff check | Linter : erreurs, imports, bugs probables, securite |
| mypy | Coherence des types |
| pytest | Le code fait ce qu'il doit faire (90 % de couverture minimum) |

La CI (`.github/workflows/ci.yml`) lance ces controles a chaque pull request.

## Exercices

1. Envoie le projet sur GitHub et regarde l'onglet Actions passer au vert.
2. Cree une branche, ajoute `import os` en haut de `verification.py`, ouvre une
   pull request : le linter bloque. Corrige.
3. Remplace `- pieces` par `& pieces` dans `pieces_manquantes` : le linter passe,
   mais les tests bloquent. C'est la difference entre les deux.
4. Dans les reglages GitHub, protege `main` pour exiger une CI verte avant fusion.
5. Ajoute le type `permis_demolir` avec son test.
