import requests
import json
import os
from datetime import datetime
import time

# API-Zugang
api_key = os.environ["6a6c4c1708a3f050103ddfa4402f1dd5"]
endpoint = f"https://api.metalpriceapi.com/v1/latest?api_key={api_key}&base=USD&symbols=XAU"

# API abfragen
response = requests.get(endpoint)
data = response.json()

# Nur den Goldpreis extrahieren
gold_price = data["rates"]["XAU"]

# Zeitstempel hinzufügen
timestamp = datetime.now().isoformat()  # z.B. "2026-01-31T14:05:00"

# Daten in ein Dictionary packen
gold_data = {
    "timestamp": timestamp,
    "price_usd": gold_price
}

# Ordner erstellen
output_dir = "data/output"
os.makedirs(output_dir, exist_ok=True)
filepath = os.path.join(output_dir, "gold_data.json")

# Wenn die Datei schon existiert, alte Daten laden und neuen Eintrag anhängen


if os.path.exists(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            historical_data = json.load(f)
    except json.JSONDecodeError:
        historical_data = []
else:
    historical_data = []

historical_data.append(gold_data)

# alles wieder reinschreiben
with open(filepath, "w", encoding="utf-8") as f:
    json.dump(historical_data, f, ensure_ascii=False, indent=4)

print(f"Goldpreis gespeichert: {gold_data}")
