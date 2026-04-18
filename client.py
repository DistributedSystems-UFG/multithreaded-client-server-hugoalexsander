from socket import *
from constCS import *

def get_input():
    option = input("Opção: ")
    text = input("Texto: ")
    return option, text

def send_request(s, option, text):
    message = f"{option}\n{text}"
    s.send(str.encode(message))
    response = s.recv(1024)
    print(bytes.decode(response))

def start_client():
    s = socket(AF_INET, SOCK_STREAM)
    s.connect((HOST, PORT))
    option, text = get_input()
    send_request(s, option, text)
    s.close()

start_client()