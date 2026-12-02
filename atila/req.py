import  requests 
import re


from cve import gitlab_shell 
from cve import gitea_shell
from cve import react_shell
from cve import router_shell

from rce.livewire_rce   import  live_shell 




#detec service

def   req(url):

   resp  = requests.get(url, timeout=10, verify=False)
 #  print(resp.text)
 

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
   r = re.search('livewire/update',   resp.text)
   if (r):
     rr = re.search('Livewire',   resp.text)
     if (rr):
       rrr = re.search('</',   resp.text) 
       if (rrr):
          print('livewire   detected')
          live_shell( url ) 
           


   r = re.search('9Router',   resp.text)
   if (r):
     rr = re.search('</script',   resp.text)
     if (rr):
       rrr = re.search('undefined',   resp.text) 
       if (rrr):
          print('9router   detected')

          router_shell( url )

          











req('http://127.0.0.1:20128')
 
