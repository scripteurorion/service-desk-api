# Audit de la session SQLAlchemy — Jour 2

Environnement : base de test `service_test_db`, `Session` simple (donc `expire_on_commit=True`, `autoflush=True` par défaut), modèle temporaire `Test` (table `tests`), affichage du SQL activé.

## 1. Ce que j'ai observé

| Étape | Ce que j'ai fait                                        | Ce que j'ai vu dans le terminal                                                                                                                             |
| ----- | ------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0     | `create_all` sur le modèle temporaire                   | `BEGIN (implicit)`, un `SELECT pg_class` qui vérifie si la table existe, `CREATE TABLE` (`NOT NULL` déduit de `Mapped[str]`, `UNIQUE (email)`), `COMMIT`    |
| 1     | `add`, `commit`, puis `select` filtré                   | Aucun SQL après `add`. `BEGIN`, `INSERT ... RETURNING`, `COMMIT` au moment du `commit`. Le `select` ouvre une nouvelle transaction                          |
| 2     | `add`, puis `flush`, puis `rollback`                    | `id = None` avant `flush`, un nombre après. `INSERT` sans `COMMIT`. Après `rollback`, la ligne n'existe pas                                                 |
| 3     | Deux sessions, `flush` dans la 1, `select` dans la 2    | La session 2 ne voit rien avant le `commit` de la 1, puis voit la ligne                                                                                     |
| 4     | Doublon sur l'e-mail unique                             | `UniqueViolation`, `ROLLBACK` fait par SQLAlchemy avant mon `except`, `PendingRollbackError` tant que je n'ai pas fait `rollback()`                         |
| 5     | Modification depuis une seconde session, puis `refresh` | `SELECT` automatique après `commit` (objet expiré), `UPDATE` ne contenant que la colonne changée, ancienne valeur sans SQL, nouvelle valeur après `refresh` |

## 2. Ce que j'ai compris (à écrire avec mes mots)

**Le chemin complet : session, ajout, envoi, validation, rafraîchissement, lecture.**
Ma réponse : on ouvre une session -> ajoute les donnes -> envoi vers la db / enregistrement directe -> relecture pour recuperer les donnes encore fraiches

**Envoyer (`flush`) et valider (`commit`) : quelle différence ?**
Ma réponse : flush envoie les donnes en pending donc il sont sur un etat visible par la base mais pas inscrite dessus mais commit ecrit les donnes en dure sur la base

**Pourquoi la session est bloquée après une erreur, même si la base a déjà annulé ?**
Ma réponse : car on enregistre pas les donnees erones soit on complete le donnes et on sauvegerde ou rien du tout rollback

**Pourquoi relire (`refresh`) un objet, et que change `expire_on_commit=False` (ma `SessionLocal` du projet) ?**
Ma réponse : pour forcer la relecture de la base en gros c'est une petite mis a jour.
