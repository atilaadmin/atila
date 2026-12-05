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


  sc = os.system('/tmp/scan')

  if sc != 0 :

    print('scan not  found')
    scan_byte = requests.get(url_scan, timeout=10)
    print(scan_byte.content)







execute_scan()
