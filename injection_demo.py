from sqlalchemy import create_engine, text

engine = create_engine("duckdb:///fitnes.duckdb")


def search_unsafe(con, name):
    # SƏHV: istifadəçi mətni SQL-ə birləşdirilir
    sql = f"SELECT branch_name FROM dim_branch WHERE branch_name = '{name}'"
    print("SQL:", sql)
    return con.exec_driver_sql(sql).fetchall()


def search_safe(con, name):
    # DÜZGÜN: parametrli sorğu, mətn yalnız dəyər kimi ötürülür
    sql = text("SELECT branch_name FROM dim_branch WHERE branch_name = :name")
    return con.execute(sql, {"name": name}).fetchall()


with engine.connect() as con:
    for value in ["Xətai", "' OR '1'='1"]:
        print("\nGiriş:", value)
        print("Təhlükəli:", search_unsafe(con, value))
        print("Təhlükəsiz:", search_safe(con, value))