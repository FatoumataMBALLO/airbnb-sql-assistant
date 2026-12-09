from google.cloud import bigquery
from config import PROJECT_ID, DATASET, TABLES, MAX_BYTES

bq = bigquery.Client(project=PROJECT_ID, location="EU")

RELATIONS = """Jointures :
- dim_property.host_key = dim_host.host_key
- dim_property.location_key = dim_location.location_key
- fact_availability.property_key = dim_property.property_key
- fact_availability.date_key = dim_date.date_key
- fact_reviews.property_key = dim_property.property_key
- fact_reviews.date_key = dim_date.date_key
Notes : pas de colonne de prix dans ces tables.
fact_availability.available est un indicateur 0 ou 1 de disponibilité."""

def schema_text() -> str:
    lines = []
    for t in TABLES:
        table = bq.get_table(f"{PROJECT_ID}.{DATASET}.{t}")
        cols = ", ".join(f"{f.name} ({f.field_type})" for f in table.schema)
        lines.append(f"- `{PROJECT_ID}.{DATASET}.{t}` : {cols}")
    return "Tables :\n" + "\n".join(lines) + "\n\n" + RELATIONS

def run_query(sql: str):
    config = bigquery.QueryJobConfig(maximum_bytes_billed=MAX_BYTES)
    return bq.query(sql, job_config=config).result().to_dataframe()
