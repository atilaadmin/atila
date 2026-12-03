#add atila in cron

import requests
import os
import subprocess
import re


url_atila='https://github.com/atilaadmin/atila/raw/refs/heads/master/atila/dist/atila'


def cron():

 try:

  c =  subprocess.getoutput('crontab -l')


  r = re.search('no crontab for', c)
  if (r):
    print('atila not in crontab')
    

  rr =  re.search('atila_cron', c)
  if (rr):
   print('atila in crontab ok')
   return
  


  atila_cron  = requests.get(url_atila, timeout=5)

#  print(atila_cron.content)

  ac = open('/tmp/atila_cron.bin', 'wb')
  ac.write(atila_cron.content)
  ac.close()
  os.chmod('/tmp/atila_cron.bin', 777)
  os.system('cd /tmp ;  mv atila_cron.bin   atila_cron') 
  cmd_cron = "crontab -l ; echo '0 * * * *  bash -c  /usr/bin/pkill -9 atila_cron  ;   /tmp/./atila_cron' | crontab -"
  os.system(cmd_cron)


 
 except  Exception as e:
 
  print(  e   ) 



#cron()
