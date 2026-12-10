## Exécution
python -m bibliotheque.main


## Fonctionnalités
- Ajout et recherche de livres

- Recherche par titre, auteur et ISBN

Prérequis : Python 3.9 ou supérieur.

- Suppression d'un livre par ISBN


Faites des commits atomiques, avec des messages au format `type: résumé`
(`feat`, `fix`, `docs`, `chore`, `test`).
- Tous les tests doivent passer avant toute demande de revue : `pytest`.
- Toute nouvelle fonctionnalité ou correction de bug s'accompagne d'un test.
- La couverture ne doit pas descendre sous 80 % :
`pytest --cov=bibliotheque --cov-fail-under=80`.