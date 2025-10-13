import tkinter as tk

def save():
    xy=input1.get()
    age=int(xy)
    new_age=2025-age
    result.config(text=f"Your age is {new_age} year old...!")
    input1.delete("0",tk.END)

app=tk.Tk()
app.geometry("800x400")
app.title("Age_Calculater")
app.config(background="lightgreen")

lbl1=tk.Label(app,text="Age_Calculater",font=("robert",35,"bold"),foreground="red",background="yellow")
lbl1.pack(fill="x",padx=20,pady=23)

input1=tk.Entry(app,font=("robert",20,"bold"),foreground="white",background="black")
input1.pack(pady=23)

btn=tk.Button(app,text="Click Me !",font=("robert",10,"bold"),foreground="black",background="silver",command=save)
btn.pack(pady=20)

result=tk.Label(app,text="",font=("robert",20,"bold"),foreground="red",background="lightgreen")
result.pack(pady=20)


app.mainloop()
