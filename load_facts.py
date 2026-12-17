from sqlalchemy import create_engine, text

SID = "2026201210"
engine = create_engine("duckdb:///fitnes.duckdb")

with engine.begin() as con:
    con.execute(
        text("""
            INSERT INTO fact_visit
            SELECT e.event_id, d.date_key, p.person_key, i.item_key, b.branch_key,
                   e.quantity, e.quantity * i.price
            FROM read_csv(:file) AS e
            JOIN dim_date AS d ON d.full_date = e.event_date
            JOIN dim_person AS p ON p.person_id = e.person_id
                 AND e.event_date >= p.valid_from AND e.event_date < p.valid_to
            JOIN dim_item AS i ON i.item_id = e.item_id
            JOIN dim_branch AS b ON b.branch_name = e.branch
        """),
        {"file": f"fitnes_events_{SID}.csv"},
    )
    print("fact_visit", con.execute(text("SELECT count(*) FROM fact_visit")).scalar())