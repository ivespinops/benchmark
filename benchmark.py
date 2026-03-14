"""
Decorator Performance Benchmark
================================
The benchmark code from: "Your 'Clean' Python Code Is Secretly 4x Slower"

Run it yourself:
    python benchmark.py

Swap in your own functions to test your actual hot paths.
"""

import timeit
import functools


# --- The decorator (does nothing extra — pure overhead measurement) ---

def decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


# --- Three versions of the same function ---

def process_raw(value):
    return value * 2


@decorator
def process_one(value):
    return value * 2


@decorator
@decorator
@decorator
def process_triple(value):
    return value * 2


# --- Benchmark: 1,000,000 iterations ---

ITERATIONS = 1_000_000

def bench_raw():
    for i in range(ITERATIONS):
        process_raw(i)

def bench_one():
    for i in range(ITERATIONS):
        process_one(i)

def bench_triple():
    for i in range(ITERATIONS):
        process_triple(i)


if __name__ == "__main__":
    print("=" * 50)
    print("DECORATOR OVERHEAD BENCHMARK")
    print(f"Iterations: {ITERATIONS:,}")
    print("=" * 50)
    print()

    runs = 5

    t_raw = timeit.timeit(bench_raw, number=runs) / runs
    print(f"  Raw function:      {t_raw:.4f}s")

    t_one = timeit.timeit(bench_one, number=runs) / runs
    print(f"  1 decorator:       {t_one:.4f}s  ({t_one/t_raw:.1f}x slower)")

    t_triple = timeit.timeit(bench_triple, number=runs) / runs
    print(f"  3 decorators:      {t_triple:.4f}s  ({t_triple/t_raw:.1f}x slower)")

    print()
    print("-" * 50)
    print()

    # --- Recursive case: Fibonacci ---

    print("RECURSIVE CASE: fibonacci(30)")
    print("-" * 50)

    def fib_raw(n):
        if n <= 1:
            return n
        return fib_raw(n - 1) + fib_raw(n - 2)

    @decorator
    def fib_one(n):
        if n <= 1:
            return n
        return fib_one(n - 1) + fib_one(n - 2)

    @decorator
    @decorator
    @decorator
    def fib_triple(n):
        if n <= 1:
            return n
        return fib_triple(n - 1) + fib_triple(n - 2)

    runs_fib = 3

    t_fib_raw = timeit.timeit(lambda: fib_raw(30), number=runs_fib) / runs_fib
    print(f"  Raw fibonacci(30):       {t_fib_raw:.4f}s")

    t_fib_one = timeit.timeit(lambda: fib_one(30), number=runs_fib) / runs_fib
    print(f"  1 decorator fib(30):     {t_fib_one:.4f}s  ({t_fib_one/t_fib_raw:.1f}x slower)")

    t_fib_triple = timeit.timeit(lambda: fib_triple(30), number=runs_fib) / runs_fib
    print(f"  3 decorators fib(30):    {t_fib_triple:.4f}s  ({t_fib_triple/t_fib_raw:.1f}x slower)")

    print()
    print("=" * 50)
    print("THE RULE: Decorate the boundary, never the inner loop.")
    print("=" * 50)
