import tkinter as tk
from time import strftime

root=tk.Tk()
root.title("Digital_Watch")
root.config(background="black")
label=tk.Label(root,text="",background="black",foreground="cyan",font=("robert",50,"bold"))
label.pack(anchor="center")

def time():
    string=strftime("%H:%M:%S %p \n %d-%m-%y")
    label.config(text=string)
    label.after(1000,time)

time()

root.mainloop()