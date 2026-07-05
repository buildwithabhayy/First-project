#Inner class
# #outer
# class outer:
#     def __init__(self):
#         self.name="outer class"
#     class inner:
#         def __init__(self):
#             self.name="inner class"
#         def display(self):
#             print("This is inner class")
# a=outer()
# print(a.name)

#inner
# class outer:
#     def __init__(self):
#         self.name="outer class"
#     class inner:
#         def __init__(self):
#             self.name="inner class"
#         def display(self):
#             print("This is inner class")
# a=outer()
# b=a.inner()
# b.display()

#Q1
# class car:
#     def __init__(self,brand,model):
#         self.brand=brand
#         self.model=model
#         self.status=self.engine()
#     class engine:
#         def __init__(self):
#             self.status="Off"
#         def start(self):
#             self.status="Running"
#             print("Engine started")
#         def stop(self):
#             self.status="Stop"
#             print("Engine stopped")
#     def display(self):
#         if self.status=="Running":
#             print("Engine started")
#         else:
#             print("Engine stopped")
# a=car("Toyota","Crysta")
# b=a.engine()
# b.start()

#Multiple inner class
# class computer:
#     def __init__(self):
#         self.CPU=self.CPU()
#         self.RAM=self.RAM()   
#     class CPU:
#         def processor(self):
#             print("Data processing")
#     class RAM:
#         def store(self):
#             print("Stored data") 
# a=computer()
# a.CPU.processor()      
# a.RAM.store()                   

#create a class user with details.name,contact no.create class product with price and qty.create a class cart that allows adding product,removing them and cal total with 12% tax.if total greater than 5000 apply 5% off.
class user:
    def __init__(self,name,contactno):
        self.name=name
        self.contactno=contactno
class product:
    def __init__(self):
        self.price=int(input("Enter price"))
        self.qty=int(input("Enter qty"))
class cart(user,product):
    def __init__(self, name, contactno,price,qty):
        user.__init__(self,name,contactno)
        product.__init__(self)
        self.price.extend(price)
        self.qty.extend(qty)
    def add(self,add_qty,add_price):
        self.qty.append(add_qty)
        self.price.append(add_price)
        print("added quantities are ",add_qty)
        print("Added price are",add_price)
        print("Qty",self.qty)
        print("price",self.price)
        print(self.name)
p=cart("tejus",99999999)
p.add(4,50)



        
   
   
      


            
        