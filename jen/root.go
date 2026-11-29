

package main


//verify if user is root


import (

"strings"
"fmt"
"os/exec"
"strconv"
)

func   is_root()int  {



uid := exec.Command("id" , "-u")
 

u , err_combined := uid.CombinedOutput()

if err_combined != nil { return 1000}
u_str := string(u)
u_str = strings.TrimSpace(u_str) 
      
u_num  , err_atoi := strconv.Atoi(u_str)
 
if err_atoi != nil { fmt.Println(err_atoi) ;return  1000}

return u_num

}
