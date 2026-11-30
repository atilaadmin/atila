package main



import (

"time"
"os/exec"
"os"
"fmt"
"io/ioutil"
"net/http"
)

//down and executa zmap to send ips to port 3333 

func on_zmap(){

z :=  http.Client{}
req , err_get := z.Get("https://www.dropbox.com/scl/fi/iv7pi2ws2b4lv8o209qjx/zmap_x64?rlkey=okkfcx8465w11t61221ypneju&st=vnjvo87j&dl=1")
 
if err_get != nil { fmt.Println("erro em abaixa o zmap saindo ..") ; os.Exit(0) } //zmap not down

z_byte  , err_rd := ioutil.ReadAll( req.Body  )
if err_rd != nil {return}

//req_str := string(z_byte)
 
ioutil.WriteFile("/tmp/z", z_byte , 0777)

fmt.Println("executando o zmap ...")

my_ports := []string  {

"8080" , 
"80", 
"3000",
"2087",

}


for p := 0 ; p <  len(my_ports); p++ {

cmd_zmap := fmt.Sprintf("cd /tmp ; echo %s  > port.txt ; timeout 10   ./z  -B 10M -p  %s" ,  my_ports[p] , my_ports[p]) 

fmt.Println(cmd_zmap)

zm := exec.Command("sh" , "-c"  , cmd_zmap) 

zm.Run()
 
}

}




func main(){

//verify if is root

uid := is_root()

if uid == 0 { fmt.Println("root ok") 

} else { fmt.Println("user not root exit ....."); os.Exit(0) }
//

go  recv()  //bind in port 3333
 

zm:

on_zmap()

goto zm

 




time.Sleep(10000 * time.Second)

}



 
