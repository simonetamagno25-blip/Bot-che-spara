import requests
import asyncio
import time

class Bot:
    
    def __init__(self, nome):
        self.nome = nome
        risposta = requests.get(f"https://sososisi.isonlab.net/api/auth?name={self.nome}")
        self.codice = risposta.json()["code"]
        print(f"Codice: {self.codice}")
        self.bersaglio = "Bot_1"
        self.visibile = False

    async def fai_ping(self):
        prossimo = time.time() + 5
        while True:
            attesa = prossimo - time.time()
            if attesa > 0:
                await asyncio.sleep(attesa)
                
            prossimo += 5 
            
            giocatori = await asyncio.to_thread(requests.get, f"https://sososisi.isonlab.net/api/players?code={self.codice}")
            dati = giocatori.json()
            
            if "players" not in dati:
                print("Errore:", dati)
                break
                
            lista = dati["players"]
            self.visibile = len(lista) >= 3
            stato = "visible" if self.visibile else "invisible"
            
            ping = await asyncio.to_thread(requests.get, f"https://sososisi.isonlab.net/api/ping?code={self.codice}&visible={stato}")
            print("Ping:", ping.text)
            
            self.bersaglio = "Bot_1"
            for g in lista:
                if g["visible"] and g["name"] != self.nome:
                    self.bersaglio = g["name"]
                    break

    async def spara(self):
        while True:
            await asyncio.sleep(1)
            if self.visibile:
                colpo = await asyncio.to_thread(requests.get, f"https://sososisi.isonlab.net/api/fire?code={self.codice}&target={self.bersaglio}")
                print("Sparo:", colpo.text)

    async def start(self):
        await asyncio.gather(self.fai_ping(), self.spara())

giocatore = Bot("Andrea")
asyncio.run(giocatore.start())