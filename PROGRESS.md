# Avancement du projet

## Fait
- Dépôt GitHub et Codespace (machine 2 cœurs)
- Google Cloud CLI installé, connexion à BigQuery (mode sandbox, sans facturation)
- 6 tables de l'entrepôt Airbnb Paris chargées dans BigQuery (dataset `airbnb`, région EU)
- Code : `config.py`, `bq_utils.py`, `guardrails.py`
- Tests de sécurité des requêtes : 5/5 OK

## À faire (suite)
1. API Claude : crédits prépayés minimum, limite de dépenses basse, clé en secret Codespaces
2. Créer `llm_sql.py` et lancer `python test_llm.py`
3. Interface Streamlit (`app.py`)
4. Jeu de 15 à 20 questions de test (`eval.py`) et mesure du taux de réussite
5. README (architecture, choix du cloud, sécurité et coûts, limites) et publication

## À savoir
- Les tables BigQuery du mode sandbox expirent après 60 jours (chargées le 9 décembre 2026, donc vers le 7 février 2027).
- Les fichiers de données sont dans `data/` (non publiés, ignorés par Git).
- `fact_availability` ne contient qu'un échantillon de 100 000 lignes.
- Pas de colonne de prix dans le modèle : les questions de prix doivent être refusées.
