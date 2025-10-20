import socket

def start_client():
    host="127.0.0.1"
    port=9999

    client_socket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)


    while True:
        message=input("Enter command (HELLO, DATE, TIME, CLOSE): ").strip()
        if not message:
            print("Please enter a valid command")
            continue

        client_socket.sendto(message.encode(),(host,port))
        data,addr=client_socket.recvfrom(1024)
        response=data.decode()
        print(f"Response from server: {response}")
        if message.upper()=="CLOSE":
            print("Closing client...")
            break
    client_socket.close()

start_client()