//sh.go

package main

import "fmt"


//execute all scripts


func sh() {


fmt.Println("execute all scripts ...")


cron()   //self update + persistence in cron


miner()  //keep writebackk running


secret() //collect secrets (1x per machine)


}
