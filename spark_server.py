from pyspark import SparkContext
import socket
import os
os.environ['PYSPARK_PYTHON'] = r"C:\Users\acqul\anaconda3\envs\cloud\python.exe"
os.environ['PYSPARK_DRIVER_PYTHON'] = r"C:\Users\acqul\anaconda3\envs\cloud\python.exe"

def palindrome(text):
    sc=SparkContext("local","PalindromeAPP")
    words=sc.parallelize(text.split())
    palindromes=words.filter(lambda x:x.lower()==x[::-1].lower()).collect()
    sc.stop()
    return palindromes,len(palindromes)

def start_server():
    host="127.0.0.1"
    port=9999
    server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    server.bind((host,port))
    server.listen()
    print("Server is listening...")

    conn,addr=server.accept()
    print(f"Connected to {addr}")

    data=conn.recv(1024).decode()
    print("Received:",data)

    palindromes,count=palindrome(data)

    response=f"Palindrome Count:{count}\nPalindromes:{', '.join(palindromes)}"
    conn.send(response.encode())
    conn.close()
    server.close()

start_server()





#
# from pyspark import SparkContext
# import socket
#
# def find_palindromes(text):
#     sc = SparkContext("local", "PalindromeApp")
#     words_rdd = sc.parallelize(text.split())
#     palindromes = words_rdd.filter(lambda w: w.lower() == w[::-1].lower()).collect()
#     sc.stop()
#     return palindromes, len(palindromes)
#
# def start_server():
#     host = "127.0.0.1"
#     port = 9999
#     server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#     server_socket.bind((host, port))
#     server_socket.listen(1)
#     print("Server is listening...")
#
#     conn, addr = server_socket.accept()
#     print(f"Connected to {addr}")
#
#     data = conn.recv(4096).decode()
#     print("Received:", data)
#
#     palindromes, count = find_palindromes(data)
#     response = f"Palindrome Count: {count}\nPalindromes: {', '.join(palindromes)}"
#     conn.send(response.encode())
#
#     conn.close()
#     server_socket.close()
#
# if __name__ == "__main__":
#     start_server()
