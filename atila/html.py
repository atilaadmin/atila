

import  requests 
import re



from cve import gitlab_shell

#detec service

def html(url):

   resp  = requests.get(url, timeout=5, verify=False)

#using regex to detect services

   r = re.search('GitLab',   resp.text)
   if (r):
     rr = re.search('gitlab',   resp.text)
     if (rr):
       rrr = re.search('<title>',   resp.text) 
       if (rrr):
          print('gitlab detected')
          gitlab_shell(  url  ) 
              
             

    









html('http://127.0.0.1:8080')
