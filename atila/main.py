import  time , threading , random

from miner  import miner
from atila  import  get_range
from proc import proc
from secret import secret


def main() :
   

 while True:
  
#  s  = threading.Thread(target=secret ,  daemon=True)


  ss = threading.Thread(target=get_range, daemon=True)
  ss.start()


   








  n_sleep = random.randint(1, 10)   # 1 a 10, inclusive
  print(n_sleep)
  time.sleep(n_sleep)

  
#sleep random  num






main()

 




