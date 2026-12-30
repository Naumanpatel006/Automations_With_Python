import pandas as pd
import requests
from io import StringIO

url = "https://en.wikipedia.org/wiki/The_Simpsons"

headers = {
    "User-Agent": "NaumanLearningScript/1.0 (personal learning project)"
}

response = requests.get(url, headers=headers, timeout=20)

response.raise_for_status()

simpsons = pd.read_html(StringIO(response.text))

print(simpsons[0])

print(response.status_code)