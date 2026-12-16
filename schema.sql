-- Grain: fact_visit cədvəlində bir sətir = bir ziyarət hadisəsi (event_id)

CREATE TABLE dim_date (
    date_key   INTEGER PRIMARY KEY,          -- YYYYMMDD
    full_date  DATE    NOT NULL UNIQUE,
    year_no    INTEGER NOT NULL,
    month_no   INTEGER NOT NULL CHECK (month_no BETWEEN 1 AND 12),
    day_no     INTEGER NOT NULL
);

CREATE TABLE dim_branch (
    branch_key   INTEGER PRIMARY KEY,
    branch_name  VARCHAR NOT NULL UNIQUE
);

CREATE TABLE dim_item (
    item_key  INTEGER PRIMARY KEY,
    item_id   INTEGER NOT NULL UNIQUE,
    title     VARCHAR NOT NULL,
    category  VARCHAR NOT NULL,
    price     DECIMAL(10,2) NOT NULL CHECK (price > 0)
);

CREATE TABLE dim_person (
    person_key  INTEGER PRIMARY KEY,         -- surroqat açar
    person_id   INTEGER NOT NULL,            -- biznes açarı
    name        VARCHAR NOT NULL,
    branch      VARCHAR NOT NULL,
    plan_name   VARCHAR NOT NULL CHECK (plan_name IN ('standart', 'premium')),
    valid_from  DATE    NOT NULL,
    valid_to    DATE    NOT NULL,
    is_current  BOOLEAN NOT NULL,
    CHECK (valid_from < valid_to)
);

CREATE TABLE fact_visit (
    event_id    INTEGER PRIMARY KEY,
    date_key    INTEGER NOT NULL REFERENCES dim_date(date_key),
    person_key  INTEGER NOT NULL REFERENCES dim_person(person_key),
    item_key    INTEGER NOT NULL REFERENCES dim_item(item_key),
    branch_key  INTEGER NOT NULL REFERENCES dim_branch(branch_key),
    quantity    INTEGER NOT NULL CHECK (quantity > 0),
    revenue     DECIMAL(12,2) NOT NULL CHECK (revenue >= 0)
);