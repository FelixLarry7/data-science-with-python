import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE t(y INTEGER PRIMARY KEY, v INTEGER)")
try:
    with db:
        db.executemany("INSERT INTO t VALUES (?,?)",
                       [(2019,65), (2020,5), (2020,51)])
except sqlite3.IntegrityError:
    pass
print("rows after failure:", db.execute("SELECT COUNT(*) FROM t").fetchone()[0])
with db:
    db.executemany("INSERT INTO t VALUES (?,?)", [(2019,65),(2020,5)])
print(list(db.execute("SELECT y,v FROM t ORDER BY y")))
db.close()
