import tkinter as tk
import random
import string

def make_password():
    chars = string.ascii_letters + string.digits + "!" + "@" + "#"
    password = "".join(random.choice(chars) for i in range(10))
    entry.delete(0, tk.END)
    entry.insert(0, password)

root = tk.Tk()
root.title("Pass Gen")

entry = tk.Entry(root)
entry.pack()

btn = tk.Button(root, text="Make Password", command=make_password)
btn.pack()

root.mainloop()