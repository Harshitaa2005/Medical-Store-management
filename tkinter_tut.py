from tkinter import *
import sqlite3
from tkinter import messagebox
from tkinter import ttk

'''t=sqlite3.connect("admin.db")
l=t.cursor()
d = Tk()
d.geometry('2400x1400')
d.title("STAFF DETAILS")
Label(d, text="NAME ").grid(row=0, column=0, ipadx=12)
Label(d, text="POSITION ").grid(row=0, column=1, ipadx=12)
Label(d, text="CONTACT NUMBER ").grid(row=0, column=2, ipadx=12)
Label(d, text="ADDRESS ").grid(row=0, column=3, ipadx=12)

l.execute("select * from staff_details")


i=0
for student in l:
    for j in range(len(student)):
        e = Entry(d, width=30, fg='blue')
        e.grid(row=i+1, column=j)
        e.insert(END, student[j])
    i=i+1



d.mainloop()
t=sqlite3.connect("medicine.db")
l=t.cursor()
d = Tk()
d.geometry('2400x1400')
d.title("PRODUCT DETAILS")
Label(d, text="Product_ID ").grid(row=0, column=0, ipadx=5)
Label(d, text="Product_name ").grid(row=0, column=1, ipadx=5)
Label(d, text="Manufacturer").grid(row=0, column=2, ipadx=5)
Label(d, text="Supplier ").grid(row=0, column=3, ipadx=5)
Label(d, text="Quantity ").grid(row=0, column=4, ipadx=5)
Label(d, text="Expiry_date ").grid(row=0, column=5, ipadx=5)
Label(d, text="Purpose ").grid(row=0, column=6, ipadx=5)

l.execute("select * from product")
i = 0
for student in l:
    for j in range(len(student)):
        e = Entry(d, width=30, fg='blue')
        e.grid(row=i + 1, column=j)
        e.insert(END, student[j])
    i = i + 1

d.mainloop()'''
t=sqlite3.connect("medicine.db")
l=t.cursor()
d=Tk()
def modify():
    messagebox.showinfo("DONE", "Record succesfully modified!")
    l.execute("UPDATE product SET Name='"+e5.get()+"',Position='"+e6.get()+"',Contact='"+e7.get()+"',Address='"+e8.get()+"' where Contact='"+e3.get()+"'")
    t.commit()
    messagebox.showinfo("DONE","Record succesfully modified!")


Label(d, text="OLD NAME ").grid(row=0, column=0, ipadx=12)
e1=Entry(d).grid(row=0,column=1)
Label(d, text="OLD POSITION ").grid(row=1, column=0, ipadx=12)
e2=Entry(d).grid(row=1, column=1)
Label(d, text="OLD CONTACT NUMBER ").grid(row=2, column=0, ipadx=12)
e3=ttk.Entry(d).grid(row=2, column=1)
Label(d, text="OLD ADDRESS ").grid(row=3, column=0, ipadx=12)
e4=Entry(d).grid(row=3, column=1)
    #new data:
Label(d, text="NEW NAME ").grid(row=0, column=3, ipadx=12)
e5 = ttk.Entry(d).grid(row=0, column=4)
Label(d, text="NEW POSITION ").grid(row=1, column=3, ipadx=12)
e6 = ttk.Entry(d).grid(row=1, column=4)
Label(d, text="NEW CONTACT NUMBER ").grid(row=2, column=3, ipadx=12)
e7 = ttk.Entry(d).grid(row=2, column=4)
Label(d, text="NEW ADDRESS ").grid(row=3, column=3, ipadx=12)
e8 = ttk.Entry(d).grid(row=3, column=4)
Button(d,text="SET",fg='black',width=30,bg='white',command=modify).grid(row=4,column=2)

d.mainloop()