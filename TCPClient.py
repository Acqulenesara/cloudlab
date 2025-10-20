import socket
import tkinter as tk
from tkinter import messagebox

def send_to_server():
    host = "127.0.0.1"
    port = 9995
    message = text_box.get("1.0", tk.END).strip()  # get text from Text widget

    if not message:
        messagebox.showwarning("Warning", "Please enter a message!")
        return

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, port))
            s.sendall(message.encode())

            if message == "quit":
                root.destroy()
                return

            data = s.recv(1024).decode()
            messagebox.showinfo("Server Response", f"Server sent: {data}")
    except Exception as e:
        messagebox.showerror("Error", f"Connection failed: {e}")


root=tk.Tk()
root.title("Remove Duplicates APP")

tk.Label(root,text="Enter message to remove duplicates: ").pack()
text_box=tk.Text(root,height=5,width=50)
text_box.pack(pady=5)
tk.Button(root,text="Send to server",command=send_to_server).pack(pady=15)

root.mainloop()





