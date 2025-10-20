# client.py (FIXED)

import socket
import threading
import tkinter as tk
from tkinter import messagebox

# Global variables for client state
client_socket = None
root = None
input_box = None
output_box = None


def receive_messages():
    """Thread function to continuously listen for and display server messages."""
    global client_socket, output_box, root

    # Crucial check: Ensure output_box is defined before trying to use it
    if output_box is None:
        return

    while True:
        try:
            msg = client_socket.recv(1024).decode()
            if not msg:
                # Server disconnected
                output_box.insert(tk.END, "\n[DISCONNECTED] Server connection lost.", 'error')
                break

            # Insert the message into the GUI text box
            output_box.insert(tk.END, f"\n{msg}", 'server_msg')
            output_box.see(tk.END)  # Scroll to the bottom

        except OSError:  # Socket closed
            break
        except Exception as e:
            # This handles the case where the GUI might be shutting down
            print(f"[ERROR in receive_messages] Client received error: {e}")
            break

    # Cleanup outside the main GUI thread
    if client_socket:
        client_socket.close()
    if root and root.winfo_exists():
        root.after(0, root.quit)  # Use after(0, ...) to safely quit the GUI from a thread


def send_message():
    """Called when the 'Send' button is clicked. Sends text to the server."""
    global client_socket, input_box

    msg = input_box.get().strip()
    if not msg:
        return

    # Crucial check: Ensure the socket is connected before sending
    if client_socket is None:
        messagebox.showerror("Send Error", "Not connected to server.")
        return

    try:
        client_socket.send(msg.encode())
        output_box.insert(tk.END, f"\nYou: {msg}")
        output_box.see(tk.END)
        input_box.delete(0, tk.END)  # Clear the input box

        if msg.lower() == "exit":
            root.destroy()

    except Exception as e:
        # WinError 10038: An operation was attempted on something that is not a socket
        # This usually means the socket was closed or failed to initialize.
        messagebox.showerror("Send Error", f"Could not send message. Socket may be closed. Details: {e}")


def start_client():
    """Initializes the socket connection and the Tkinter GUI."""
    global client_socket, root, input_box, output_box

    host = "127.0.0.1"
    port = 8888

    # --- 1. Socket Setup ---
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((host, port))

    except ConnectionRefusedError:
        # Crucial: Show error and exit before GUI creation if connection fails
        messagebox.showerror("Connection Failed",
                             "Could not connect to the server. Ensure server.py is running on port 8888.")
        return  # EXIT HERE if connection fails
    except Exception as e:
        messagebox.showerror("Connection Error", f"An error occurred during connection: {e}")
        return  # EXIT HERE if connection fails

    # --- 2. GUI Setup (Only runs if connection is successful) ---
    root = tk.Tk()
    root.title(f"Common Word Finder - Client")

    # Input Field and Label
    tk.Label(root, text="Enter your text:", font=('Arial', 10, 'bold')).pack(pady=(10, 0))
    input_box = tk.Entry(root, width=50, font=('Arial', 10))
    input_box.pack(padx=10)

    # Send Button
    tk.Button(root, text="Send Text", command=send_message, bg='#007BFF', fg='white').pack(pady=5)

    # Output Display
    tk.Label(root, text="Server Output:").pack(pady=(5, 0))
    output_box = tk.Text(root, width=60, height=12, font=('Arial', 9), state=tk.NORMAL)
    output_box.pack(padx=10, pady=(0, 10))

    # Configure tags for output styling
    output_box.tag_config('server_msg', foreground='darkgreen', font=('Arial', 9, 'bold'))
    output_box.tag_config('error', foreground='red')

    # Start receiving messages thread now that the GUI (output_box) is ready
    threading.Thread(target=receive_messages, daemon=True).start()

    # Start the GUI event loop
    root.mainloop()


if __name__ == "__main__":
    start_client()