from tkinter import *
import sqlite3
from tkinter import messagebox


login=sqlite3.connect("admin.db")
l=login.cursor()

med=sqlite3.connect("medicine.db")
m=med.cursor()

def open_win():
    global apt
    apt = Tk()
    apt.geometry('1900x1900')
    apt.configure(bg='white')
    apt.title('Login')
    #FOR SECOND PAGE
    Label(apt, text="WELCOME", font=('times new roman', 45,), fg='blue',bg='white').grid(row=1, column=1)
    Label(apt, text="MEDICAL STORE MANAGEMENT SYSTEM", font=('times new roman', 25), fg='red',bg='white').grid(row=2, column=1)
    Label(apt, text="Easily manage all your medicines", font=('times new roman', 15,), fg='green',bg='white').grid(row=3, column=1,pady=5)
    Label(apt, text="-"*150, font=('ariel', 15,), fg='green',bg='white').grid(row=4, column=1, pady=5)

    Label(apt, text="STAFF MANAGEMENT", bg='black', fg='white', font=('ariel', 12),width=25).grid(row=8, column=0,padx=10,pady=5)
    Button(apt, text='View staff details', width=25, bg='green', font=('ariel', 12), fg='white', command=view_staff).grid(row=9, column=0,padx=10,pady=5)
    Button(apt, text='Update details of any member', bg='green', font=('ariel', 12), fg='white', width=25, command=update_staff).grid(row=10, column=0,padx=10,pady=5)
    Button(apt, text='Remove details of a peson', bg='red', font=('ariel', 12), fg='white', width=25, command=del_staff).grid(row=11, column=0,padx=10,pady=5)
    Button(apt, text='Insert details of new member', bg='red', font=('ariel', 12), fg='white', width=25,command=insert_staff).grid(row=12, column=0, padx=10, pady=5)

    Label(apt, text="PRODUCT MANAGEMENT", bg='black', font=('ariel', 12), fg='white',width=25).grid(row=8, column=1,padx=10,pady=5)
    Button(apt, text='View Products', width=25, bg='blue', font=('ariel', 12), fg='white', command=view_prod).grid(row=9,column=1,padx=10,pady=5)
    Button(apt, text='Update details', bg='blue', fg='white', font=('ariel', 12), width=25, command=update_prod).grid(row=10,column=1,padx=10,pady=5)
    Button(apt, text='Remove a product from stock', bg='red', fg='white', font=('ariel', 12), width=25, command=del_prod).grid(row=11, column=1,padx=10,pady=5)
    Button(apt, text='Insert a new  product in stock', bg='red', fg='white', font=('ariel', 12), width=25,command=insert_prod).grid(row=12, column=1, padx=10, pady=5)

    Label(apt, text="OTHER OPERATIONS", bg='black', font=('ariel', 12), fg='white', width=25).grid(row=8, column=2,padx=10, pady=5)
    Button(apt, text='Search staff members', width=25, bg='yellow', font=('ariel', 12), fg='black',command=search_staff).grid(row=9, column=2, padx=10,pady=5)
    Button(apt, text='Search Products', width=25, bg='yellow', font=('ariel', 12), fg='black',command=search_prod).grid(row=10,column=2,padx=10, pady=5)
    Button(apt, text='View Supplier\'s details ', width=25, bg='yellow', font=('ariel', 12), fg='black',command=view_sup).grid(row=11, column=2, padx=10, pady=5)
    Button(apt, text='QUIT', width=25, bg='red', font=('ariel', 12), fg='black',command=apt.destroy).grid(row=12, column=2, padx=10, pady=5)

    apt.mainloop()

def back():
    global d
    d.destroy()
    open_win()


def view_sup():
    apt.destroy()
    global d
    d = Tk()
    d.configure(bg='white')
    d.title("SUPPLIER'S DETAILS")
    Label(d, text="Supplier_ID ",bg='white',fg='black').grid(row=0, column=0, ipadx=12)
    Label(d, text="Supplier_name ",bg='white',fg='black').grid(row=0, column=1, ipadx=12)
    Label(d, text="Contact ",bg='white',fg='black').grid(row=0, column=2, ipadx=12)
    Label(d, text="Address ",bg='white',fg='black').grid(row=0, column=3, ipadx=12)
    m.execute("select * from supplier")
    i = 0
    for student in m:
        for j in range(len(student)):
            e = Entry(d, width=30, fg='black',bg='white')
            e.grid(row=i + 1, column=j)
            e.insert(END, student[j])
        i = i + 1
    Button(d, text="BACK", bg='black', fg='white', font=('ariel', 12), width=15, command=back).grid(row=i + 1, column=0,sticky=SW)
    d.mainloop()

