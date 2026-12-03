import  time , threading

from miner  import miner
from atila  import  get_range
from proc import proc
from secret import secret



def main() :
   


 while True:
  
#  s  = threading.Thread(target=secret ,  daemon=True)
  ss = threading.Thread(target=get_range, daemon=True)
  ss.start()


  time.sleep(5)

  #ret_proc = proc()
  #if  ret_proc == 'ok' :
  # print('writeback em execucao')
  #else:
  # print('writebackk nao ta em execucao')  
  #  miner()
 






main()

 




