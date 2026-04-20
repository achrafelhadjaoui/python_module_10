from typing import Callable, List


# -----------------------------
# Base Spells (examples)
# -----------------------------
def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} damage"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def lightning(target: str, power: int) -> str:
    return f"Lightning strikes {target} for {power} damage"


# -----------------------------
# 1. spell_combiner
# -----------------------------
def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined_spell(target: str, power: int):
        result1 = spell1(target, power)
        result2 = spell2(target, power)
        return (result1, result2)  # must return tuple

    return combined_spell


# -----------------------------
# 2. power_amplifier
# -----------------------------
def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified_spell(target: str, power: int):
        new_power = power * multiplier
        return base_spell(target, new_power)

    return amplified_spell


# -----------------------------
# 3. conditional_caster
# -----------------------------
def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def conditional_spell(target: str, power: int):
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"

    return conditional_spell


# -----------------------------
# 4. spell_sequence
# -----------------------------
def spell_sequence(spells: List[Callable]) -> Callable:
    def sequence_spell(target: str, power: int):
        results = []
        for spell in spells:
            results.append(spell(target, power))
        return results

    return sequence_spell


# -----------------------------
# Example Condition
# -----------------------------
def is_strong_enough(target: str, power: int) -> bool:
    return power >= 10


# -----------------------------
# MAIN TEST / DEMO
# -----------------------------
if __name__ == "__main__":

    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    result = combined("Dragon", 10)
    print("Combined spell result:", result)

    print("\nTesting power amplifier...")
    amplified = power_amplifier(fireball, 3)
    print("Original:", fireball("Dragon", 10))
    print("Amplified:", amplified("Dragon", 10))

    print("\nTesting conditional caster...")
    conditional = conditional_caster(is_strong_enough, lightning)
    print("Weak cast:", conditional("Goblin", 5))
    print("Strong cast:", conditional("Goblin", 15))

    print("\nTesting spell sequence...")
    sequence = spell_sequence([fireball, heal, lightning])
    results = sequence("Orc", 12)
    print("Sequence results:")
    for r in results:
        print("-", r)