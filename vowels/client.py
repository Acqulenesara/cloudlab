import socket
import tkinter as tk
from tkinter import messagebox

def send_text():
    text=entry.get("1.0",tk.END).strip()
    if not text:
        messagebox.showwarning("ENter something")
        return

    host="127.0.0.1"
    port=9999

    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
        s.connect((host,port))
        s.send(text.encode())
        data=s.recv(1024).decode()

        messagebox.showinfo("Response from Server: ",data)
        s.close()

root=tk.Tk()
label=tk.Label(root,text="VCDCounter")
label.pack(pady=5)

entry=tk.Text(root,width=50)
entry.pack(pady=5)

button=tk.Button(root,text="Send to server",command=send_text)
button.pack(pady=10)

root.mainloop()


