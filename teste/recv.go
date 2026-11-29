package main

import (


	

"time"
"io/ioutil"
"fmt"
"net"
"os"
"strings"

)


func handleConn(conn net.Conn, port string) {


	defer conn.Close()

	buf := make([]byte, 32)
	for {
		_, err := conn.Read(buf)


ip := string(buf)

ip = strings.TrimSpace(ip)
ip = strings.Replace(ip, "\n", "", 32)
ip = strings.Replace(ip, "\x00", "", 32)

//ptr , err_op := os.Open("/tmp/port.txt") //read port by zmap
 


url := "http://" + ip + ":" + port

fmt.Println(url)

//go html(  url  )
 


time.Sleep(100   * time.Millisecond) //evite killed by kernel




		if err != nil {
//			fmt.Println("conexão encerrada:", err)
			break


		}



	}



}

func recv( ) {

	ln, err := net.Listen("tcp", ":3333")
	if err != nil {
		fmt.Fprintln(os.Stderr, "erro ao escutar:", err)
		os.Exit(1)
	}
	defer ln.Close()

	fmt.Println("escutando na porta 3333...")




	for {
		conn, err := ln.Accept()
		if err != nil {
			fmt.Fprintln(os.Stderr, "erro ao aceitar conexão:", err)
			continue
		}



p , err_op := os.Open("/tmp/port.txt")

port , err_rd := ioutil.ReadAll(p)  

if err_rd != nil { return}

port_str  := string(port)

port_str = strings.Replace(port_str , "\n", "", 8)
    

if err_op != nil { fmt.Println("port not found "); os.Exit(0) }


defer p.Close()

		go handleConn(conn , port_str)






	}




}
