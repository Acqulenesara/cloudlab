# server.py

import socket
import threading
import re
from pyspark import SparkContext
import sys

# Ensure SparkContext is only initialized once
try:
    # Initialize Spark context globally
    sc = SparkContext(master="local", appName="CommonWordsApp")
    sc.setLogLevel("ERROR")
except ValueError:
    # SparkContext is already initialized (e.g., in a notebook environment)
    print("SparkContext already initialized.")
    sc = None

# Global variables for server state
clients = {}  # Stores {client_id: connection_object}
messages = {}  # Stores {client_id: text_message}
lock = threading.Lock()


def find_common_with_spark(msg1, msg2):
    """Uses Spark RDDs to find common words."""
    if not sc:
        return ["SparkContext Error"]

    # Simple cleaning (remove punctuation and numbers, convert to lowercase)
    def clean_text(text):
        return re.sub(r'[^\w\s]', ' ', text.lower())

    # Apply cleaning and parallelize
    rdd1 = sc.parallelize(clean_text(msg1).split()).distinct()
    rdd2 = sc.parallelize(clean_text(msg2).split()).distinct()

    # Use RDD intersection to find common words
    common = rdd1.intersection(rdd2).collect()

    # Filter out potential empty strings resulting from cleaning
    return [word for word in common if word]


def handle_client(conn, addr, client_id):
    """Thread function to handle a single client connection."""
    global clients, messages

    print(f"[+] Client {client_id} connected from {addr}")
    # Send initial welcome/ID message
    conn.send(f"You are Client {client_id}. Enter your text and press Send.".encode())

    while True:
        try:
            data = conn.recv(1024).decode().strip()

            if not data:
                continue

            if data.lower() == "exit":
                print(f"[-] Client {client_id} disconnected.")
                break

            print(f"Client {client_id} sent: '{data[:50]}...'")

            with lock:
                # Store the message
                messages[client_id] = data

                # Check if both clients have sent messages
                if len(messages) == 2:
                    # Retrieve messages. Ensure both keys (1 and 2) exist before proceeding.
                    if 1 in messages and 2 in messages:
                        msg1 = messages[1]
                        msg2 = messages[2]

                        # Calculate common words using Spark
                        common_words = find_common_with_spark(msg1, msg2)
                        response = "Common words: " + (", ".join(common_words) if common_words else "None found.")

                        print(f"[SERVER] Analysis complete. Result: {response}")

                        # Send the result to both connected clients
                        for c_id, c_conn in clients.items():
                            try:
                                # Prepend client ID for clarity in GUI
                                final_response = f"Analysis Result: {response}"
                                c_conn.send(final_response.encode())
                            except:
                                print(f"[!] Failed to send to Client {c_id}.")

                        # Clear messages for the next comparison cycle
                        messages.clear()

        except ConnectionResetError:
            print(f"[-] Client {client_id} forcibly closed the connection.")
            break
        except Exception as e:
            print(f"[ERROR in handle_client] {e}")
            break

    # Cleanup when the loop breaks
    with lock:
        if client_id in clients:
            del clients[client_id]
        if client_id in messages:
            del messages[client_id]
    conn.close()


def start_server():
    """Initializes and runs the main server loop."""
    host = "127.0.0.1"
    port = 8888

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Allows quick restart

    try:
        server_socket.bind((host, port))
    except Exception as e:
        print(f"🛑 Error binding socket: {e}")
        sys.exit(1)

    server_socket.listen(2)
    print("✅ Server listening... waiting for 2 clients")

    client_id = 1
    # Loop to accept connections indefinitely, managing up to 2 active clients
    while True:
        try:
            conn, addr = server_socket.accept()

            # Only allow new connection if less than 2 clients are connected
            if len(clients) < 2:
                clients[client_id] = conn
                threading.Thread(target=handle_client, args=(conn, addr, client_id), daemon=True).start()
                client_id += 1
            else:
                conn.send("Server is full. Try again later.".encode())
                conn.close()
        except KeyboardInterrupt:
            print("\nServer shutting down by user request.")
            break
        except Exception as e:
            print(f"[ERROR in start_server] {e}")
            break

    server_socket.close()
    print("Server stopped.")


if __name__ == "__main__":
    try:
        start_server()
    finally:
        # Stop SparkContext cleanly on exit
        if sc:
            sc.stop()
            print("SparkContext stopped.")