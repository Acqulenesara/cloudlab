import socket
import threading
import tkinter as tk
from tkinter import filedialog, messagebox

def connect_to_server():
    global client_socket
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect(("127.0.0.1", 9999))
        output_box.insert(tk.END, "[Connected to Server]\n")
        threading.Thread(target=receive_messages, daemon=True).start()
    except Exception as e:
        messagebox.showerror("Connection Error", f"Cannot connect to server: {e}")

def browse_file():
    file_path = filedialog.askopenfilename(title="Select Text File", filetypes=[("Text files", "*.txt")])
    if file_path:
        path_entry.delete(0, tk.END)
        path_entry.insert(0, file_path)

def send_data():
    file_path = path_entry.get().strip()
    old_phrase = old_entry.get().strip()
    new_phrase = new_entry.get().strip()

    if not file_path or not old_phrase:
        messagebox.showwarning("Missing Data", "Please provide all required inputs.")
        return

    data = f"{file_path}||{old_phrase}||{new_phrase}"
    client_socket.send(data.encode())

def receive_messages():
    while True:
        try:
            data = client_socket.recv(4096).decode()
            if not data:
                break
            output_box.insert(tk.END, f"{data}\n\n")
            output_box.see(tk.END)
        except:
            break

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Client - Text Replacement")
root.geometry("650x500")
root.configure(bg="#f0f0f0")

frame = tk.Frame(root, bg="#f0f0f0")
frame.pack(pady=15)

# File path
tk.Label(frame, text="File Path:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", pady=5)
path_entry = tk.Entry(frame, width=50)
path_entry.grid(row=0, column=1, padx=5)
tk.Button(frame, text="Browse", command=browse_file, bg="#007acc", fg="white").grid(row=0, column=2, padx=5)

# Old phrase
tk.Label(frame, text="Old Phrase:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", pady=5)
old_entry = tk.Entry(frame, width=50)
old_entry.grid(row=1, column=1, padx=5)

# New phrase
tk.Label(frame, text="New Phrase:", bg="#f0f0f0").grid(row=2, column=0, sticky="w", pady=5)
new_entry = tk.Entry(frame, width=50)
new_entry.grid(row=2, column=1, padx=5)

# Buttons
tk.Button(frame, text="Connect to Server", command=connect_to_server, bg="green", fg="white").grid(row=3, column=0, pady=10)
tk.Button(frame, text="Send Data", command=send_data, bg="blue", fg="white").grid(row=3, column=1, pady=10)

# Output box
output_box = tk.Text(root, height=15, width=80, wrap="word", bg="white")
output_box.pack(pady=10)

root.mainloop()