def view_staff():
    apt.destroy()
    global d
    d = Tk()
    d.title("STAFF DETAILS")
    d.configure(bg='white')
    Label(d, text="NAME ",bg='white').grid(row=0, column=0, ipadx=12)
    Label(d, text="POSITION ",bg='white').grid(row=0, column=1, ipadx=12)
    Label(d, text="CONTACT NUMBER ",bg='white').grid(row=0, column=2, ipadx=12)
    Label(d, text="ADDRESS ",bg='white').grid(row=0, column=3, ipadx=12)
    l.execute("select * from staff_details")
    i = 0
    for student in l:
        for j in range(len(student)):
            e = Entry(d, width=30, fg='black',bg='white')
            e.grid(row=i + 1, column=j)
            e.insert(END, student[j])
        i = i + 1
    Button(d,text="BACK",bg='black',fg='white',font=('ariel',12),width=15,command=back).grid(row=i+1,column=0,sticky=SW)
    d.mainloop()

def modify_name():
    global d,e5,e6,e7,e8,e3
    a=e5.get()
    b=e6.get()
    c=e7.get()
    d=e8.get()
    e=e3.get()

    l.execute("UPDATE staff_details SET Name='"+a+"',Position='"+b+"',Contact='"+c+"',Address='"+d+"'  where Contact='"+e+"' ")
    login.commit()
    messagebox.showinfo("DONE","Record succesfully modified!")

def update_staff():
    apt.destroy()
    global d,e5,e6,e7,e8,e3
    d=Tk()
    d.geometry('1000x130')
    d.title("UPDATING")
    d.configure(bg='white')
    Label(d, text="OLD NAME ",bg='white').grid(row=0, column=0, ipadx=12)
    e1 =Entry(d)
    e1.grid(row=0, column=1)
    Label(d, text="OLD POSITION ",bg='white').grid(row=1, column=0, ipadx=12)
    e2 = Entry(d)
    e2.grid(row=1, column=1)
    Label(d, text="OLD CONTACT NUMBER ",bg='white').grid(row=2, column=0, ipadx=12)
    e3 = Entry(d)
    e3.grid(row=2, column=1)
    Label(d, text="OLD ADDRESS ",bg='white').grid(row=3, column=0, ipadx=12)
    e4 = Entry(d)
    e4.grid(row=3, column=1)

    # new data:
    Label(d, text="NEW NAME ",bg='white').grid(row=0, column=3, ipadx=12)
    e5 = Entry(d)
    e5.grid(row=0, column=4)
    Label(d, text="NEW POSITION ",bg='white').grid(row=1, column=3, ipadx=12)
    e6 =Entry(d)
    e6.grid(row=1, column=4)
    Label(d, text="NEW CONTACT NUMBER ",bg='white').grid(row=2, column=3, ipadx=12)
    e7 = Entry(d)
    e7.grid(row=2, column=4)
    Label(d, text="NEW ADDRESS ",bg='white').grid(row=3, column=3, ipadx=12)
    e8 = Entry(d)
    e8.grid(row=3, column=4)

    Button(d, text="SET", fg='white', width=30, bg='red', command=modify_name).grid(row=8, column=2)
    Button(d, text="BACK", fg='white', width=30, bg='black', command=back).grid(row=8, column=3)


    d.mainloop()
def add_staff():
    global d, name, pos, contact, add
    e1=name.get()
    e2=pos.get()
    e3=contact.get()
    e4=add.get()
    q=(e1,e2,e3,e4)
    l.execute("INSERT INTO staff_details VALUES (?,?,?,?)",q)
    login.commit()
    messagebox.showinfo("DONE", "Record succesfully added!")

def insert_staff():
    apt.destroy()
    global d,name,pos,contact,add
    d=Tk()
    d.configure(bg='white')
    d.title("ADD STAFF")
    Label(d, text="NAME ",bg='white').grid(row=0, column=0, ipadx=12)
    name=Entry(d)
    name.grid(row=0,column=1)
    Label(d, text="POSITION ",bg='white').grid(row=1, column=0, ipadx=12)
    pos = Entry(d)
    pos.grid(row=1, column=1)
    Label(d, text="CONTACT NUMBER ",bg='white').grid(row=2, column=0, ipadx=12)
    contact = Entry(d)
    contact.grid(row=2, column=1)
    Label(d, text="ADDRESS ",bg='white').grid(row=3, column=0, ipadx=12)
    add = Entry(d)
    add.grid(row=3, column=1)
    Button(d, text="INSERT", fg='white', width=30, bg='red', command=add_staff).grid(row=6 ,column=1,pady=5)
    Button(d, text="BACK", fg='white', width=30, bg='black', command=back).grid(row=6, column=2,pady=5)

    d.mainloop()
