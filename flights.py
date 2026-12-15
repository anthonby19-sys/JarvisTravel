import requests
import json

URL = "https://mcp.octotrip.app/flights/mcp"

def buscar_vuelo_prueba():
    datos = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "search",
            "arguments": {
                "origin": "BOG",
                "destination": "MDE",
                "departure_date": "2027-01-15",
                "return_date": "2027-01-22",
                "adults": 1,
                "trip_class": "Y",
                "currency": "COP",
                "locale": "es"
            }
        }
    }

    respuesta = requests.post(
        URL,
        json=datos,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream"
        },
        timeout=60
    )

    respuesta.raise_for_status()

    for linea in respuesta.text.splitlines():
        if linea.startswith("data:"):
            resultado = json.loads(linea[5:].strip())
            contenido = resultado.get("result", {}).get("content", [])
            if contenido:
                return contenido[0].get("text", "Sin resultados")

    return respuesta.text
