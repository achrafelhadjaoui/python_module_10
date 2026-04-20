from functools import reduce, partial, lru_cache, singledispatch
from operator import add, mul
from typing import Callable, Any


# -----------------------------
# 1. spell_reducer
# -----------------------------
def spell_reducer(spells: list[int], operation: str) -> int:

    if not spells:
        return 0

    if operation == "add":
        return reduce(add, spells)
    elif operation == "multiply":
        return reduce(mul, spells)
    elif operation == "max":
        return reduce(lambda x, y: x if x > y else y, spells)
    elif operation == "min":
        return reduce(lambda x, y: x if x < y else y, spells)
    else:
        raise ValueError("Invalid operation")


# -----------------------------
# 2. partial_enchanter
# -----------------------------
def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:

    fire = partial(base_enchantment, 50, "Fire")
    ice = partial(base_enchantment, 50, "Ice")
    lightning = partial(base_enchantment, 50, "Lightning")

    return {
        "fire": fire,
        "ice": ice,
        "lightning": lightning
    }


# Example base enchantment (used internally)
def base_enchantment(power: int, element: str, target: str) -> str:
    return f"{element} enchantment hits {target} with {power} power"


# -----------------------------
# 3. memoized_fibonacci
# -----------------------------
@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


# -----------------------------
# 4. spell_dispatcher
# -----------------------------
def spell_dispatcher() -> Callable[[Any], str]:

    @singledispatch
    def dispatch(spell) -> str:
        return "Unknown spell type"

    @dispatch.register
    def _(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @dispatch.register
    def _(spell: str) -> str:
        return f"Enchantment: {spell}"

    @dispatch.register
    def _(spell: list) -> str:
        return f"Multi-cast: {len(spell)} spells"

    return dispatch


# -----------------------------
# TESTING (MATCH OUTPUT)
# -----------------------------
if __name__ == "__main__":

    print("Testing spell reducer...")
    spells = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(spells, 'add')}")
    print(f"Product: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")

    print("Testing memoized fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")

    print("Testing spell dispatcher...")
    dispatcher = spell_dispatcher()

    print(dispatcher(42))
    print(dispatcher("fireball"))
    print(dispatcher([1, 2, 3]))
    print(dispatcher(3.14))  # unknown