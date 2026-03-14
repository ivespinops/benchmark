# Your "Clean" Python Code Is Secretly 4x Slower

Code from the video: **The Hidden Cost of Python Decorators**

## The Problem

Stacking decorators looks clean — but each `@` adds a wrapper frame to every function call. At scale (batch jobs, recursion, high-traffic APIs), the overhead compounds silently.

```
incoming request
      ↓
  @require_auth       ← frame 1
      ↓
  @log_request        ← frame 2
      ↓
  @validate_schema    ← frame 3
      ↓
  your function       ← finally runs
```

## The Benchmark

```
DECORATOR OVERHEAD BENCHMARK
Iterations: 1,000,000
==================================================

  Raw function:      0.047s
  1 decorator:       0.089s  (1.9x slower)
  3 decorators:      0.210s  (4.4x slower)

RECURSIVE CASE: fibonacci(30)
--------------------------------------------------
  Raw fibonacci(30):       0.28s
  1 decorator fib(30):     0.55s  (2.0x slower)
  3 decorators fib(30):    1.42s  (5.1x slower)
```

> Results will vary by machine. Run `benchmark.py` with your own functions.

## The Rule

**Decorate the boundary — never the inner loop.**

```python
# ❌ Decorator on every row — 3M extra frames on a million-row CSV
@log
@validate
def process_row(row):
    return row["price"] * row["quantity"]

# ✅ Decorator once at the entry point — runs once
def process_row(row):
    return row["price"] * row["quantity"]

@log
@validate
def process_csv(filepath):
    with open(filepath) as f:
        return [process_row(row) for row in csv.DictReader(f)]
```

## Files

| File | What it does |
|---|---|
| `benchmark.py` | Full `timeit` benchmark — linear + recursive cases |
| `decorator_anatomy.py` | Prints the call stack to show each wrapper frame |
| `the_rule.py` | Before/after with 100K CSV rows |

## Run it

```bash
python benchmark.py
python decorator_anatomy.py
python the_rule.py
```

No external dependencies. Python 3.8+.

## When decorators are fine

- Django views, FastAPI endpoints, Flask routes — called once per request
- CLI entry points
- Anything that runs less than ~1,000 times per second

## When to remove them

- Inside loops iterating thousands/millions of times
- Recursive functions
- Batch processing pipelines (Pandas, Scrapy, Lambda)
- Any function in your profiler's top 10

---

Every `@` is a frame, and frames accumulate.
