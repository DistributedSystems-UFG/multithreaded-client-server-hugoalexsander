import threading
from socket import *
from constCS import *

HOST = '0.0.0.0'

def process(option, text, conn):
    if option == "1":
        response = text.upper()
    elif option == "2":
        response = f"*{text}*"
    else:
        response = "Servidor encerrado..."
    conn.send(str.encode(response))
    conn.close()

def handle_client(s):
    threads = []
    while True:
        (conn, addr) = s.accept()
        data = conn.recv(1024)
        if not data: break
        message = bytes.decode(data).strip()
        parts = message.split("\n", 1)
        if len(parts) < 2: break
        option, text = parts[0], parts[1]
        print(option, text)
        t = threading.Thread(target=process, args=(option, text, conn))
        threads.append(t)
        t.start()
        if option == "3": break
    for t in threads:
        t.join()


def start_server():
    s = socket(AF_INET, SOCK_STREAM)
    s.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(SOMAXCONN)
    handle_client(s)

start_server()