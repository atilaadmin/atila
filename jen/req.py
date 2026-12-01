import requests

from cve import react_shell




def html(ip):



  

   url = f"http://{ip}"

#   print(url)
 
   r = requests.get(url , timeout=5)

   if 'next' and '$undefined' and '/_next/static'  in r.text:

      react_shell(url)

   if 'gitlab' and 'GitLab' and 'login' and '/script' in  r.text:

       gitlab_shell(url)


