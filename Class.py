# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# p1=Person("Emil",25)
# print(p1.name)
# print(p1.age)

#Create a class person with attribute name and age.create a object using meathod
# class person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def hey(self):
#         print("My name is",self.name,"my age is",self.age)
# p1=person("Abhay",19)
# p1.hey()

#create a class circle that takes radius as input and has network to calculate are and circumference
# class circle:
#     def __init__(self,radius):
#         self.radius=radius
#     def area(self):
#         print("The area of circle is",3.14*self.radius**2)
#     def circumference(self):
#         print("Circumference of circle is",2*3.14*self.radius)
# p1=circle(5)
# p1.area()
# p1.circumference()

#create a class laptop with 2 functions first to store values to object and second to print that values.Values are name,price,ram,storage,proccesor
# class laptop:
#     def store(self,name,price,ram,storage,processor):
#         self.name=name
#         self.price=price
#         self.ram=ram
#         self.storage=storage
#         self.processor=processor
#     def show(self):
#         print("name is",self.name,"price is",self.price,"ram is",self.ram,"storage capactiy is",self.storage,"proccesor is",self.processor)
# p1=laptop()
# p1.store("mac",200000,8,256,"i3")
# p1.show()

#create a class person without init meathod
# class laptop:
#     pass
# pl=laptop()
# pl.name="Toyota"
# pl.model=2014
# print(pl.name)
# print(pl.model)

#Create a class calculator with meathods to add,subtract,multply and divide two numbers
# class calculator:
#     def __init__(self,a,b):
#         self.a=a
#         self.b=b
#     def add(self):
#         print(self.a+self.b)
#     def sub(self):
#         print(self.a-self.b)
#     def multply(self):
#         print(self.a*self.b)
#     def divide(self):
#         print(self.a/self.b)
# p=calculator(4,5)
# p.add()
# p.sub()
# p.multply()
# p.divide()

#Create a class bank.create 4 functions-user details,view details,deposit,withdraw.things in user details-username,accno,email,available balance.
# class bank:
#     def user_details(self,username,accno,email,available_balance):
#         self.username=username
#         self.accno=accno
#         self.email=email
#         self.available_balance=available_balance
#     def view_details(self):
#         print("username is",self.username)
#         print("acc no is",self.accno)
#         print("email is",self.email)
#         print("available balance is",self.available_balance)
#     def deposit(self,amount):
#         self.available_balance+=amount
#         print(self.available_balance)
#     def withdraw(self,amount):
#         if self.available_balance>=amount:
#             self.available_balance-=amount
#             print(self.available_balance)
    
# p=bank()
# p.user_details("Tejus",849,"tejus@gmail.com",0)
# p.view_details()
# p.deposit(5000)
# p.withdraw(3000)
# p.available_balance()

#create a class employee with name,id and salary.Add a meathod to give 10%raise to salary
# class employee:
#     def __init__(self,name,id,salary):
#         self.name=name
#         self.id=id
#         self.salary=salary
#     def fun(self):
#         a=self.salary+(10/100*self.salary)
#         print("New salary after incrimation of salary is",a)
# f=employee("Tejus",492,100000)
# f.fun()

#create a class shopping cart.Collect and store name,quantity,price from user.create another function bill to cal total bill.
# class shopping_cart:
#     def __init__(self):
#         self.name=input("Enter ur name")
#         self.quantity=int(input("Enter quanity"))
#         self.price=int(input("Enter price"))
#     def bill(self):
#         a=self.quantity*self.price
#         print("Total bill is",a)
# p=shopping_cart()
# p.bill()


        






        
        

