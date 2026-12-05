package main

import (
	"bufio"
	"encoding/json"
	"flag"
	"fmt"
	"log"
	"math/rand"
	"net"
	"net/http"
	"os"
	"strconv"
	"sync"
	"sync/atomic"
	"syscall"
	"time"

	"github.com/projectdiscovery/mapcidr"
)

var lista = []string{
        "AS14061",
	"AS396982",
        "AS37963",
        "AS45102",
        "AS31898", 
        "AS19527",
        "AS43515",
        "AS23724",
        "AS20940",  
        "AS6167",
        "AS24429",  
        "AS200350",
       




}

type ipGuideResp struct {
	Routes struct {
		V4 []string `json:"v4"`
	} `json:"routes"`
}

// getRange sorteia os ASNs, consulta o ip.guide e retorna todos os CIDRs IPv4.
func getRange() []string {
	asns := make([]string, len(lista))
	copy(asns, lista)
	rand.Shuffle(len(asns), func(i, j int) {
		asns[i], asns[j] = asns[j], asns[i]
	})

	client := &http.Client{Timeout: 10 * time.Second}
	var todos []string

	for _, asn := range asns {
		resp, err := client.Get("https://ip.guide/" + asn)
		if err != nil {
			fmt.Fprintf(os.Stderr, "%s erro: %v\n", asn, err)
			continue
		}

		var data ipGuideResp
		decErr := json.NewDecoder(resp.Body).Decode(&data)
		resp.Body.Close()

		if resp.StatusCode != http.StatusOK {
			fmt.Fprintf(os.Stderr, "%s http %d\n", asn, resp.StatusCode)
			continue
		}
		if decErr != nil {
			fmt.Fprintf(os.Stderr, "%s json erro: %v\n", asn, decErr)
			continue
		}
		if len(data.Routes.V4) == 0 {
			fmt.Fprintf(os.Stderr, "%s sem v4\n", asn)
			continue
		}

		fmt.Fprintf(os.Stderr, "\n%s\n", asn)
		for _, cidr := range data.Routes.V4 {
			fmt.Fprintln(os.Stderr, cidr)
			todos = append(todos, cidr)
		}
	}

	return todos
}

// sender mantem uma conexao persistente com o agente Python.
type sender struct {
	conn *net.TCPConn
	w    *bufio.Writer
	mu   sync.Mutex
}

func newSender(addr string) (*sender, error) {
	c, err := net.Dial("tcp", addr)
	if err != nil {
		return nil, err
	}
	tcp := c.(*net.TCPConn)
	return &sender{conn: tcp, w: bufio.NewWriter(tcp)}, nil
}

func (s *sender) send(target string) error {
	s.mu.Lock()
	defer s.mu.Unlock()
	if _, err := s.w.WriteString(target + "\n"); err != nil {
		return err
	}
	return s.w.Flush()
}

func (s *sender) close() error { return s.conn.Close() }

func main() {
	port := flag.Int("port", 3000, "porta TCP a testar")
	concurrency := flag.Int("c", 2000, "conexoes simultaneas (workers)")
	timeout := flag.Duration("timeout", 500*time.Millisecond, "timeout por conexao")
	rate := flag.Int("rate", 2000, "IPs por segundo (0 = sem limite)")
	agentAddr := flag.String("agent", "127.0.0.1:3333", "endereco do agente Python")
	flag.Parse()

	if *concurrency < 1 {
		*concurrency = 1
	}

	snd, err := newSender(*agentAddr)
	if err != nil {
		log.Fatalf("agent py nao escutando em %s: %v", *agentAddr, err)
	}
	defer snd.close()

	portStr := strconv.Itoa(*port)

	dialer := &net.Dialer{
		Timeout:   *timeout,
		KeepAlive: -1,
		Control: func(_, _ string, c syscall.RawConn) error {
			var serr error
			if err := c.Control(func(fd uintptr) {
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

	writerDone := make(chan struct{})
	go func() {
		defer close(writerDone)
		for target := range results {
			if err := snd.send(target); err != nil {
				log.Printf("send err: %v", err)
				return
			}
		}
	}()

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

	// Pega os CIDRs do ip.guide.
	cidrs := getRange()
	fmt.Fprintf(os.Stderr, "\n%d CIDRs obtidos\n", len(cidrs))

	// Expande os CIDRs em IPs e alimenta o scan.
	rawIPs := make(chan string, 4096)
	var feedWG sync.WaitGroup

	for _, cidr := range cidrs {
		ch, err := mapcidr.IPAddressesAsStream(cidr)
		if err != nil {
			fmt.Fprintf(os.Stderr, "[!] cidr invalido %q: %v\n", cidr, err)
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
