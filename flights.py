
from urllib.parse import quote


DESTINATIONS = [
    "Medellin",
    "Cartagena",
    "Santa Marta",
    "Cali",
    "San Andres",
    "Madrid",
    "Paris",
    "Miami",
    "New York",
    "Buenos Aires"
]


def flight_search_links():
    links = []

    for destination in DESTINATIONS:
        query = quote(
            f"round trip flights from Bogota to {destination}"
        )

        url = (
            "https://www.google.com/travel/flights?q="
            + query
        )

        links.append((destination, url))

    return links


def buscar_vuelo_prueba():
    return (
        "Jarvis está funcionando correctamente. "
        "Las dos funciones están disponibles. "
        "La consulta de precios reales todavía está pendiente."
    )
