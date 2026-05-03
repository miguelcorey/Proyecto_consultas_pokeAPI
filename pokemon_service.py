from api_client import get_resource


def get_pokemon(identifier):
    identifier = str(identifier).lower().strip()
    return get_resource(f"pokemon/{identifier}")


def get_pokemon_summary(identifier):
    pokemon = get_pokemon(identifier)

    if pokemon is None:
        return None

    types = []
    for item in pokemon["types"]:
        types.append(item["type"]["name"])

    abilities = []
    for item in pokemon["abilities"]:
        abilities.append(item["ability"]["name"])

    stats = {}
    for item in pokemon["stats"]:
        stat_name = item["stat"]["name"]
        base_stat = item["base_stat"]
        stats[stat_name] = base_stat


    summary = {
        "id": pokemon["id"],
        "name": pokemon["name"],
        "height": pokemon["height"],
        "weight": pokemon["weight"],
        "types": types,
        "abilities": abilities,
        "stats": stats
    }

    return summary
def comparar_pokemon(pokemon1, pokemon2):
    summary1 = get_pokemon_summary(pokemon1)
    summary2 = get_pokemon_summary(pokemon2)

    attack1 = summary1["stats"]["attack"]
    attack2 = summary2["stats"]["attack"]

    if attack1 > attack2:
        return f"{summary1['name']} tiene mayor ataque."
    elif attack2 > attack1:
        return f"{summary2['name']} tiene mayor ataque."
    else:
        return "Ambos Pokémon tienen el mismo ataque."