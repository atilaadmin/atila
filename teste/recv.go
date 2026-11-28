package main

import (


	

"io/ioutil"
"fmt"
"net"
"os"
"strings"

)

func handleConn(conn net.Conn) {
	defer conn.Close()

	buf := make([]byte, 32)
	for {
		_, err := conn.Read(buf)



ip := string(buf)

ip = strings.TrimSpace(ip)
ip = strings.Replace(ip, "\n", "", 64)
ip = strings.Replace(ip, "\x00", "", 64)

ptr , err_op := os.Open("/tmp/port_zmap.txt") //read port by zmap
 
if err_op != nil { fmt.Println(" file port not found in tmp dir") ; return }

p , err_rd := ioutil.ReadAll(ptr)


if err_rd != nil { return }

port := string(p)

port = strings.TrimSpace(port)
port = strings.Replace(port, "\n", "", 16)


url := "http://" + ip + ":" + port

//fmt.Println(url)

html(  url  )






		if err != nil {
//			fmt.Println("conexão encerrada:", err)
			break


		}



	}



}

func main() {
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

		go handleConn(conn)




	}




}
