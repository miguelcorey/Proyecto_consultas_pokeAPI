# Proyecto PokeAPI con Python

## Descripción del proyecto

Este proyecto tiene como objetivo practicar el consumo de APIs utilizando Python. Para ello, se utiliza la **PokeAPI**, una API pública que permite consultar información sobre Pokémon, como su nombre, ID, tipos, estadísticas y otros datos relacionados.

El proyecto está pensado como una práctica para mejorar la lógica de programación, el pensamiento crítico y la estructura de código al trabajar con solicitudes HTTP, manejo de respuestas, errores y pruebas automatizadas.

## Objetivo de la práctica

El objetivo principal de este proyecto es aprender a consumir una API externa desde Python y organizar el código de forma clara, separando responsabilidades entre archivos.

Durante la práctica se busca:

- Realizar solicitudes HTTP a una API.
- Obtener información de Pokémon desde PokeAPI.
- Procesar respuestas en formato JSON.
- Manejar errores cuando un Pokémon no existe o la API no responde.
- Crear funciones reutilizables.
- Practicar pruebas automatizadas con `pytest`.
- Comparar información entre dos Pokémon, como su estadística de ataque.

## Tecnologías utilizadas

- **Python**: lenguaje principal del proyecto.
- **PyCharm**: entorno de desarrollo utilizado para escribir y ejecutar el código.
- **Requests**: librería utilizada para realizar solicitudes HTTP a la API.
- **Pytest**: herramienta utilizada para crear y ejecutar pruebas automatizadas.
- **PokeAPI**: API pública utilizada como fuente de datos.
- **Git y GitHub**: herramientas utilizadas para el control de versiones y almacenamiento del proyecto.

## Estructura del proyecto

```text
proyecto_pokeapi/
│
├── main.py
├── api_client.py
├── pokemon_service.py
├── test_pokemon_service.py
├── requirements.txt
└── README.md