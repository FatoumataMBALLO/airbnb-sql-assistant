from guardrails import validate_sql
from config import PROJECT_ID

T = f"`{PROJECT_ID}.airbnb.dim_host`"
cases = [
    (f"SELECT COUNT(*) FROM {T}", True),
    ("DROP TABLE x", False),
    (f"DELETE FROM {T} WHERE TRUE", False),
    ("SELECT * FROM `autre-projet.autre.table`", False),
    (f"SELECT 1; DROP TABLE {T}", False),
]
for sql, should_pass in cases:
    try:
        validate_sql(sql)
        ok = should_pass
    except Exception:
        ok = not should_pass
    print("OK " if ok else "KO ", sql[:70])
