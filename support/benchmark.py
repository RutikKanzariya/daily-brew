"""Time searches on 1 lakh orders, with and without indexes. Run: python support/benchmark.py.. measures the SPeed."""
import tempfile
import time
from pathlib import Path

import core
import generate_data as gen


def average_ms(db, queries):
    start = time.perf_counter()
    for q in queries:
        core.search(db, q)
    return (time.perf_counter() - start) / len(queries) * 1000


with tempfile.TemporaryDirectory() as folder:
    rows = gen.generate(100_000)
    gen.write_csv(Path(folder) / "orders.csv", gen.HEADER, rows)
    gen.write_csv(Path(folder) / "tickets.csv", ["a"] * 6, gen.TICKETS)
    db = core.connect(":memory:", folder)
    sample = rows[1000::2000]
    shipped = [r for r in sample if r[6]]
    kinds = {"order ID": [r[0] for r in sample], "phone": [r[1] for r in sample],
             "AWB": [r[6] for r in shipped]}
    with_index = {k: average_ms(db, v) for k, v in kinds.items()}
    db.executescript("DROP INDEX idx_orders_phone; DROP INDEX idx_orders_awb;")
    without = {k: average_ms(db, v) for k, v in kinds.items()}
    print("search by  | with indexes | without phone/AWB indexes   (average ms, 1,00,000 orders)")
    for k in kinds:
        print(f"{k:10} | {with_index[k]:12.3f} | {without[k]:.3f}")
