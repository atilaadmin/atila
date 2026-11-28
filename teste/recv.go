package main

import (


	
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


url := "http://" + ip

//fmt.Println(url)

html(  url  )






		if err != nil {
			fmt.Println("conexão encerrada:", err)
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
