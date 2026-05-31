import requests
import json
import os

# URL de la tienda
URL = "https://www.lasecte.com/collections/new"

# Tu webhook de Discord
DISCORD_WEBHOOK = "https://discord.com/api/webhooks/1510557557012434994/e_I0qcjskZkvtw5pH_ZMX5hwoSegYo_uHQv9s6Tqz4fFD9VeZLtdhiNvjtqb7W7oKJ1q"

# Archivo donde se guardan productos vistos
DATA_FILE = "seen_products.json"

# Cargar productos ya vistos
if os.path.exists(DATA_FILE):
    with open(DATA_FILE, "r") as f:
        seen_products = json.load(f)
else:
    seen_products = []

# Obtener página
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(URL, headers=headers)

# Validar respuesta
if response.status_code != 200:
    print("Error entrando a la página")
    exit()

html = response.text

# Buscar productos básicos
products = []

lines = html.split("\n")

for line in lines:
    if "products/" in line and "href" in line:
        try:
            start = line.index('href="') + 6
            end = line.index('"', start)

            link = line[start:end]

            if "/products/" in link:
                full_link = "https://www.lasecte.com" + link

                if full_link not in products:
                    products.append(full_link)

        except:
            pass

# Detectar nuevos productos
new_products = []

for product in products:
    if product not in seen_products:
        new_products.append(product)

# Enviar a Discord
for product in new_products:
    message = {
        "content": f"🚨 NUEVO PRODUCTO DETECTADO 🚨\n{product}"
    }

    requests.post(DISCORD_WEBHOOK, json=message)

# Guardar productos vistos
seen_products.extend(new_products)

with open(DATA_FILE, "w") as f:
    json.dump(seen_products, f)

print("Monitor terminado correctamente")
