import  requests 
import re , urllib3


from cve import gitlab_shell 
from cve import react_shell
from cve import router_shell
from cve import drupal_shell
from cve import solr_shell
from cve import webmin_shell 
from cve import mongo_shell





from remote_read.exposed  import exposed_dir

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def req(ip):
 
    
 port_10000 = re.search(':10000',  ip)
 if port_10000:
   url = f'https://{ip}'


 port_443  = re.search(':443',  ip)
 if port_443:
    url = f'https://{ip}'







   

 else:
   url = f'http://{ip}' 
   

 try:

  

   
   resp  = requests.get(url, timeout=10, verify=False)

  
  
  







#using regex to detect services
   r = re.search('Directory',   resp.text)
   if (r):
     rr = re.search('listing',   resp.text)
     if (rr):
       rrr = re.search('<title>',   resp.text) 
       if (rrr):
          print('exposed dir  detected')
          exposed_dir(url)
          

###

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
 

   r = re.search('9Router',   resp.text)
   if (r):
     rr = re.search('</script',   resp.text)
     if (rr):
       rrr = re.search('undefined',   resp.text) 
       if (rrr):
          print('9router   detected')

          router_shell( url )
        
###
   r = re.search('drupal',   resp.text)
   if (r):
     rr = re.search('Drupal',   resp.text)
     if (rr):
       rrr = re.search('<title>',   resp.text) 
       if (rrr):
          print('drupal   detected')
          drupal_shell( url )


###
   r = re.search('<title>Solr Admin</title>',   resp.text)
   if (r):
     rr = re.search('apache',   resp.text)
     if (rr):
       rrr = re.search('java',   resp.text) 
       if (rrr):
          print('apache solr   detected')
          solr_shell( url )
###


   r = re.search('Webmin',   resp.text)
   if (r):
     rr = re.search('<title>',   resp.text)
     if (rr):
       rrr = re.search('webmin',   resp.text) 
       if (rrr):
          print('webmin   detected')
          webmin_shell(url)



###

   r = re.search('mongo-express',   resp.text)
   if (r):
     rr = re.search('<title>',   resp.text)
     if (rr):
       rrr = re.search('</',   resp.text) 
       if (rrr):
          print('mongo express  detected')
          mongo_shell(url)
      


        

    


 except  Exception as err:
#   print(err)
    return

#req('127.0.0.1:8081')
 
