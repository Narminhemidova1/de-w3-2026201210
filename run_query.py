import sys
from pathlib import Path

import duckdb

con = duckdb.connect("fitnes.duckdb", read_only=True)
for path in sys.argv[1:]:
    sql = Path(path).read_text(encoding="utf-8")
    print(f"\n=== {path} ===")
    print("rows:", len(con.sql(sql).fetchall()))
    con.sql(sql).show(max_rows=40)