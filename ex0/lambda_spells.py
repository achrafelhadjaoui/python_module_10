def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    """
    Sorts a list of artifacts by their power level in descending order.

    Parameters:
    artifacts (list[dict]): A list of dictionaries, where each dictionary represents an artifact with a 'name' and 'power_level'.

    Returns:
    list[dict]: A sorted list of artifacts based on their power level in descending order.
    """
    return sorted(artifacts, key=lambda x: x['power'], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    """
    Filters a list of mages based on their power level.

    Parameters:
    mages (list[dict]): A list of dictionaries, where each dictionary represents a mage with a 'name' and 'power_level'.
    min_power (int): The minimum power level required for a mage to be included in the result.

    Returns:
    list[dict]: A list of mages whose power level is greater than or equal to the specified minimum power level.
    """
    return list(filter(lambda x: x['power'] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    """
    Transforms a list of spell names by wrapping them in asterisks.

    Parameters:
    spells (list[str]): A list of spell names as strings.

    Returns:
    list[str]: A list of spell names wrapped in asterisks.
    """
    return list(map(lambda x: f"* {x} *", spells))

def mage_stats(mages: list[dict]) -> dict:
    """
    Calculates the average power level of a list of mages.

    Parameters:
    mages (list[dict]): A list of dictionaries, where each dictionary represents a mage with a 'name' and 'power_level'.

    Returns:
    dict: A dictionary containing the average power level of the mages.
    """
    res = {'max_power': max(map(lambda x: x['power'], mages)),
           'min_power': min(map(lambda x: x['power'], mages)),
           'avg_power': round(sum(map(lambda x: x['power'], mages)) / len(mages), 2)}
    return res

if __name__ == "__main__":
    artifact = [{'name': 'Fire Staff', 'power': 92, 'type': 'staff'},
                {'name': 'Ice Wand', 'power': 30, 'type': 'wand'},
                {'name': 'Crystal Orb', 'power': 85, 'type': 'orb'},
                {'name': 'Shadow Dagger', 'power': 12, 'type': 'dagger'},
                {'name': 'Lightning Spear', 'power': 75, 'type': 'spear'}]

    print("Testing artifact sorter...")
    res = artifact_sorter(artifact)
    if len(res) == 0:
        print("No artifacts found.")
    elif len(res) == 1:
        print("Only one artifact found:")
        print(res[0])
    else:
        print(f"{res[0]['name']} ({res[0]['power']}) comes before {res[1]['name']} ({res[1]['power']}).")
        
    print("\nTesting spell transformer...")
    spells = ["Fireball", "heal", "shield"]
    transformed_spells = spell_transformer(spells)
    list(map(lambda x: print(x, end=' '), transformed_spells))