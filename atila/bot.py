import os
import requests
import json

TOKEN =  '8788643517:AAH8qGbylRhwyXLRwQW6pXx8ufFExli6TuE'
BASE = f"https://api.telegram.org/bot{TOKEN}"
OFFSET_FILE = "offset.txt"
chat_id = '7127446120'
token = '9225236910:AAHJNLu7_lRUWKkH0JEhv_FYtJzEqA7IJXo'
base = f"https://api.telegram.org/bot{token}"
 

import os
import requests



def ler_offset():
    try:
        with open(OFFSET_FILE) as f:
            return int(f.read().strip())
    except (OSError, ValueError):
        return 0


def salvar_offset(offset):
    try:
        with open(OFFSET_FILE, "w") as f:
            f.write(str(offset))
    except OSError as e:
        print("falha ao salvar offset:", e)


def deletar_mensagem(chat_id, message_id):
    try:
        r = requests.post(f"{BASE}/deleteMessage", json={
            "chat_id": chat_id,
            "message_id": message_id,
        }, timeout=10)
        if not r.ok:
            print("delete falhou:", r.status_code, r.text)
            return  "delete_not_ok"
    except requests.RequestException as e:
        print("delete erro de rede:", e)

        return "delete_not_ok"


def bot():
    offset = ler_offset()

    for _ in range(20):
        try:
            r = requests.get(f"{BASE}/getUpdates", params={
                "offset": offset,
                "limit": 1,
                "timeout": 20,
            }, timeout=20)
            data = r.json()
        except (requests.RequestException, ValueError) as e:
            print("getUpdates erro:", e)
            return ""

        if not data.get("ok") or not data.get("result"):
            print("sem ips  disponveis")
            return ""

        upd = data["result"][0]
        offset = upd["update_id"] + 1
        salvar_offset(offset)

        msg = upd.get("message")
        if msg and msg.get("text"):
            dm = deletar_mensagem(msg["chat"]["id"], msg["message_id"])
            if dm  == 'delete_not_ok':
                
              
               return

            return msg["text"]

    print("20 updates sem texto")
    return ""






def bot_secret(msg_to_bot):

  print('enviando msg to bot')
   
  json_data = { 'text': msg_to_bot,'chat_id': chat_id}  
  h = {'Content-Type': 'application/json'}

  r = requests.post(base  + '/sendMessage', headers=h ,  json=json_data)
  print(r.text)





