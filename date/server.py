import socket
from datetime import datetime

def start_server():
    host="127.0.0.1"
    port=9999

    server_socket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
    server_socket.bind((host,port))
    print("UDP server listening...")

    while True:
        data,addr=server_socket.recvfrom(1024)
        message=data.decode().strip().upper()
        if message=="HELLO":
            response="WELCOME"
        elif message=="DATE":
            response=datetime.now().strftime("%Y-%m-%d")
        elif message=="TIME":
            response=datetime.now().strftime("%H:%M:%S")
        elif message=="CLOSE":
            response="Goodbye"

            server_socket.sendto(response.encode(),addr)
            print("Server closing..")
            break

        else:
            response="invalid command"

        server_socket.sendto(response.encode(),addr)
    server_socket.close()

start_server()

