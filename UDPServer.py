import socket
import threading

def start_server():
    host="127.0.0.1"
    port=9999
    server_socket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
    server_socket.bind((host,port))
    print("UDP server listening ...")

    while True:
        data,addr=server_socket.recvfrom(1024)
        message=data.decode().strip()
        print(f"Received from {addr}: {data.decode().strip()}")
        if message=="quit":
            print(f"Client {addr} requested to exit")


        response=input("Enter response(q to quit): ")
        server_socket.sendto(response.encode(),addr)
        if response=="quit":
            print("Server quitting...")
            break

    server_socket.close()

start_server()


