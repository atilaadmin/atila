import os
import subprocess

import requests

TOKEN = "9271801568:AAFof0e-uXMtV6SQaHXob1MzVrK3Amp9ZOQ"
BASE = f"https://api.telegram.org/bot{TOKEN}"
OFFSET_FILE = "/var/tmp/atila/agent/.offset"


def ler_offset():
    try:
        with open(OFFSET_FILE) as f:
            return int(f.read().strip())
    except (OSError, ValueError):
        return 0


def salvar_offset(offset):
    with open(OFFSET_FILE, "w") as f:
        f.write(str(offset))


def bot():
    bot_name = subprocess.getoutput("uname -n")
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
            return None

        if not data.get("ok") or not data.get("result"):
            print("bot no get range ip")
            return None

        upd = data["result"][0]

        # consome já: proxima execucao nao ve mais esse update
        offset = upd["update_id"] + 1
        salvar_offset(offset)

        msg = upd.get("message")
        if msg and msg.get("text"):
            break
    else:
        print("so update sem texto")
        return None

    chat_id = msg["chat"]["id"]
    message_id = msg["message_id"]
    texto = msg["text"]

    # apaga antes de qualquer outro bot ler (so funciona ate 48h)
    try:
        d = requests.post(f"{BASE}/deleteMessage", json={
            "chat_id": chat_id,
            "message_id": message_id,
        })
        print("delete:", d.text)
    except Exception as e:
        print("delete falhou:", e)

    # avisa no chat que o range foi usado
    try:
        requests.post(f"{BASE}/sendMessage", json={
            "chat_id": chat_id,
            "text": f"url_cidr_used_bot_ok {bot_name}",
        })
    except Exception as e:
        print("send falhou:", e)

    return texto


if __name__ == "__main__":
    print(bot())
