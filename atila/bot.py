import os
import requests
import json

TOKEN =  '9271801568:AAFof0e-uXMtV6SQaHXob1MzVrK3Amp9ZOQ'
BASE = f"https://api.telegram.org/bot{TOKEN}"
OFFSET_FILE = "/var/tmp/atila/agent/.offset"
chat_id = '7127446120'

def ler_offset():
    try:
        with open(OFFSET_FILE) as f:
            return int(f.read().strip())
    except (OSError, ValueError):
        return 0


def salvar_offset(offset):
    with open(OFFSET_FILE, "w") as f:
        f.write(str(offset))


def deletar_mensagem(chat_id, message_id):
    try:
        r = requests.post(f"{BASE}/deleteMessage", json={
            "chat_id": chat_id,
            "message_id": message_id,
        })
        print("delete:", r.text)
    except Exception as e:
        print("delete falhou:", e)


def bot():
    offset = ler_offset()

    for _ in range(20):
        try:
            r = requests.get(f"{BASE}/getUpdates", params={
                "offset": offset,
                "limit": 1,
                "timeout": 10,
            })
            data = r.json()
        except Exception as e:
            print(e)
            return ""

        if not data.get("ok") or not data.get("result"):
            print("not  range ip in chat telegram")
            return ""

        upd = data["result"][0]
        offset = upd["update_id"] + 1
        salvar_offset(offset)

        msg = upd.get("message")
        if msg and msg.get("text"):
            deletar_mensagem(msg["chat"]["id"], msg["message_id"])
            return msg["text"]

    print("so update sem texto")
    return ""






def bot_secret(secrets):



  print('enviando secrets')
   
  json_data = { 'text': secrets,'chat_id': chat_id}  
  h = {'Content-Type': 'application/json'}

  r = requests.post(BASE + '/sendMessage', headers=h ,  json=json_data)
  print(r.text)


















if __name__ == "__main__":
    print(ultima_mensagem())
