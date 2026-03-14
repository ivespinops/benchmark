"""
Anatomy of a Wrapped Call
==========================
Visual explanation of what Python executes when you stack decorators.
"""

import functools


# --- What your code looks like ---

def require_auth(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Check authentication
        print("  → require_auth: checking credentials...")
        result = func(*args, **kwargs)
        print("  ← require_auth: done")
        return result
    return wrapper


def log_request(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Log the request
        print("  → log_request: logging...")
        result = func(*args, **kwargs)
        print("  ← log_request: done")
        return result
    return wrapper


def validate_schema(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Validate input
        print("  → validate_schema: validating...")
        result = func(*args, **kwargs)
        print("  ← validate_schema: done")
        return result
    return wrapper


@require_auth
@log_request
@validate_schema
def create_user(request):
    print("  ★ create_user: ACTUAL FUNCTION RUNS")
    return {"status": "created", "user": request["name"]}


# --- See the call stack in action ---

if __name__ == "__main__":
    print("=" * 55)
    print("CALL STACK: 3 decorators on create_user()")
    print("=" * 55)
    print()

    # What Python actually does:
    # create_user = require_auth(log_request(validate_schema(create_user)))
    #
    #   incoming request
    #         ↓
    #   @require_auth      ← frame 1
    #         ↓
    #   @log_request       ← frame 2
    #         ↓
    #   @validate_schema   ← frame 3
    #         ↓
    #   your function      ← finally runs

    result = create_user({"name": "Alice"})

    print()
    print(f"Result: {result}")
    print()
    print("-" * 55)
    print("3 extra frames before your code does anything useful.")
    print("-" * 55)
