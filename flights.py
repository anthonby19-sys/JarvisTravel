
import requests
import json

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

def buscar_vuelo_prueba():
    consultar({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2025-03-26",
            "capabilities": {},
            "clientInfo": {"name": "Jarvis", "version": "1.0"}
        }
    })

    consultar({
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/list"
    })

    resultado = consultar({
        "jsonrpc": "2.0",
        "id": 3,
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
    })

    return json.dumps(resultado, ensure_ascii=False, indent=2)
