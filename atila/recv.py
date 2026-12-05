import socket
from concurrent.futures import ThreadPoolExecutor

from req import req

HOST = "127.0.0.1"
PORT = 3333
MAX_WORKERS = 10

pool = ThreadPoolExecutor(max_workers=MAX_WORKERS)


def atender(conn, addr):
    f = conn.makefile("r")
    try:
        for linha in f:
            ip = linha.strip()
            if not ip:
                continue


#            print(ip)
            req(ip)

            # processa o alvo aqui
    except Exception as e:
        print("[!] Erro no recv:", e)
    finally:
        f.close()
        conn.close()


def agent_bind():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        servidor.bind((HOST, PORT))
        servidor.listen(5)
        print("[+] Escutando em {}:{}".format(HOST, PORT))
    except Exception as e:
        print("[!] Erro ao iniciar:", e)
        servidor.close()
        return

    try:
        while True:
            try:
                conn, addr = servidor.accept()
            except KeyboardInterrupt:
                print("\n[!] Encerrando...")
                break
            except Exception as e:
                print("[!] Erro no accept:", e)
                continue

            pool.submit(atender, conn, addr)

    finally:
        pool.shutdown(wait=True)
        servidor.close()