def search_s():
    global d,name
    w=Tk()
    w.configure(bg='white')
    Label(w, text="NAME ",bg='white').grid(row=0, column=0, ipadx=12)
    Label(w, text="POSITION ",bg='white').grid(row=0, column=1, ipadx=12)
    Label(w, text="CONTACT NUMBER ",bg='white').grid(row=0, column=2, ipadx=12)
    Label(w, text="ADDRESS ",bg='white').grid(row=0, column=3, ipadx=12)
    l.execute("select * from staff_details where Name='"+name.get()+"'  ")
    i = 0
    for student in l:
        for j in range(len(student)):
            e = Entry(w, width=30, fg='black',bg='white')
            e.grid(row=i + 1, column=j)
            e.insert(END, student[j])
        i = i + 1
    Button(w, text="BACK", bg='black', fg='white', font=('ariel', 12), width=15, command=back).grid(row=i + 1, column=0,sticky=SW)



def search_staff():
    apt.destroy()
    global d,name
    d=Tk()
    d.title("Search Staff")
    d.configure(bg='white')
    Label(d, text="NAME ",bg='white').grid(row=0, column=0, ipadx=12)
    name = Entry(d)
    name.grid(row=0, column=1)
    Button(d, text="View", fg='white', width=30, bg='red', command=search_s).grid(row=6, column=1, pady=5)
    Button(d, text="BACK", fg='white', width=30, bg='black', command=back).grid(row=6, column=2, pady=5)

    d.mainloop()


def del_s():
    global  d,a1
    l.execute("DELETE from staff_details where Contact='" + a1.get() + "'")
    login.commit()
    messagebox.showinfo("DONE", "Record succesfully deleted!")
    d.destroy()


def del_staff():
    apt.destroy()
    global d,a1
    d = Tk()
    d.configure(bg='white')
    d.geometry('400x100')
    d.title("DELETE RECORD")
    Label(d, text="CONTACT NUMBER OF THE PERSON ",bg='white').grid(row=1, column=0, ipadx=12)
    a1 =Entry(d)
    a1.grid(row=1, column=1)
    Button(d,text="DELETE",command=del_s,bg='red',fg='white',width=14).grid(row=2,column =0 )
    Button(d, text="BACK", command=back, bg='black', fg='white', width=14).grid(row=2, column=1)
    d.mainloop()

def search_p():
    global d,id
    w=Tk()
    w.configure(bg='white')
    Label(w, text="Product_ID ",bg='white').grid(row=0, column=0, ipadx=5)
    Label(w, text="Product_name ",bg='white').grid(row=0, column=1, ipadx=5)
    Label(w, text="Manufacturer",bg='white').grid(row=0, column=2, ipadx=5)
    Label(w, text="Supplier ",bg='white').grid(row=0, column=3, ipadx=5)
    Label(w, text="Quantity ",bg='white').grid(row=0, column=4, ipadx=5)
    Label(w, text="Expiry_date ",bg='white').grid(row=0, column=5, ipadx=5)
    Label(w, text="Purpose ",bg='white').grid(row=0, column=6, ipadx=5)

    m.execute("select * from product where Product_ID='"+id.get()+"' ")
    i = 0
    for student in m:
        for j in range(len(student)):
            e = Entry(w, width=30, fg='black',bg='white')
            e.grid(row=i + 1, column=j)
            e.insert(END, student[j])
        i = i + 1

    Button(w, text="BACK", bg='black', fg='white', font=('ariel', 12), width=15, command=back).grid(row=i + 1, column=0,
                                                                                                    sticky=SW)
    w.mainloop()

def search_prod():
    apt.destroy()
    global d,id
    d=Tk()
    d.configure(bg='white')
    d.title("Search Product")
    Label(d, text="Product_ID ",bg='white').grid(row=0, column=0, ipadx=5)
    id = Entry(d)
    id.grid(row=0, column=1)
    Button(d, text="View", fg='white', width=30, bg='red', command=search_p).grid(row=3, column=1, pady=5)
    Button(d, text="BACK", fg='white', width=30, bg='black', command=back).grid(row=3, column=2, pady=5)

    d.mainloop()


