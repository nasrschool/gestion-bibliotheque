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



- Tous les tests doivent passer avant toute demande de revue : `make test`.
- Toute nouvelle fonctionnalité ou correction de bug s'accompagne d'un test.
- La couverture ne doit pas descendre sous 80 % :
`make check`.
- Les commandes du projet passent par le `Makefile` (`make` affiche l'aide) ; ne les
copiez pas à la main dans un autre outil, appelez les cibles.


## Développement
Les commandes courantes passent par `make` (`make` seul affiche l'aide) :
make install # crée .venv et installe pytest, pytest-cov
make test # lance les tests
make cov # tests + couverture (rapport HTML dans htmlcov/)
make check # tests + seuil de couverture (80 % par défaut)
make run # lance le programme
make clean # supprime les fichiers générés