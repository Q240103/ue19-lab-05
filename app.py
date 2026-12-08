"""Affiche une blague aléatoire récupérée depuis l'API publique Official Joke API."""

import sys

import requests

API_URL = "https://official-joke-api.appspot.com/random_joke"
TIMEOUT_SECONDS = 10


def get_joke():
    """Interroge l'API et retourne la blague sous forme de dictionnaire."""
    response = requests.get(API_URL, timeout=TIMEOUT_SECONDS)
    response.raise_for_status()
    return response.json()


def main():
    try:
        joke = get_joke()
    except requests.exceptions.RequestException as error:
        print(f"Erreur lors de l'appel à l'API : {error}", file=sys.stderr)
        return 1

    print(joke["setup"])
    print(joke["punchline"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