def view_prod():
    apt.destroy()
    global d
    d = Tk()
    d.title("PRODUCT DETAILS")
    d.configure(bg='white')
    Label(d, text="Product_ID ",bg='white').grid(row=0, column=0, ipadx=5)
    Label(d, text="Product_name ",bg='white').grid(row=0, column=1, ipadx=5)
    Label(d, text="Manufacturer",bg='white').grid(row=0, column=2, ipadx=5)
    Label(d, text="Supplier ",bg='white').grid(row=0, column=3, ipadx=5)
    Label(d, text="Quantity ",bg='white').grid(row=0, column=4, ipadx=5)
    Label(d, text="Expiry_date ",bg='white').grid(row=0, column=5, ipadx=5)
    Label(d, text="Purpose ",bg='white').grid(row=0, column=6, ipadx=5)

    m.execute("select * from product")
    i = 0
    for student in m:
        for j in range(len(student)):
            e = Entry(d, width=30, fg='black',bg='white')
            e.grid(row=i + 1, column=j)
            e.insert(END, student[j])
        i = i + 1

    Button(d, text="BACK", bg='black', fg='white', font=('ariel', 12), width=15, command=back).grid(row=i + 1,column=0,sticky=SW)
    d.mainloop()

def modify_prod():
    global d,oid,nid,nname,nmanu,nsup,nquan,ndate,npur
    old=oid.get()
    id=nid.get()
    name=nname.get()
    manu=nmanu.get()
    sup=nsup.get()
    quan=nquan.get()
    date=ndate.get()
    pur=npur.get()
    m.execute("UPDATE product SET Product_ID='"+id+"', Product_name='"+name+"', Manufacturer='"+manu+"', Supplier='"+sup+"', Quantity='"+quan+"', Expiry_date='"+date+"', Purpose='"+pur+"' where Product_ID='"+old+"' ")
    med.commit()
    messagebox.showinfo("DONE","Record successfully modified!")


def update_prod():
    apt.destroy()
    global d,oid,nid,nname,nmanu,nsup,nquan,ndate,npur
    d=Tk()
    d.configure(bg='white')
    d.title("UPDATING DETAILS")
    Label(d, text="OLD Product_ID ",bg='white').grid(row=0, column=0, ipadx=12)
    oid = Entry(d)
    oid.grid(row=0, column=1)
    Label(d, text="OLD Product_name ",bg='white').grid(row=1, column=0, ipadx=12)
    oname = Entry(d)
    oname.grid(row=1, column=1)
    Label(d, text="OLD Manufacturer ",bg='white').grid(row=2, column=0, ipadx=12)
    omanu = Entry(d)
    omanu.grid(row=2, column=1)
    Label(d, text="OLD Supplier ",bg='white').grid(row=3, column=0, ipadx=12)
    osup= Entry(d)
    osup.grid(row=3, column=1)
    Label(d, text="OLD Quantity ",bg='white').grid(row=4, column=0, ipadx=12)
    oquan = Entry(d)
    oquan.grid(row=4, column=1)
    Label(d, text="OLD Expiry_date ",bg='white').grid(row=5, column=0, ipadx=12)
    odate = Entry(d)
    odate.grid(row=5, column=1)
    Label(d, text="OLD Purpose  ",bg='white').grid(row=6, column=0, ipadx=12)
    opur = Entry(d)
    opur.grid(row=6, column=1)
    # new data:
    Label(d, text="NEW Product_ID ",bg='white').grid(row=0, column=3, ipadx=12)
    nid = Entry(d)
    nid.grid(row=0, column=4)
    Label(d, text="NEW Product_name ",bg='white').grid(row=1, column=3, ipadx=12)
    nname = Entry(d)
    nname.grid(row=1, column=4)
    Label(d, text="NEW Manufacturer ",bg='white').grid(row=2, column=3, ipadx=12)
    nmanu = Entry(d)
    nmanu.grid(row=2, column=4)
    Label(d, text="NEW Supplier ",bg='white').grid(row=3, column=3, ipadx=12)
    nsup = Entry(d)
    nsup.grid(row=3, column=4)
    Label(d, text="NEW Quantity ",bg='white').grid(row=4, column=3, ipadx=12)
    nquan = Entry(d)
    nquan.grid(row=4, column=4)
    Label(d, text="NEW Expiry_date ",bg='white').grid(row=5, column=3, ipadx=12)
    ndate = Entry(d)
    ndate.grid(row=5, column=4)
    Label(d, text="NEW Purpose  ",bg='white').grid(row=6, column=3, ipadx=12)
    npur = Entry(d)
    npur.grid(row=6, column=4)
    Button(d, text="SET", fg='white', width=30, bg='red', command=modify_prod).grid(row=8, column=2)
    Button(d, text="BACK", fg='white', width=30, bg='black', command=back).grid(row=8, column=3)

    d.mainloop()

