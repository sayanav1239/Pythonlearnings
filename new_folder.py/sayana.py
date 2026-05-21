# import math


# num1 = 5

# print(math.factorial(num1))


""" math module """

# import math


# print(math.sqrt(144))
# print(math.pow(2,4))
# print(math.factorial(5))
# print(math.ceil(5.6))
# print(math.floor(5.6))
# print(math.trunc(10.25))
# print(math.fabs(-1))
# print(math.fabs(-7.5))



""" random module """

# import random


# print(random.random())              # 0 to 1 n ullile ethenkilum random numbers veraan.
# print(random.randint(1,10))         # kodukkunna range nte ullile ethenkilum random aayittulla number veraan.
# print(random.randrange(1,10,2))     # ithil step um kuudi parnj kodukkaan pattum... range vare ulla random number .
# print(random.uniform(1,5))          # 

# students = ['sayana','navaneetha','nidha','ziyada','haifa','nivin','sanika']
# print(random.choice(students))      # random aayitt choose cheyyan 

# students = ['sayana','navaneetha','nidha','ziyada','haifa','nivin','sanika']
# print(random.choices(students,k = 3))      # ethra value aano return cheyyandath athrem cheyyaaam.. kuudutha value koduthaal 
                                             # repeated aayitt verum error verilla.

# students = ['sayana','navaneetha','nidha','ziyada','haifa','nivin','sanika']
# random.shuffle(students)
# print(students)

# students = ['sayana','navaneetha','nidha','ziyada','haifa','nivin','sanika']
# print(random.sample(students, k=2))     # random aayittulla outputs kittum... choices  pole thanne ... but illathinekkal 
                                          # value koduthaal error verum .. 

# students = ['sayana','navaneetha','nidha','ziyada','haifa','nivin','sanika']
# random.seed(10)                         # same value thanne kittaan vendi seed use cheyyam ...
# print(random.randint(1,100))        


""" datetime module """

# import math 

# print(datetime.datetime(2026,4,8))      # first year,month,date ingne kodukkanam.

from datetime import *
# print("Current Date and Time : ", datetime.now())                  # current date and time 

# print(" Current Year : ", datetime.now().year)                     # cuurent year kaanan

# print(" Current Month : ", datetime.now().month)                   # cuurent Month kaanan

# print(" Current Day : ", datetime.now().day)                       # cuurent Day kaanan

# print(" Current Time : ", datetime.now().time())                   # cuurent time kaanan

# print(" Current Hour : ", datetime.now().hour)                     # cuurent hour kaanan

# print(" Current Minute : ", datetime.now().minute)                 # cuurent minute kaanan

# print(" Current Second : ", datetime.now().second)                 # cuurent second kaanan

# print(" Current Microsecond : ", datetime.now().microsecond)       # cuurent Microsecond kaanan

# print("Today's Date :", date.today())           # today's date kanan 



# dt = datetime.now()
# print(dt)

# print("%Y   -> ", dt.strftime("%Y"))     # year,full  (ex: 2026)
# print("%y   -> ", dt.strftime("%y"))     # year,short (ex: 26)
# print("%m   -> ", dt.strftime("%m"))     # month number (ex: 04 (means april))
# print("%B   -> ", dt.strftime("%B"))     # month name (full) (ex: april)
# print("%b   -> ", dt.strftime("%b"))     # month name (abbreviation) (ex: apr)
# print("%d   -> ", dt.strftime("%d"))     # Day of month (ex : 08 (todays date))
# print("%A   -> ", dt.strftime("%A"))     # weekday name (full) (ex: Wednesday (today is wednesday))
# print("%a   -> ", dt.strftime("%a"))     # weekday name (abbr) (ex: wed )
# print("%H   -> ", dt.strftime("%H"))     # hour (24 hour)  (ex: 10 (which hour that time))
# print("%I   -> ", dt.strftime("%I"))     # hour (12 hour)  (ex: 10 (train time))
# print("%p   -> ", dt.strftime("%p"))     # AM/PM    (ex: AM)
# print("%M   -> ", dt.strftime("%M"))     # Minute   (ex : 5)
# print("%S   -> ", dt.strftime("%S"))     # Second   (ex: 33)
# print("%f   -> ", dt.strftime("%f"))     # Microsecond  (ex:747039)
# print("%z   -> ", dt.strftime("%z"))     # UTC offset
# print("%Z   -> ", dt.strftime("%Z"))     # Timezone name
# print("%j   -> ", dt.strftime("%j"))     # day of year 
# print("%U   -> ", dt.strftime("%U"))     # week number ( sunday first )
# print("%W   -> ", dt.strftime("%W"))     # week number ( monday first)
# print("%c   -> ", dt.strftime("%c"))     # locale's date and time 
# print("%x   -> ", dt.strftime("%x"))     # locale's date
# print("%X   -> ", dt.strftime("%X"))     # locale's time 




""" after 7 days """

# today = datetime.today()
# print(today)
# after_7days = today + timedelta(days =7)
# print(after_7days)


""" after 2 hours """

# today = datetime.today()
# time_after_2 = today + timedelta(hours = 2, minutes = 20)
# print(time_after_2)



""" dob vechitt ethra days aa live cheyyunnu nn nokkaan """

# dob = date(2006,5,14)
# today = date.today()
# age_days = today - dob
# print("Age in days :", age_days.days)
































































































