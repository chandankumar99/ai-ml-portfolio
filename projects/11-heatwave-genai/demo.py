"""Restricted natural-language analytics simulator; no generated SQL execution."""
import sqlite3
import json

QUERIES = {
    "total sales": "SELECT SUM(amount) AS total_sales FROM sales",
    "sales by location": "SELECT location, SUM(amount) AS total_sales FROM sales GROUP BY location ORDER BY location",
    "sales by product": "SELECT product, SUM(amount) AS total_sales FROM sales GROUP BY product ORDER BY product",
}

def analyze(question):
    sql = QUERIES.get(question.strip().lower().rstrip("?"))
    if not sql:
        return {"status": "refused", "reason": "No approved read-only query matches."}
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE sales (location TEXT, product TEXT, amount INTEGER)")
        db.executemany("INSERT INTO sales VALUES (?,?,?)",
                       [("North","A",120),("South","A",150),("North","B",100),("South","B",90)])
        db.execute("PRAGMA query_only = ON")
        cursor = db.execute(sql)
        return {"status": "ok", "sql": sql, "columns": [c[0] for c in cursor.description],
                "rows": cursor.fetchall(), "source": "synthetic sales"}
if __name__ == "__main__":
    for q in ("total sales","sales by location","DROP TABLE sales"):
        print(json.dumps(analyze(q),indent=2))
