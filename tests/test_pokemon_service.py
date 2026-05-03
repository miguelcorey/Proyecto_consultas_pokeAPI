from pokemon_service import get_pokemon_summary


def test_get_existing_pokemon():
    summary = get_pokemon_summary("pikachu")

    assert summary is not None
    assert summary["name"] == "pikachu"
    assert summary["id"] == 25
    assert "electric" in summary["types"]


def test_get_non_existing_pokemon():
    summary = get_pokemon_summary("pokemon_inexistente_123")

    assert summary is None