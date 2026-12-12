import requests
import json

from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent

ORGNR = "936400604"

URL = "https://data.brreg.no/enhetsregisteret/api/enheter/{ORG_NR}".format(ORG_NR=ORGNR)
RESPONSE_PATH = BASE_DIR / "responses" / f"org_nummer_{ORGNR}.json"

response = requests.get(URL, timeout=10)

if response.status_code == 200:
    data = response.json()
    with open(RESPONSE_PATH, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
    print(f"Saved to {RESPONSE_PATH}")
else:
    print(f"Fail: {response.status_code}")
