import csv
from pathlib import Path

from sqlalchemy import create_engine, text

SID = "2026201210"
engine = create_engine("duckdb:///fitnes.duckdb")

with open(f"fitnes_changes_{SID}.csv", encoding="utf-8") as f:
    changes = sorted(csv.DictReader(f), key=lambda r: (r["changed_at"], int(r["person_id"])))

applied = skipped = 0

with engine.begin() as con:
    next_key = con.execute(text("SELECT max(person_key) FROM dim_person")).scalar() + 1

    for c in changes:
        cur = con.execute(
            text("SELECT person_key, name, branch, plan_name FROM dim_person "
                 "WHERE person_id = :id AND is_current"),
            {"id": int(c["person_id"])},
        ).one()

        if (cur.branch, cur.plan_name) == (c["new_branch"], c["new_plan"]):
            skipped += 1
            continue

        con.execute(
            text("UPDATE dim_person SET valid_to = CAST(:d AS DATE), is_current = FALSE "
                 "WHERE person_key = :key"),
            {"d": c["changed_at"], "key": cur.person_key},
        )
        con.execute(
            text("INSERT INTO dim_person VALUES (:key, :id, :name, :branch, :plan, "
                 "CAST(:d AS DATE), DATE '9999-12-31', TRUE)"),
            {"key": next_key, "id": int(c["person_id"]), "name": cur.name,
             "branch": c["new_branch"], "plan": c["new_plan"], "d": c["changed_at"]},
        )
        next_key += 1
        applied += 1

    total = con.execute(text("SELECT count(*) FROM dim_person")).scalar()
    print("changes:", len(changes), "applied:", applied, "skipped:", skipped)
    print("dim_person rows:", total)

    query = Path("queries/scd2_versions.sql").read_text(encoding="utf-8")
    for row in con.execute(text(query)):
        print(tuple(str(v) for v in row))