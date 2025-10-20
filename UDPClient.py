import socket

def start_client():
    host="127.0.0.1"
    port=9999

    client_socket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

    while True:
        message=input("Enter message to send server: ")
        client_socket.sendto(message.encode(),(host,port))
        if message=="quit":
            print("Client exiting..")
            break
        data,addr=client_socket.recvfrom(1024)
        print(f"Serveer says: {data.decode().strip()}")
        if data.decode().strip()=="quit":
            print("Server requested to exit")
            break

    client_socket.close()

start_client()
