import socket
import tkinter as tk
from tkinter import messagebox


def send_text():
    text=entry.get("1.0",tk.END).strip()
    if not text:
        messagebox.showwarning("Enter something")
        return

    host="127.0.0.1"
    port=9999

    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
        s.connect((host,port))
        s.send(text.encode())
        data=s.recv(1024).decode()

        messagebox.showinfo("Response from Server",data)



root=tk.Tk()
root.title("Palindrome Client")
label=tk.Label(root,text="enter text:")
label.pack()
entry=tk.Text(root,height=5,width=50)
entry.pack()
button=tk.Button(root,text="send to server",command=send_text)
button.pack(pady=10)
root.mainloop()

# import socket
# import tkinter as tk
# from tkinter import messagebox
#
# def send_text():
#     text = entry.get("1.0", tk.END).strip()
#     if not text:
#         messagebox.showwarning("Warning", "Enter some text!")
#         return
#
#     host = "127.0.0.1"
#     port = 9999
#
#     with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
#         s.connect((host, port))
#         s.send(text.encode())
#         data = s.recv(4096).decode()
#
#     messagebox.showinfo("Response from Server", data)
#
# # GUI setup
# root = tk.Tk()
# root.title("Palindrome Client")
#
# tk.Label(root, text="Enter text:").pack()
# entry = tk.Text(root, height=5, width=50)
# entry.pack()
#
# tk.Button(root, text="Send to Server", command=send_text).pack(pady=10)
# root.mainloop()
