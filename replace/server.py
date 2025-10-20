import socket
import threading

def handle_client(conn, addr):
    print(f"[SERVER] Connected to {addr}")
    while True:
        try:
            data = conn.recv(4096).decode()
            if not data:
                break

            # Expecting data as: path||old_phrase||new_phrase
            parts = data.split("||")
            if len(parts) != 3:
                conn.send("Invalid data format.".encode())
                continue

            file_path, old_phrase, new_phrase = parts

            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
            except FileNotFoundError:
                conn.send("Error: File not found.".encode())
                continue

            # Perform replacement
            updated_content = content.replace(old_phrase, new_phrase)

            # Save the updated file
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(updated_content)

            response = f"✅ Replacement done.\n\nModified text:\n\n{updated_content}"
            conn.send(response.encode())

        except Exception as e:
            conn.send(f"Server error: {e}".encode())
            break

    conn.close()
    print(f"[SERVER] Connection closed with {addr}")


def start_server():
    host = "127.0.0.1"
    port = 9999

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(5)
    print(f"[SERVER] Listening on {host}:{port}")

    while True:
        conn, addr = server_socket.accept()
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()


if __name__ == "__main__":
    start_server()
