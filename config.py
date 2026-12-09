import os

# L'ID du projet n'est pas un secret.
PROJECT_ID = os.environ.get("GCP_PROJECT", "airbnb-sql-assistant-68669")
DATASET = "airbnb"
TABLES = ["dim_date", "dim_host", "dim_location", "dim_property",
          "fact_availability", "fact_reviews"]
MAX_BYTES = 100 * 1024 * 1024  # plafond : 100 Mo lus par requête
