package main


//detect service

import (

//"time"
//"strings"
"net/http"
"io/ioutil"
"fmt"

)



func  html(url  string ) {



cli := http.Client{}

req , err_get := cli.Get(  url )


//fmt.Println(err_get)

if err_get != nil { return }

resp , err_rd := ioutil.ReadAll(req.Body)

if err_rd  !=  nil { return}

resp_str := string(resp)

fmt.Println(resp_str)





}
