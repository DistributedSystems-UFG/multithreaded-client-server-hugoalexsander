from socket import *
from constCS import *

HOST = '0.0.0.0'

def process(option, text):
    if option == "1":
        return text.upper()
    elif option == "2":
        return f"*{text}*"
    else:
        return "Servidor encerrado..."

def handle_client(conn):
    while True:
        data = conn.recv(1024)
        if not data: break
        message = bytes.decode(data).strip()
        parts = message.split("\n", 1)
        if len(parts) < 2: break
        option, text = parts[0], parts[1]
        print(option, text)
        response = process(option, text)
        conn.send(str.encode(response))
        if option == "3":
            conn.close()
            return True
    conn.close()
    return False

def start_server():
    s = socket(AF_INET, SOCK_STREAM)
    s.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(SOMAXCONN)
    while True:
        (conn, addr) = s.accept()
        if handle_client(conn):
            break

start_server()