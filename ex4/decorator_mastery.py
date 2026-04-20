from functools import wraps
from typing import Callable
import time


# -----------------------------
# 1. spell_timer
# -----------------------------
def spell_timer(func: Callable) -> Callable:

    @wraps(func)
    def wrapper():
        print(f"Casting {func.__name__}...")
        start = time.time()

        result = func()

        end = time.time()
        print(f"Spell completed in {end - start:.3f} seconds")
        return result

    return wrapper


# -----------------------------
# 2. power_validator
# -----------------------------
def power_validator(min_power: int) -> Callable:

    def decorator(func: Callable) -> Callable:

        @wraps(func)
        def wrapper(self, spell_name: str, power: int):
            if power >= min_power:
                return func(self, spell_name, power)
            return "Insufficient power for this spell"

        return wrapper

    return decorator


# -----------------------------
# 3. retry_spell
# -----------------------------
def retry_spell(max_attempts: int) -> Callable:

    def decorator(func: Callable) -> Callable:

        @wraps(func)
        def wrapper():
            for attempt in range(1, max_attempts + 1):
                try:
                    return func()
                except Exception:
                    if attempt < max_attempts:
                        print(f"Spell failed, retrying... (attempt {attempt}/{max_attempts})")
                    else:
                        return f"Spell casting failed after {max_attempts} attempts"

        return wrapper

    return decorator


# -----------------------------
# 4. MageGuild
# -----------------------------
class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return len(name) >= 3 and all(c.isalpha() or c.isspace() for c in name)

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


# -----------------------------
# TESTING
# -----------------------------
if __name__ == "__main__":

    print("Testing spell timer...")

    @spell_timer
    def fireball():
        time.sleep(0.1)
        return "Fireball cast!"

    result = fireball()
    print("Result:", result)

    print("Testing retrying spell...")

    attempts = {"count": 0}

    @retry_spell(3)
    def unstable_spell():
        attempts["count"] += 1
        if attempts["count"] < 3:
            raise ValueError("Fail")
        return "Waaaaaaagh spelled !"

    print(unstable_spell())

    print("Testing MageGuild...")

    print(MageGuild.validate_mage_name("Ali"))
    print(MageGuild.validate_mage_name("A1"))

    mage = MageGuild()
    print(mage.cast_spell("Lightning", 15))
    print(mage.cast_spell("Lightning", 5))