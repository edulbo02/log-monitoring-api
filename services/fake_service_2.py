import requests
from datetime import datetime
import random
import time

URL = "http://127.0.0.1:8000/logs"
TOKEN = "token_service_2"

severities = ["INFO", "WARNING", "ERROR"]

while True:
    log = {
"timestamp": datetime.utcnow().isoformat(),
"service": "payment-service",
"severity": random.choice(severities),
"message": "Pago sospechosamente exitoso."
}


    headers = {
        "Authorization": f"Token {TOKEN}"
    }

    response = requests.post(URL, json=[log], headers=headers)
    print(response.json())

    time.sleep(5)

