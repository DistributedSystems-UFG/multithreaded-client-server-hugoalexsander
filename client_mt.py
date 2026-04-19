import threading
from socket import *
from constCS import *

io_lock = threading.Lock()

def get_input():
    with io_lock:
        option = input()
        text = input()
    return option, text

def send_request(option, text):
    s = socket(AF_INET, SOCK_STREAM)
    s.connect((HOST, PORT))
    message = f"{option}\n{text}"
    s.send(str.encode(message))
    response = s.recv(1024)
    with io_lock:
        print(bytes.decode(response))
    s.close()

def start_client():
    threads = []
    while True:
        option, text = get_input()
        if option == "3":
            for t in threads:
                t.join()
            send_request(option, text)
            break
        t = threading.Thread(target=send_request, args=(option, text))
        threads.append(t)
        t.start()

start_client()