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
	rangeFile := flag.String("range", "/tmp/range.txt", "arquivo com IPs/CIDRs")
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

	f, err := os.Open(*rangeFile)
	if err != nil {
		log.Fatalf("nao foi possivel abrir %s: %v", *rangeFile, err)
	}
	defer f.Close()

	rawIPs := make(chan string, 4096)
	var feedWG sync.WaitGroup

	scanner := bufio.NewScanner(f)
	scanner.Buffer(make([]byte, 0, 64*1024), 1024*1024)
	var lidas int
	for scanner.Scan() {
		line := strings.TrimSpace(scanner.Text())
		if line == "" || strings.HasPrefix(line, "#") {
			continue
		}
		lidas++
		ch, err := mapcidr.IPAddressesAsStream(normalizeTarget(line))
		if err != nil {
			fmt.Fprintf(os.Stderr, "[!] linha invalida %q: %v\n", line, err)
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
	if err := scanner.Err(); err != nil {
		log.Printf("erro lendo %s: %v", *rangeFile, err)
	}
	fmt.Fprintf(os.Stderr, "\r%d linhas validas em %s\n", lidas, *rangeFile)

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

func normalizeTarget(s string) string {
	if strings.Contains(s, "/") {
		return s
	}
	ip := net.ParseIP(s)
	if ip == nil {
		return s
	}
	if ip.To4() != nil {
		return s + "/32"
	}
	return s + "/128"
}
