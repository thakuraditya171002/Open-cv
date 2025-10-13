import tkinter as tk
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
    d=input4.get()
    e=input5.get("1.0",tk.END)
    quarry="insert into contact  (Full_Name,Last_Name,Phone_No,Email,Address) values(%s,%s,%s,%s,%s);"
    values=(a,b,c,d,e)
    csr.execute(quarry,values)
    conn.commit()
    input1.delete("0",tk.END)   
    input2.delete("0",tk.END)   
    input3.delete("0",tk.END)   
    input4.delete("0",tk.END)   
    input5.delete("1.0",tk.END)   

app=tk.Tk()
app.geometry("550x400")
app.config(background="lightgreen")
app.title("Contact Form")

lbl0=tk.Label(app,text="")
lbl0.grid(row=0,column=0)


lbl1=tk.Label(app,text="Full_Name",font=("robert",20,"bold"),background="lightgreen")
lbl2=tk.Label(app,text="Last_Name",font=("robert",20,"bold"),background="lightgreen")
lbl3=tk.Label(app,text="Phone_No",font=("robert",20,"bold"),background="lightgreen")
lbl4=tk.Label(app,text="Email",font=("robert",20,"bold"),background="lightgreen")
lbl5=tk.Label(app,text="Address",font=("robert",20,"bold"),background="lightgreen")
background="lightgreen"
lbl6=tk.Label(app,text=":",font=("robert",20,"bold"),background="lightgreen")
lbl7=tk.Label(app,text=":",font=("robert",20,"bold"),background="lightgreen")
lbl8=tk.Label(app,text=":",font=("robert",20,"bold"),background="lightgreen")
lbl9=tk.Label(app,text=":",font=("robert",20,"bold"),background="lightgreen")
lbl10=tk.Label(app,text=":",font=("robert",20,"bold"),background="lightgreen")


input1=tk.Entry(app,font=("robert",20,"bold"),foreground="white",background="black")
input2=tk.Entry(app,font=("robert",20,"bold"),foreground="white",background="black")
input3=tk.Entry(app,font=("robert",20,"bold"),foreground="white",background="black")
input4=tk.Entry(app,font=("robert",20,"bold"),foreground="white",background="black")
input5=tk.Text(app,font=("robert",20,"bold"),foreground="white",background="black",height=2,width=20)

lbl1.grid(row=1,column=1)
lbl2.grid(row=2,column=1,pady=20)
lbl3.grid(row=3,column=1)
lbl4.grid(row=4,column=1,pady=20)
lbl5.grid(row=5,column=1)

lbl6.grid(row=1,column=2)
lbl7.grid(row=2,column=2)
lbl8.grid(row=3,column=2)
lbl9.grid(row=4,column=2)
lbl10.grid(row=5,column=2)

input1.grid(row=1,column=3)
input2.grid(row=2,column=3)
input3.grid(row=3,column=3)
input4.grid(row=4,column=3)
input5.grid(row=5,column=3)

btn=tk.Button(app,text="Click Me !",font=("robert",10,"bold"),foreground="black",background="silver",command=save_data)
btn.grid(row=6,column=3,pady=26)

# result=tk.Label(app,text="",font=("robert",20,"bold"),foreground="red",background="lightgreen")
# result.pack(pady=20)

app.mainloop()