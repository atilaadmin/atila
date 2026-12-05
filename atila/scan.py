import os




def execute_scan():

 
  port = [

'8080',
'3000',
'8000',
'20128',
'8000',
'8787',
'7860' , 
'10000',
'8983',
'8081',

]


  rate_scan  =   '1000'

  for p in port:

   os.system(f"cd /tmp ; ./scan -c  {rate_scan}  -port {p}")
 
