import tkinter as tk

root = tk.Tk()

root.title("My first app")

root.geometry("300x200")

label = tk.Label(root, text="Hello world")

label.pack()

root.mainloop()


