from operator import contains

from pokemon_service import get_pokemon_summary
from pokemon_service import comparar_pokemon


def show_pokemon(summary):
    print("\n--- Información del Pokémon ---")
    print("Nombre:", summary["name"])
    print("ID:", summary["id"])
    print("Altura:", summary["height"])
    print("Peso:", summary["weight"])
    print("Tipos:", ", ".join(summary["types"]))
    print("Habilidades:", ", ".join(summary["abilities"]))

    print("\nStats:")
    for stat_name, value in summary["stats"].items():
        print(f"- {stat_name}: {value}")


def main():
    while True:
        pokemon = input("\nEscribe un Pokémon o 'salir': ").lower().strip()

        if pokemon == "salir":
            print("Programa finalizado.")
            break

        summary = get_pokemon_summary(pokemon)

        if summary is None:
            print("No se encontró ese Pokémon.")
        else:
            show_pokemon(summary)

            respuesta_comparar = input(
                "\n¿Quieres comparar el ataque de este Pokémon con otro? sí/no: "
            ).lower().strip()

            if respuesta_comparar in ["sí", "si", "s"]:
                pokemon2 = input("Escribe el segundo Pokémon: ").lower().strip()

                resultado = comparar_pokemon(pokemon, pokemon2)
                print(resultado)

            elif respuesta_comparar == "no":
                print("No se compara. Puedes consultar otro Pokémon.")

            else:
                print("Respuesta no reconocida. Volviendo a la consulta.")

    print("Fin del programa.")



if __name__ == "__main__":
    main()