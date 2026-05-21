# class Student:
#     collage_name = " Srinivas University "
#     s_id = 6710123
#     email = " sayana@gmail.com "

#     def study(self):
#         print("Studying")

#     def coding(self):
#         print("Coding...")

# ziya = Student()
# ziya.coding()
# ziya.study()
# print(ziya.collage_name)
# print(ziya.s_id)             # ingne aanu oru class um object um create cheyynnath




# class college:
#     college_name = 'Srinivas'      # attribute
    
#     def placement(self):
#         print("100% placement assist")

#     def management(self):
#         print(" Best one in India ")


# c3 = college()    # c3 obejct
# d3 = college()



""" access attributes using object """

# print(c3.college_name)
# print(d3.college_name)

# c3.placement()
# c3.management()

# d3.placement()
# d3.management()




# class Car:
#     brand_name = 'BMW'     # class attribute
#     owner = 'Sayana'

#     def __init__(self, edition_name, price, milage):    
#         self.e_name = edition_name    # instance attribute 
#         self.price = price            # instance attribute
#         self.milage = milage          # instance attribute

# m2 = Car('M2 Sports', 25000000, 25)
# m5 = Car('M5', 30000000, 8)

# print(m2.brand_name)
# print(m5.brand_name)

# print(m2.owner)
# print(m5.owner)

# print(m2.e_name)
# print(m5.e_name)

# print(m2.price)
# print(m5.price)

# print(m2.milage)
# print(m5.milage)   




# class Student:
#     collage_name = 'Srinivas University'   # class attribute
#     place = 'Manglore'                     # class attribute

#     def __init__(self,student_name, student_id, trainer, batch):
#         self.s_name = student_name      # instance attribute
#         self.s_id = student_id          # instance attribute
#         self.trainer = trainer          # instance attribute
#         self.batch = batch              # instance attribute

# Sayana = Student('Sayana V', 6701689, 'lavanya', 'C7')
# Navaneetha = Student('Navaneetha K', 6701987, 'lakshmi','C3')
# Munnu = Student('Moosa Munavir', 6798408, 'dhanusha', 'C1')

# print(Sayana.s_name)
# print(Navaneetha.s_name)
# print(Munnu.s_name)

# print(Sayana.s_id)
# print(Navaneetha.s_id)
# print(Munnu.s_id)

# print(Sayana.trainer)
# print(Navaneetha.trainer)
# print(Munnu.trainer)

# print(Sayana.batch)
# print(Navaneetha.batch)
# print(Munnu.batch)




# class Student:
#     collage_name = 'Srinivas University'   
#     place = 'Manglore'                    

#     def __init__(self,student_name, student_id, trainer, batch):
#         self.s_name = student_name      
#         self.s_id = student_id          
#         self.s_trainer = trainer          
#         self.s_batch = batch   

#     def get_details(self):
#         print(f"id : ")




# class Employee:
#     company_name = "Quest Innovative Solutions"

#     def __init__(self,name,salary): #instance reference 






""" Create a class Student with attributes name and age. Display the details """


# class Student:
#     college = "Srinivas"
#     branch = "Mangalore"

#     def __init__(self, id, name, email, phone):
#         self.s_id = id
#         self.s_name = name
#         self.s_email = email
#         self.s_phoen = phone

#     def study(self):
#         print(f"{self.s_name} Studying...")

#     def sleep(self):
#         print("Sleeping...")

# sayana = Student(610551, "Sayana V","sayana.v1239@gmail.com", 9061182332)
# sayana.study()





# class Student:
#     collage_name = 'Srinivas University'   
#     place = 'Manglore'                    

#     def __init__(self,student_name, student_id, trainer, batch):
#         self.s_name = student_name      
#         self.s_id = student_id          
#         self.s_trainer = trainer          
#         self.s_batch = batch   

#     def get_details(self):
#         print(f"id : {self.s_id}\n name :{self.s_name}\n batch :{self.batch}\n trainer :{self.trainer}")     

# nidha=Student('23DE057','fathimath nidha','C3','sudharani')                    
# ziyada = Student('23DE158','ziyada fathima','c7','lavanya')
# navaneetha = Student('23DE106','navaneetha k','c6','lakshmi')
# sayana = Student('23DE132','sayana v','c5','lavanya')

# print(nidha.college_name)                
# print(ziyada.place)                    

# print(sayana.s_id)

# print(navaneetha.trainer)

# nidha.get_details()     



# class bank:
#     bank_name='punjab'               #class attribute

#     def __init__(self,account_no,holder_name,branch,IFSC,balance=0):
#         self.account_no = account_no #initilaze instance attribute 
#         self.holder_name = holder_name
#         self.branch= branch
#         self.IFSC=IFSC
#         self.balance = balance

#     def get_details(self):
#         print(f"bank_name : {bank.bank_name} \n account_no : {self.account_no}\n holder_name : {self.holder_name}\n branch : {self.branch}\n IFSC :{self.IFSC} \n balance:{self.balance}")
    
#     def get_balance(self):
#         print(f"your current balance is INR: {self.balance}")

#     def deposite(self , amount):
#         self.balance += amount
#         print(f"INR (amount) credited to your account .current balance INR {self.balance}")

#     def withdraw(self,amount):
#         if self.balance < amount:
#             print("insuficcient balance...⚠️")
#         else:
#             self.balance -= amount
#             print(f"INR {amount} debited from your account.current balance is INR{self.balance}")

#     def __del__(self):
#         print("object deleted")


# sayana = bank(65432745,"Sayana V","kasargod",3874663)
# print(getattr(sayana, 'balance'))

# print(hasattr(sayana, 'IFSC')) # indank true
# print(hasattr(sayana,'age'))# illenk false

# print(setattr(sayana,'age',21)) #illathe attribute kodtha add aum
# print(sayana.age)                 #illadh kodtha 

# print(delattr(sayana,'age'))


# sayana.get_details()
# sayana.get_balance()
# sayana.deposite(200000)
# sayana.deposite(500)
# sayana.withdraw(300000)

# nidha = bank(357367812,'fathimath nidha', 'kanhangad',"974347")
# nidha.get_details()
# nidha.deposite(300000)
# nidha.withdraw(100000)




"""   """

class Bank:
    bank_name = "SBI"

    def __init__(self, acc_no, name, ifsc, balance):
        self.__acc_no = acc_no
        self.name = name
        self.ifsc = ifsc
        self._balance = balance

    def deposite(self, amount):
        self._balance += amount
        print(f"{amount} credited successfully. Balance : {self._balance}")

    def withdraw(self, amount):
        if self._balance >= amount:
            self._balance -= amount
            print(f"{amount} debited successfully, available balance : {self._balance}")
        else:
            print("Insufficient balance.....")

    def getbalance(self):
        print(f"available balance : {self._balance}")

    def __del__(self):
        print("Constructor Deleted......")

sayana = Bank(acc_no = 45678294650,name = "Sayana V",ifsc = "984764574839",balance = 5000)
sayana.getbalance()
sayana.deposite(500)
sayana.withdraw(15000)
sayana.withdraw(1000)





























































































