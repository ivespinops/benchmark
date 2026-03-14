"""
The Rule: Decorate the boundary, never the inner loop.
========================================================
Before/after example showing the correct placement of decorators.
"""

import csv
import io
import functools
import time


def log(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"  [{func.__name__}] {elapsed:.4f}s")
        return result
    return wrapper


def validate(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Simulate validation
        return func(*args, **kwargs)
    return wrapper


# ❌ BAD: Decorators on the hot path — overhead on every single row
@log
@validate
def process_row_bad(row):
    return float(row["price"]) * int(row["quantity"])


# ✅ GOOD: Bare function in the hot path — zero overhead per row
def process_row(row):
    return float(row["price"]) * int(row["quantity"])


@log
@validate
def process_csv(filepath_or_data):
    """Decorator runs ONCE at the boundary, not per row."""
    reader = csv.DictReader(io.StringIO(filepath_or_data))
    return [process_row(row) for row in reader]


# --- Demo ---

if __name__ == "__main__":
    # Simulated CSV data
    rows = 100_000
    header = "price,quantity\n"
    data = header + "".join(f"9.99,{i}\n" for i in range(1, rows + 1))

    print("=" * 55)
    print(f"Processing {rows:,} rows")
    print("=" * 55)
    print()

    # ❌ Bad: decorator on every row
    print("❌ BAD — @log @validate on process_row (per row):")
    start = time.perf_counter()
    reader = csv.DictReader(io.StringIO(data))
    results_bad = [process_row_bad(row) for row in reader]
    total_bad = time.perf_counter() - start
    print(f"  Total: {total_bad:.4f}s")
    print()

    # ✅ Good: decorator only at the boundary
    print("✅ GOOD — @log @validate on process_csv (once):")
    results_good = process_csv(data)
    print()

    print("-" * 55)
    print(f"Same result: {results_bad[:3]} ... ({len(results_bad)} rows)")
    print(f"Same result: {results_good[:3]} ... ({len(results_good)} rows)")
    print()
    print('THE RULE: "Decorate the boundary — never the inner loop."')
    print("-" * 55)
