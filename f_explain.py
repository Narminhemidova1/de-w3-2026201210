from pathlib import Path

import duckdb

con = duckdb.connect("fitnes.duckdb")
sql = Path("queries/e_scd1_vs_scd2.sql").read_text(encoding="utf-8")


def explain(label):
    plan = con.execute("EXPLAIN ANALYZE " + sql).fetchall()[0][1]
    Path(f"queries/f_explain_{label}.txt").write_text(plan, encoding="utf-8")
    print(f"===== {label.upper()} INDEX =====")
    print(plan)


con.execute("DROP INDEX IF EXISTS idx_fact_person")
explain("before")
con.execute("CREATE INDEX idx_fact_person ON fact_visit(person_key)")
explain("after")