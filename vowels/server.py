import socket
from pyspark import SparkContext

def count(text):
    sc=SparkContext(master="local",appName="VowelDigitConsonantCounter")

    vowels="aeiouAEIOU"
    digits="0123456789"

    rdd=sc.parallelize(list(text))

    vcount = rdd.filter(lambda ch: ch in vowels).count()
    dcount = rdd.filter(lambda ch: ch in digits).count()
    ccount = rdd.filter(lambda ch: ch.isalpha() and ch not in vowels).count()
    sc.stop()
    return vcount,dcount,ccount



def start_server():
    host="127.0.0.1"
    port=9999

    server_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen()
    print("Server is listening..")
    conn,addr=server_socket.accept()
    print(f"Connected to {addr}")
    while True:
        message=conn.recv(1024).decode()
        if not message:
            print(f"Enter valid text")
            break
        counts=count(message)
        response=f"Vowels:{counts[0]},Digits: {counts[1]},Consonants:{counts[2]}"
        conn.send(response.encode())
    conn.close()
    server_socket.close()

start_server()




