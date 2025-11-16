import sqlite3
import datetime
login=sqlite3.connect("admin.db")
l=login.cursor()
c=sqlite3.connect("medicine.db")
d=c.cursor()
d.execute("select * from product")
vf=d.fetchall()
for i in vf:
    print(i)

'''l.execute("CREATE TABLE IF NOT EXISTS login_details(Username text,Password text)")
user=" "
password=" "
for i in range(8):
    user=input("enter username: ")
    password=input("enter password: ")
    d=(user,password)
    l.execute("INSERT INTO login_details VALUES (?,?)",d)

login.commit()'''
l.execute("select * from login_details")
c=l.fetchall()
for i in c:
    print(i)
login.close()
'''c=sqlite3.connect("admin.db")
d=c.cursor()
d.execute("CREATE TABLE IF NOT EXISTS staff_details(Name text,Position text, Contact int, Address text ) ")
name=""
pos=""
contact=0
add=""
q=()
for i in range(8):
    name = input("enter name: ")
    pos = input("enter position: ")
    contact = int(input("enter phone no.: "))
    add =input("enter address: ")
    q=(name,pos,contact,add)
    d.execute("INSERT INTO staff_details VALUES (?,?,?,?)",q)

c.commit()
c.close()'''
'''l.execute("select * from staff_details")
v=l.fetchall()
for i in v:
    print("Name: ",i[0],"\nPosition: ",i[1],"\nPhone number: ",i[2],"\nAddress: ",i[3])
login.close()'''
'''c=sqlite3.connect("medicine.db")
d=c.cursor()
d.execute("CREATE TABLE IF NOT EXISTS supplier(Supplier_ID int,Supplier_name text,Contact int, Address text ) ")
id=0
name=""
contact=0
add=""
q=()
for i in range(4):
    id = int(input("enter id: "))
    name = input("enter name: ")
    contact = int(input("enter phone no.: "))
    add =input("enter address: ")
    q=(id,name,contact,add)
    d.execute("INSERT INTO supplier VALUES (?,?,?,?)",q)

c.commit()'''

'''c=sqlite3.connect("medicine.db")
d=c.cursor()
d.execute("select * from supplier")
v=d.fetchall()
for i in v:
    print("Supplier Name: ",i[1])
d.execute("CREATE TABLE IF NOT EXISTS product(Product_ID int,Product_name text,Manufacturer text, Supplier text, Quantity int,Expiry_date TIMESTAMP,Purpose text) ")
p_id=0
name=""
manufacturer=""
sup=" "
quantity=0
date=""
purpose=""
q=()
for i in range(4):
    p_id = int(input("enter product id: "))
    name = input("enter product name: ")
    manufacturer = input("enter manufacturer: ")
    sup = input("enter supplier name: ")
    quantity = int(input("enter quantity: "))
    print("enter expiry date: ")
    date=input(datetime.date)
    purpose=input("enter purpose of the medicine: ")
    q=(p_id,name,manufacturer,sup,quantity,date,purpose)
    d.execute("INSERT INTO product VALUES (?,?,?,?,?,?,?)",q)

c.commit()'''
'''d.execute("select * from product")
vf=d.fetchall()
for i in vf:
    print("medicine name: ",i[1])
c=sqlite3.connect("medicine.db")
d=c.cursor()
d.execute("select COUNT(Product_ID) from product")
i=d.fetchone()
print(i[0])'''
'''
c=sqlite3.connect("medicine.db")
d=c.cursor()
d.execute("select * from supplier")
v=d.fetchall()
for i in v:
    print(i[0],i[1],i[2],i[3])'''