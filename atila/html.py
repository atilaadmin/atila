

import  requests 
import re



from cve import gitlab_shell

#detec service

def html(url):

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
#          gitlab_shell(  url  ) 
              



   r = re.search('Gitea',   resp.text)
   if (r):
     rr = re.search('gitea',   resp.text)
     if (rr):
       rrr = re.search('<title>',   resp.text) 
       if (rrr):
          print('gitea  detected')
         













html('http://127.0.0.1:3000')
