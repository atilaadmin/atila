import os




def execute_scan():

 
  port = [

'80',
'8080',
'3000',
'8000',
'20128',
]


  rate_scan  =   '1000'

  for p in port:

   if p == '80':

    rate = '100' 

   os.system(f"cd /tmp ; ./scan -c {rate}  -port {p}")
 
