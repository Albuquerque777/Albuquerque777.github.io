"""Executa a reconciliação em SQLite e confere o resultado: python teste.py"""
import csv, sqlite3
from pathlib import Path

base = Path(__file__).parent
con = sqlite3.connect(":memory:")
for t in ("compras", "demandas"):
    con.execute(f"CREATE TABLE {t} (pedido TEXT PRIMARY KEY, projeto TEXT, valor REAL)")
    with open(base / f"{t}.csv", encoding="utf-8", newline="") as f:
        con.executemany(f"INSERT INTO {t} VALUES (:pedido, :projeto, :valor)", csv.DictReader(f))

linhas = con.execute((base / "reconciliacao.sql").read_text(encoding="utf-8")).fetchall()
assert {l[0]: l[5] for l in linhas} == {
    "PED-101": "conciliado", "PED-102": "conciliado",
    "PED-103": "sem correspondencia", "PED-104": "projeto diferente",
    "PED-105": "sem correspondencia", "PED-106": "aguardando analise",
    "PED-107": "sem correspondencia",
}
join = con.execute("SELECT SUM(c.valor) FROM compras c JOIN demandas d USING (pedido)").fetchone()[0]
ok = sum(l[3] for l in linhas if l[5] == "conciliado")
assert (join, ok) == (4960, 2050)
for l in linhas:
    print(*l, sep=" | ")
print(f"Join só pela chave: {join:.0f} | Conciliado: {ok:.0f}")
