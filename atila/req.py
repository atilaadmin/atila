import  requests 
import re , urllib3


from cve import gitlab_shell 
from cve import gitea_shell
from cve import react_shell
from cve import router_shell


urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def req(url):

 url = 'http://'  +  url


 try:



   resp  = requests.get(url, timeout=10, verify=False)
 

#using regex to detect services
   r = re.search('GitLab',   resp.text)
   if (r):
     rr = re.search('gitlab',   resp.text)
     if (rr):
       rrr = re.search('<title>',   resp.text) 
       if (rrr):
          print('gitlab detected')
          gitlab_shell(  url  ) 
 ###             


   r = re.search('next',   resp.text)
   if (r):
     rr = re.search('create next app',   resp.text)
     if (rr):
       rrr = re.search('</',   resp.text) 
       if (rrr):
          print('react  detected')
          react_shell( url )     
###

   r = re.search('Gitea',   resp.text)
   if (r):
     rr = re.search('gitea',   resp.text)
     if (rr):
       rrr = re.search('<title>',   resp.text) 
       if (rrr):
          print('gitea  detected')
          gitea_shell()     

##
   

   r = re.search('9Router',   resp.text)
   if (r):
     rr = re.search('</script',   resp.text)
     if (rr):
       rrr = re.search('undefined',   resp.text) 
       if (rrr):
          print('9router   detected')

          router_shell( url )

          






 except  Exception as err:
   print('err')









#req('http://127.0.0.1:20128')
 
