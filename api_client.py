import time
import requests

for attempt in range(5):
    response = requests.post(API_URL, json=payload)

    if response.status_code == 200:
        break
    elif response.status_code == 503:
        time.sleep(2 ** attempt)  # exponential backoff
    else:
        raise Exception(response.text)
