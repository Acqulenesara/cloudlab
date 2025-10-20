import socket
from pyspark import SparkContext


def remove_duplicates(text):
    sc=SparkContext(master="local",appName="RemoveDUPLICATESapp")
    words=text.split()
    rdd=sc.parallelize(words)
    result=rdd.distinct().collect()
    sc.stop()
    return " ".join(result)


def start_server():
    host="127.0.0.1"
    port=9995
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, port))
        s.listen()
        print("Server is listening...")

        while True:

            conn,addr=s.accept()
            with conn:
                print(f"Connected to {addr}")

                message=conn.recv(1024).decode().strip()
                print(f"Client sent: {message}")
                if message=="quit":
                    print("Exiting")
                    break
                response=remove_duplicates(message)
                print(f"Processed response: {response}")

                conn.send(response.encode())




start_server()
