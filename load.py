import csv
from datetime import date
from pathlib import Path

from sqlalchemy import create_engine, text

SID = "2026201210"
DB_FILE = "fitnes.duckdb"


def read(name):
    with open(f"fitnes_{name}_{SID}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


Path(DB_FILE).unlink(missing_ok=True)
engine = create_engine(f"duckdb:///{DB_FILE}")
people, items, events = read("people"), read("items"), read("events")

with engine.begin() as con:
    for statement in Path("schema.sql").read_text(encoding="utf-8").split(";"):
        if statement.strip():
            con.exec_driver_sql(statement)

    dates = [date.fromisoformat(e["event_date"]) for e in events]
    con.execute(
        text("""
            INSERT INTO dim_date
            SELECT CAST(strftime(d, '%Y%m%d') AS INTEGER), CAST(d AS DATE),
                   year(d), month(d), day(d)
            FROM range(CAST(:start AS DATE),
                       CAST(:stop AS DATE) + INTERVAL 1 DAY,
                       INTERVAL 1 DAY) AS t(d)
        """),
        {"start": min(dates), "stop": max(dates)},
    )

    branches = sorted({p["branch"] for p in people} | {e["branch"] for e in events})
    con.execute(
        text("INSERT INTO dim_branch VALUES (:key, :name)"),
        [{"key": i, "name": b} for i, b in enumerate(branches, 1)],
    )

    con.execute(
        text("INSERT INTO dim_item VALUES (:key, :id, :title, :category, :price)"),
        [{"key": i, "id": int(r["item_id"]), "title": r["title"],
          "category": r["category"], "price": r["price"]}
         for i, r in enumerate(items, 1)],
    )

    con.execute(
        text("""
            INSERT INTO dim_person
            VALUES (:key, :id, :name, :branch, :plan,
                    DATE '2026-01-01', DATE '9999-12-31', TRUE)
        """),
        [{"key": i, "id": int(p["person_id"]), "name": p["name"],
          "branch": p["branch"], "plan": p["plan"]}
         for i, p in enumerate(people, 1)],
    )

    for table in ["dim_date", "dim_branch", "dim_item", "dim_person"]:
        print(table, con.execute(text(f"SELECT count(*) FROM {table}")).scalar())