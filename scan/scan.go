package main

import (
	"bufio"
	"flag"
	"fmt"
	"log"
	"net"
	"os"
	"strconv"
	"strings"
	"sync"
	"sync/atomic"
	"syscall"
	"time"

	"github.com/projectdiscovery/mapcidr"
)

// send recebe um alvo ja encontrado no formato IP:PORTA e imprime.
func send(target string) {
	


//fmt.Println(target)
//send ips by agent python

//conn ,  err_dial := net.Dial("tcp" , "127.0.0.1:3333")
 
//if err_dial != nil { fmt.Println("agent py not listen") ; fmt.Println(err_dial ) ; os.Exit(0) }
//ip := [] byte( target)
//fmt.Println(ip)
//go conn.Write( ip )


fmt.Println(target)


}









func main() {
	port := flag.Int("port", 3000, "porta TCP a testar")
	concurrency := flag.Int("c", 2000, "conexoes simultaneas (workers)")
	timeout := flag.Duration("timeout", 500*time.Millisecond, "timeout por conexao")
	rate := flag.Int("rate", 2000, "IPs por segundo (0 = sem limite)")
	flag.Parse()

	if *concurrency < 1 {
		*concurrency = 1
	}




fmt.Println("agora lendo os ip do  range.txt depois pega do telegram")


	rangeFile, err := os.Open("range.txt")
	if err != nil {
		log.Fatalf("nao foi possivel abrir range.txt: %v", err)
	}
	defer rangeFile.Close()

	portStr := strconv.Itoa(*port)

	dialer := &net.Dialer{
		Timeout:   *timeout,
		KeepAlive: -1,
		Control: func(_, _ string, c syscall.RawConn) error {
			var serr error
			if err := c.Control(func(fd uintptr) {
				// RST ao fechar: evita acumular conexoes em TIME_WAIT.
				serr = syscall.SetsockoptLinger(int(fd), syscall.SOL_SOCKET, syscall.SO_LINGER,
					&syscall.Linger{Onoff: 1, Linger: 0})
			}); err != nil {
				return err
			}
			return serr
		},
	}

	jobs := make(chan string, *concurrency*2)
	results := make(chan string, 8192)

	var (
		wg      sync.WaitGroup
		scanned atomic.Int64
		opened  atomic.Int64
	)

	start := time.Now()

	// Unico goroutine que chama send: evita linhas embaralhadas.
	writerDone := make(chan struct{})
	go func() {
		defer close(writerDone)
		for target := range results {
			send(target)
		}
	}()

	// Progresso em stderr (nao interfere no stdout dos resultados).
	done := make(chan struct{})
	go func() {
		ticker := time.NewTicker(time.Second)
		defer ticker.Stop()
		for {
			select {
			case <-done:
				return
			case <-ticker.C:
				fmt.Fprintf(os.Stderr, "\r%d testados | %d abertos | %s",
					scanned.Load(), opened.Load(), time.Since(start).Round(time.Millisecond))
			}
		}
	}()

	for i := 0; i < *concurrency; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for ip := range jobs {
				scanned.Add(1)
				conn, err := dialer.Dial("tcp", net.JoinHostPort(ip, portStr))
				if err == nil {
					conn.Close()
					opened.Add(1)
					results <- net.JoinHostPort(ip, portStr)
				}
			}
		}()
	}

	// Le todos os alvos primeiro.
	var targets []string
	scanner := bufio.NewScanner(rangeFile)
	for scanner.Scan() {
		line := strings.TrimSpace(scanner.Text())
		if line == "" || strings.HasPrefix(line, "#") {
			continue
		}
		targets = append(targets, line)
	}
	if err := scanner.Err(); err != nil {
		log.Printf("erro lendo range.txt: %v", err)
	}
	fmt.Fprintf(os.Stderr, "\r%d alvos no range.txt\n", len(targets))

	// Expande todos os alvos em paralelo: um CIDR grande nao trava os seguintes.
	rawIPs := make(chan string, 4096)
	var feedWG sync.WaitGroup
	for _, line := range targets {
		ch, err := mapcidr.IPAddressesAsStream(normalizeTarget(line))
		if err != nil {
			fmt.Fprintf(os.Stderr, "\rlinha invalida %q: %v\n", line, err)
			continue
		}
		feedWG.Add(1)
		go func(ch <-chan string) {
			defer feedWG.Done()
			for ip := range ch {
				rawIPs <- ip
			}
		}(ch)
	}
	go func() {
		feedWG.Wait()
		close(rawIPs)
	}()

	// Um unico alimentador aplica o rate limit.
	var sent int64
	paceStart := time.Now()
	for ip := range rawIPs {
		if *rate > 0 {
			target := paceStart.Add(time.Duration(sent) * time.Second / time.Duration(*rate))
			if d := time.Until(target); d > 0 {
				time.Sleep(d)
			}
			sent++
		}
		jobs <- ip
	}
	close(jobs)
	wg.Wait()
	close(results)
	<-writerDone
	close(done)

	fmt.Fprintf(os.Stderr, "\n%d IPs testados, %d abertos em %s\n",
		scanned.Load(), opened.Load(), time.Since(start).Round(time.Millisecond))
}

// normalizeTarget aceita IP solto ou CIDR. IP solto vira /32 (IPv4) ou /128 (IPv6).
func normalizeTarget(s string) string {
	if strings.Contains(s, "/") {
		return s
	}
	ip := net.ParseIP(s)
	if ip == nil {
		return s // deixa o mapcidr retornar o erro
	}
	if ip.To4() != nil {
		return s + "/32"
	}
	return s + "/128"
}
