from urllib.parse import quote

DESTINATIONS = [
    "Medellin",
    "Cartagena",
    "Santa Marta",
    "Cali",
    "San Andres",
    "Barranquilla",
    "Bucaramanga",
    "Pereira",
    "Leticia",
    "Madrid",
    "Paris",
    "London",
    "Rome",
    "New York",
    "Miami",
    "Mexico City",
    "Buenos Aires",
    "Sao Paulo",
    "Tokyo",
    "Sydney"
]

def flight_search_links():
    links = []

    for destination in DESTINATIONS:
        query = quote(
            f"flights from Bogota to {destination} round trip"
        )

        url = (
            "https://www.google.com/travel/flights?q="
            + query
        )

        links.append((destination, url))

    return links
