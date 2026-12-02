
import os




def execute_scan():

 
  port = [

'3000',
'8080',

]

  for p in port:

   os.system(f"cd /tmp ; ./scan -port {p}")
 
