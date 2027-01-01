"""Envoie des requêtes valides et invalides pendant 60 secondes."""
import random
import time
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8081"
URLS = [
    "/flowers?species=setosa",
    "/stats?species=virginica",
    "/stats?species=versicolor",
    "/stats?species=rose",             # 404
    "/flowers?species=setosa&limit=0",  # 422
]

end = time.time() + 60
while time.time() < end:
    url = random.choice(URLS)
    try:
        with urllib.request.urlopen(BASE + url, timeout=5) as r:
            print(r.status, url)
    except urllib.error.HTTPError as e:
        print(e.code, url)
    time.sleep(0.5)
