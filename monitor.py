import requests
import time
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

def enviar_discord(producto):
    titulo = producto["title"]
    handle = producto["handle"]

    link = f"https://lasecte.com/products/{handle}"

    mensaje = {
        "content": f"🔥 Nuevo producto detectado\n\n{titulo}\n{link}"
    }

    requests.post(DISCORD_WEBHOOK, json=mensaje)

vistos = cargar_vistos()

while True:
    try:
        r = requests.get(URL, timeout=10)
        data = r.json()

        for producto in data["products"]:
            producto_id = str(producto["id"])

            if producto_id not in vistos:
                enviar_discord(producto)
                vistos.add(producto_id)

        guardar_vistos(vistos)

    except Exception as e:
        print("Error:", e)

    time.sleep(60)
