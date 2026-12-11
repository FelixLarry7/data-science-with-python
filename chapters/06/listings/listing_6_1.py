import sqlite3

db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys = ON")
db.execute("CREATE TABLE series(s TEXT PRIMARY KEY, unit TEXT)")
db.execute("CREATE TABLE fact(y INTEGER PRIMARY KEY, value INTEGER,"
           " s TEXT NOT NULL REFERENCES series(s))")
with db:
    db.execute("INSERT INTO series VALUES (?,?)", ("growth","%"))
    rows = [(2019,65), (2020,5), (2021,51), (2022,38)]
    db.executemany("INSERT INTO fact VALUES (?,?,'growth')", rows)
q = ("SELECT f.y, f.value, s.unit FROM fact AS f "
     "JOIN series AS s ON s.s=f.s ORDER BY f.y")
out = list(db.execute(q))
assert len(out) == len(rows)
print([(y, value / 10, unit) for y, value, unit in out])
db.close()
