package main



import (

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

req_str := string(z_byte)
 

fmt.Println(req_str)

}
