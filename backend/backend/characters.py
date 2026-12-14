from typing import Dict, List


characters: Dict[str, dict] = {}


def create_character(
    name: str,
    age: int,
    appearance: str,
    clothing: str,
    personality: str
):
    if not name.strip():
        raise ValueError("Character name is required")

    character = {
        "name": name,
        "age": age,
        "appearance": appearance,
        "clothing": clothing,
        "personality": personality
    }

    characters[name.lower()] = character
    return character


def get_characters() -> List[dict]:
    return list(characters.values())


def get_character(name: str):
    return characters.get(name.lower())
