import sqlglot
from sqlglot import exp
from config import PROJECT_ID, DATASET, TABLES

ALLOWED = {f"{PROJECT_ID}.{DATASET}.{t}" for t in TABLES}
FORBIDDEN = (exp.Insert, exp.Update, exp.Delete, exp.Drop,
             exp.Create, exp.Alter, exp.Merge, exp.Command)

def validate_sql(sql: str) -> str:
    if sql.strip().upper() == "IMPOSSIBLE":
        raise ValueError("Question hors du périmètre des données.")
    statements = sqlglot.parse(sql, read="bigquery")
    if len(statements) != 1:
        raise ValueError("Une seule requête est autorisée.")
    tree = statements[0]
    if not isinstance(tree, (exp.Select, exp.Union)):
        raise ValueError("Seules les requêtes SELECT sont autorisées.")
    if any(tree.find(kind) for kind in FORBIDDEN):
        raise ValueError("Instruction interdite détectée.")
    ctes = {c.alias for c in tree.find_all(exp.CTE)}
    for table in tree.find_all(exp.Table):
        full = ".".join(p for p in (table.catalog, table.db, table.name) if p)
        if full not in ctes and full not in ALLOWED:
            raise ValueError(f"Table non autorisée : {full}")
    if not tree.args.get("limit"):
        tree = tree.limit(100)
    return tree.sql(dialect="bigquery")
