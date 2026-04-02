##hotel order  management system##

class User:
    bill=0
    def __init__(s,id,name,email,contact,city,password):
        s.id=id
        s.name=name
        s.email=email
        s.contact=contact
        s.city=city
        s.password=password

    def __str__(s):
        return str(s.id)+"\t"+s.name+"\t"+s.email+"\t"+s.contact+"\t"+s.city+"\t"+s.password


class Hotel:
    count=1
    userlist=[]
    def register(s):
        print("-----------Registation Form---------------")
        print("Enter  Name  Email  Contact City  Password")
        name=input()
        email=input()
        contact=input()
        city=input()
        password=input()
        u=User(Hotel.count,name,email,contact,city,password)
        s.userlist.append(u)
        Hotel.count=Hotel.count+1
##        for i in s.userlist:
##            print(i)
        print("--------------Registration successfull-----------------") 

    def veg(s):

        print("+-------------------------------------------------+")
        print("|sr.no   |     Dish  Name     |      Price        |")
        print("+-------------------------------------------------+")
        print("|   1    |     Palak Paneer   |      300          |")
        print("+-------------------------------------------------+")
        print("|   2    |   Veg tripal rice  |      400          |")
        print("+-------------------------------------------------+")
        print("|   3    |     veg Cripy      |      350          |")
        print("+-------------------------------------------------+")
        print("|   4    |     Mix Veg        |      200          |")
        print("+-------------------------------------------------+")
        print("|   5    |     Vada Pav       |      20           |")
        print("+-------------------------------------------------+")


    def non_veg(s):

        print("+-------------------------------------------------+")
        print("|sr.no   |     Dish  Name     |      Price        |")
        print("+-------------------------------------------------+")
        print("|   1    |   chicken briyani  |      300          |")
        print("+-------------------------------------------------+")
        print("|   2    |    tripal rice     |      250          |")
        print("+-------------------------------------------------+")
        print("|   3    |     chicken kabab  |      50           |")
        print("+-------------------------------------------------+")
        print("|   4    |     Fish Fry       |      150          |")
        print("+-------------------------------------------------+")
        print("|   5    |     chicken Fry    |      200          |")
        print("+-------------------------------------------------+")

    def menu(s,u):
        print("---------Welcome to food point ,"+u.name+"------------")
        c=True
        while c:
            print("Enter 1 for Veg Menu")
            print("      2 for Non_Veg Menu")
            print("      3 for Total Bill")
            print("      4 for Exist")
            y=int(input())
            if y==1:
                s.veg()
                while True:
                    print("Enter your order")
                    p=int(input())
                    q=int(input("Enter your quanity"))
                    if p==1:
                        u.bill=u.bill+(q*300)
                    elif p==2:
                        u.bill=u.bill+(q*400)
                    elif p==3:
                        u.bill=u.bill+(q*350)
                    elif p==4:
                        u.bill=u.bill+(q*200)
                    elif p==5:
                        u.bill=u.bill+(q*20)
                    else:
                        print("Please Select valid order sequence")
                    msg=input("Enter Y for Contineu and N for Stop")    
                    if msg=="N":
                        break
            elif y==2:
                s.non_veg()
                while True:
                    print("Enter your order")
                    p=int(input())
                    q=int(input("Enter your quanity"))
                    if p==1:
                        u.bill=u.bill+(q*300)
                    elif p==2:
                        u.bill=u.bill+(q*250)
                    elif p==3:
                        u.bill=u.bill+(q*50)
                    elif p==4:
                        u.bill=u.bill+(q*150)
                    elif p==5:
                        u.bill=u.bill+(q*200)
                    else:
                        print("Please Select valid order sequence")
                    msg=input("Enter Y for Contineu and N for Stop")    
                    if msg=="N":
                        break
            elif y==3:
                print("your name and contact is ",u.name,u.contact)
                print("total bill is :",u.bill)
            elif y==4:
                c=False
            else:
                print("Please select valid choice")
            
            
    def login(s):
        print("-------------login Form---------------")
        print("Enter  Email  and  Password")
        email=input()
        password=input()
        login_result=True
        for i in s.userlist:
            if i.email==email and i.password==password:
                s.menu(i)
                login_result=False
            if login_result:
                print("Invalid User Name and Password")
                
        
    def call(s):
        b=True
        while(b):
             print("enter 1 for registration.")
             print("      2 for Login.")
             print("      3 for Exist.")
             x=int(input())
             if x==1:
                 s.register()
             elif x==2:
                 s.login() 
             elif x==3:
                 b=False
             else:
                 print("please Select valid Choise")

h=Hotel()
h.call()
    
