import requests
from requests.exceptions import RequestException

from config import BASE_URL, TIMEOUT


def get_resource(endpoint, params=None):
    url = f"{BASE_URL}/{endpoint.lstrip('/')}"

    try:
        response = requests.get(url, params=params, timeout=TIMEOUT)

        if response.status_code == 200:
            return response.json()

        if response.status_code == 404:
            return None

        print(f"Error inesperado. Código: {response.status_code}")
        return None

    except RequestException as error:
        print(f"Error de conexión: {error}")
        return None