

//new token new bot telegram


package main


import (

"io/ioutil"
"fmt"
"net/http"
"net/url"

)



func bot_zmap(msg_to_bot string) {
 
 
 
         token := "9271801568:AAFof0e-uXMtV6SQaHXob1MzVrK3Amp9ZOQ" //new token
         chatID := "7127446120"
 
          resp, err := http.PostForm("https://api.telegram.org/bot"+token+"/sendMessage", url.Values{
                  "chat_id": {chatID},
                  "text":    {msg_to_bot},
          })
 
          if err != nil {
                  return
          }
          defer resp.Body.Close()
 
          body, _ := ioutil.ReadAll(resp.Body)
          fmt.Println(string(body))
   
 



 }

