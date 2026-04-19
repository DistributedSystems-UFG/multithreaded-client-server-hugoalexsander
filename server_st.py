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
        if option == "3": break
    conn.close()

def start_server():
    s = socket(AF_INET, SOCK_STREAM)
    s.bind((HOST, PORT))
    s.listen(1)
    (conn, addr) = s.accept()
    handle_client(conn)

start_server()