def del_p():
    global d,a1
    m.execute("DELETE from product where Product_ID ='" + a1.get() + "'")
    med.commit()
    messagebox.showinfo("DONE", "Record succesfully deleted!")
    back()

def del_prod():
    apt.destroy()
    global d,a1
    d = Tk()
    d.configure(bg='white')
    d.geometry('350x130')
    d.title("DELETING A PRODUCT")
    Label(d, text="PRODUCT ID ",bg='white').grid(row=0, column=0, ipadx=9,padx=3,pady=15)
    a1 =Entry(d,width=24)
    a1.grid(row=0, column=1,padx=3,pady=15)
    Button(d, text="DELETE", command=del_p,bg='red',fg='white',width=20).grid(row=1, column=0,pady=15,padx=3)
    Button(d, text="BACK", command=back,bg='black',fg='white',width=20).grid(row=1, column=1,pady=15,padx=3)
    d.mainloop()

def add_prod():
    global d, id, name, manu, sup, quan, date, pur
    q=(id.get(),name.get(),manu.get(),sup.get(),quan.get(),date.get(),pur.get())
    m.execute("INSERT INTO product VALUES (?,?,?,?,?,?,?)",q)
    med.commit()
    messagebox.showinfo("DONE", "Record successfully added!")


def insert_prod():
    apt.destroy()
    global d,id,name,manu,sup,quan,date,pur
    d=Tk()
    d.configure(bg='white')
    d.title("ADDING NEW PRODUCT")
    Label(d, text="Product_ID ",bg='white').grid(row=0, column=0, ipadx=12)
    id = Entry(d)
    id.grid(row=0, column=1)
    Label(d, text="Product_name ",bg='white').grid(row=1, column=0, ipadx=12)
    name = Entry(d)
    name.grid(row=1, column=1)
    Label(d, text="Manufacturer ",bg='white').grid(row=2, column=0, ipadx=12)
    manu = Entry(d)
    manu.grid(row=2, column=1)
    Label(d, text="Supplier ",bg='white').grid(row=3, column=0, ipadx=12)
    sup = Entry(d)
    sup.grid(row=3, column=1)
    Label(d, text="Quantity ",bg='white').grid(row=4, column=0, ipadx=12)
    quan = Entry(d)
    quan.grid(row=4, column=1)
    Label(d, text="Expiry_date ",bg='white').grid(row=5, column=0, ipadx=12)
    date = Entry(d)
    date.grid(row=5, column=1)
    Label(d, text="Purpose  ",bg='white').grid(row=6, column=0, ipadx=12)
    pur = Entry(d)
    pur.grid(row=6, column=1)

    Button(d, text="INSERT", command=add_prod, bg='red', fg='white', width=20).grid(row=8, column=0, pady=15, padx=3)
    Button(d, text="BACK", command=back, bg='black', fg='white', width=20).grid(row=8, column=1, pady=15, padx=3)
    d.mainloop()


def again():
    global un, pwd, flag, root, apt
    root = Tk()
    root.geometry('720x400')
    root.configure(bg='white')
    root.title('LOGIN')
    Label(root, text="WELCOME", font=('ariel', 45,), fg='blue',bg='white').grid(row=3, column=1)
    Label(root, text="MEDICAL STORE MANAGEMENT", font=('ariel', 25,), fg='red',bg='white').grid(row=4, column=1)
    Label(root, text="Easily manage all your medicines", font=('ariel', 17,), fg='green',bg='white').grid(row=5, column=1)

    Label(root, text='----------------------------------------------------------', font=('ariel', 15,),bg='white' ).grid(row=7,column=1,columnspan=2)
    Label(root, text='Username', font=('ariel', 15,),bg='white').grid(row=8, column=0)
    un = Entry(root, width=30)
    un.grid(row=8, column=1)
    Label(root, text='Password', font=('ariel', 15,),bg='white' ).grid(row=9, column=0)
    pwd = Entry(root, width=30)
    pwd.grid(row=9, column=1)
    Button(root, width=6, bg='green', fg='white', text='Enter', font=('ariel', 15,), command=check).grid(row=10, column=1)
    Button(root, width=6, bg='red', fg='white', text='Close', font=('ariel', 15,), command=root.destroy).grid(row=11,column=1)

    root.mainloop()


def check():

    global un, pwd, login, root
    u = un.get()
    p = pwd.get()
    l.execute("select * from login_details")
    flag=0
    for i in l:
        if i[0] == u and i[1] == p:
            flag=1
            root.destroy()
            open_win()
    login.commit()
    if(flag==0):
        messagebox.showinfo("ERROR", "Wrong Username or password \n Plese try again!")


again()
