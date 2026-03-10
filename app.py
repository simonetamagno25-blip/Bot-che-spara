import requests
import time

response = requests.get("https://sososisi.isonlab.net/api/auth?name=Andrea")
dati = response.json()

codice = dati["code"]
print(f"Ricevuto codice: {codice}")

sparare = requests.get(f"https://sososisi.isonlab.net/api/fire?code={codice}&target=Bot_1")


info ={
"ok": "true",
"name": "Andrea",
"code": "AB12CD34",
"pingEverySeconds": 5
}


while True:
    time.sleep(5)
    response = requests.get(f"https://sososisi.isonlab.net/api/ping?code={codice}&visible=visible")
    print(response.text)
    sparare = requests.get(f"https://sososisi.isonlab.net/api/fire?code={codice}&target=Bot_1")
