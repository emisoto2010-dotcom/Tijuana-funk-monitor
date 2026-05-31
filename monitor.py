import requests
import json
import os

URL = "https://lasecte.com/products.json?limit=20"
DISCORD_WEBHOOK = "https://discord.com/api/webhooks/1510557557012434994/e_I0qcjskZkvtw5pH_ZMX5hwoSegYo_uHQv9s6Tqz4fFD9VeZLtdhiNvjtqb7W7oKJ1q"
DB_FILE = "productos_vistos.json"

def cargar_vistos():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            return set(json.load(f))
    return set()

def guardar_vistos(vistos):
    with open(DB_FILE, "w") as f:
        json.dump(list(vistos), f)

def enviar_discord(texto):
    requests.post(DISCORD_WEBHOOK, json={"content": texto})

vistos = cargar_vistos()

r = requests.get(URL, timeout=15)
data = r.json()

productos = data.get("products", [])
nuevos = []

for producto in productos:
    producto_id = str(producto["id"])

    if producto_id not in vistos:
        nuevos.append(producto)
        vistos.add(producto_id)

if not os.path.exists(DB_FILE):
    guardar_vistos(vistos)
    enviar_discord("✅ Monitor LaSecte iniciado. Ya guardé los productos actuales.")
else:
    for producto in nuevos:
        titulo = producto["title"]
        handle = producto["handle"]
        link = f"https://lasecte.com/products/{handle}"

        enviar_discord(f"🔥 Nuevo producto en LaSecte\n\n{titulo}\n{link}")

    guardar_vistos(vistos)

print(f"Revisión terminada. Productos nuevos: {len(nuevos)}")
