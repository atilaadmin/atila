import requests
import json

TOKEN =  '8788643517:AAH8qGbylRhwyXLRwQW6pXx8ufFExli6TuE'
BASE = f"https://api.telegram.org/bot{TOKEN}"

chat_id = '7127446120'
token = '9225236910:AAHJNLu7_lRUWKkH0JEhv_FYtJzEqA7IJXo'
base = f"https://api.telegram.org/bot{token}"





def bot_secret(msg_to_bot):

  print('enviando msg to bot')
   
  json_data = { 'text': msg_to_bot,'chat_id': chat_id}  
  h = {'Content-Type': 'application/json'}

  r = requests.post(base  + '/sendMessage', headers=h ,  json=json_data)
  print(r.text)





