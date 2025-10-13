import tkinter as tk
from PIL import Image,ImageTk
from tkinter import messagebox
import pymysql

conn=pymysql.connect(
    host="localhost",
    user="root",
    password="7876637705",
    database="revision"
)

csr=conn.cursor()


def save_data():
    a=input1.get()
    b=input2.get()
    c=input3.get()
    d=input4.get("1.0",tk.END)
    quarry="insert into frame  (Full_Name,Phone_No,Email,Address) values(%s,%s,%s,%s);"
    values=(a,b,c,d)
    csr.execute(quarry,values)
    conn.commit()
    messagebox.showerror("My database","You want to the data is save or not ?")
    result.config(text="Your data is saved in the Database..")
    input1.delete("0",tk.END)   
    input2.delete("0",tk.END)   
    input3.delete("0",tk.END)   
    input4.delete("1.0",tk.END)   


app=tk.Tk()
app.geometry("1000x800")
app.config(background="lightgreen")
app.title("Framework")

Frame1=tk.Frame(app,relief="groove",borderwidth=3,background="green")
Frame1.pack(fill="x")

label=tk.Label(Frame1,text="FRAMEWORK PROJECT",font=("robert",35,"bold"),foreground="red",background="yellow")
label.pack(fill="x",padx=20,pady=23)

Frame2=tk.Frame(app,relief="groove",borderwidth=3,background="green")
Frame2.pack(fill="x")

img=Image.open("con1.jpg")
img=img.resize((1000,130))
new_img=ImageTk.PhotoImage(img)

image=tk.Label(Frame2,image=new_img)
image.pack(fill="x",padx=20,pady=23)

Frame3=tk.Frame(app,relief="groove",borderwidth=3,background="skyblue")
Frame3.pack(fill="x")
Frame4=tk.Frame(Frame3,relief="raised",borderwidth=3,background="yellow")
Frame4.grid(row=0,column=0,padx=13,pady=20)
Frame5=tk.Frame(Frame3,relief="raised",borderwidth=3,background="yellow")
Frame5.grid(row=0,column=1,padx=10,pady=20)

lbl0=tk.Label(Frame4,text="")
lbl0.grid(row=0,column=0,padx=5,pady=15)

lbl10=tk.Label(Frame5,text="")
lbl10.grid(row=0,column=0,padx=5,pady=15)

lbl1=tk.Label(Frame4,text="Full_Name",font=("robert",20,"bold"),background="yellow",foreground="red")
lbl2=tk.Label(Frame4,text="Phone_No",font=("robert",20,"bold"),background="yellow",foreground="red")
lbl3=tk.Label(Frame5,text="Email",font=("robert",20,"bold"),background="yellow",foreground="red")
lbl4=tk.Label(Frame5,text="Address",font=("robert",20,"bold"),background="yellow",foreground="red")

lbl6=tk.Label(Frame4,text=":",font=("robert",20,"bold"),background="yellow",foreground="red")
lbl7=tk.Label(Frame4,text=":",font=("robert",20,"bold"),background="yellow",foreground="red")
lbl8=tk.Label(Frame5,text=":",font=("robert",20,"bold"),background="yellow",foreground="red")
lbl9=tk.Label(Frame5,text=":",font=("robert",20,"bold"),background="yellow",foreground="red")

input1=tk.Entry(Frame4,font=("robert",20,"bold"),foreground="white",background="black")
input2=tk.Entry(Frame4,font=("robert",20,"bold"),foreground="white",background="black")
input3=tk.Entry(Frame5,font=("robert",20,"bold"),foreground="white",background="black")
input4=tk.Text(Frame5,font=("robert",20,"bold"),foreground="white",background="black",height=2,width=20)

lbl1.grid(row=1,column=1)
lbl2.grid(row=2,column=1,pady=25)
lbl3.grid(row=3,column=1)
lbl4.grid(row=4,column=1,pady=25)


lbl6.grid(row=1,column=2)
lbl7.grid(row=2,column=2)
lbl8.grid(row=3,column=2)
lbl9.grid(row=4,column=2)

input1.grid(row=1,column=3)
input2.grid(row=2,column=3)
input3.grid(row=3,column=3)
input4.grid(row=4,column=3)

Frame6=tk.Frame(app,relief="groove",borderwidth=3,background="skyblue")
Frame6.pack(fill="x")

btn=tk.Button(Frame6,text="Click Me !",font=("robert",10,"bold"),foreground="black",background="silver",command=save_data)
btn.pack(pady=20)

result=tk.Label(Frame6,text="",font=("robert",15,"bold"),foreground="white",background="blue")
result.pack(fill="x",pady=20)

app.mainloop()