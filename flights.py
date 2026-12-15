
import requests
import json
from datetime import date, timedelta
from urllib.parse import quote

URL = "https://mcp.octotrip.app/flights/mcp"

HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream"
}

def consultar(datos):
    r = requests.post(URL, json=datos, headers=HEADERS, timeout=60)
    r.raise_for_status()

    for linea in r.text.splitlines():
        if linea.startswith("data:"):
            return json.loads(linea[5:].strip())

    return r.json()

def flight_search_links():
    destinos = ["Medellin", "Cartagena", "Madrid"]
    return [
        (d, "https://www.google.com/travel/flights?q=" +
         quote(f"round trip flights from Bogota to {d}"))
        for d in destinos
    ]

def buscar_vuelo_prueba():
    salida = date.today() + timedelta(days=30)
    regreso = salida + timedelta(days=7)

    inicial = consultar({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2025-03-26",
            "capabilities": {},
            "clientInfo": {"name": "Jarvis", "version": "1.0"}
        }
    })

    resultado = consultar({
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/call",
        "params": {
            "name": "search",
            "arguments": {
                "origin": "BOG",
                "destination": "MDE",
                "departure_date": salida.isoformat(),
                "return_date": regreso.isoformat(),
                "adults": 1,
                "trip_class": "Y",
                "currency": "COP",
                "locale": "es"
            }
        }
    })

    if "error" in resultado:
        raise Exception(str(resultado["error"]))

    contenido = resultado.get("result", {}).get("content", [])

    if not contenido:
        return json.dumps(resultado, ensure_ascii=False)

    return "\n".join(
        item.get("text", "")
        for item in contenido
    )
