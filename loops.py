# l=[1,2,3,4,5,6,7,8,9]
# x=int(input("enter a number to find from list:"))
# idx=0
# for i in l:
#     if x==i:
#         print("found at ",idx)
#         break
#     else:
#         print("not found")  
#     idx+=1 

# # 01) From the given array find largest number without using max inbuilt function. Arr=[5,8,10,15,85]
# Arr=[95,8,10,15,85]
# new=[]
# def second_larg(Arr,a=23):
#      larg=Arr[0]
#      for i in Arr:
#          if i>larg:
#             larg=i
#      print("largest number is :",larg)
#      Arr.remove(larg)
#      new=Arr.copy()
#      print(new)
    
#      return Arr
# print(second_larg(Arr))   
# print("THe second largest number is",second_larg(Arr)) 


# # 2-Find the count of each element from the array. arr=["apple","banana","orange","banana","pineapple","apple"]
# arr=["apple","banana","orange","banana","pineapple","apple"]

# ele_count={ }
# for i in arr:
  
#     if i in ele_count:
#         print(i)
#         ele_count[i]+=1
#     else:
#         ele_count[i]=1
# print(ele_count)             
    

#print even odd number usig loops
# for i in range(2,101,2):
#     # if (i%2!=0):
#     #     continue
#     print(i)


# #factorial
# n=(int(input("enter a number:")))
# sum=1
# i=1
# for i in range(1,n+1):
#     sum=sum*i
#     i+=1 
# print(sum)

# # classes
# class Student:
#    def __init__(self,name,marks):
#       self.name=name
#       self.marks=marks
#       print("This is  AVG student marks ")

#    def avg(self):
#       sum=0
#       for i in self.marks:
#         sum+=i
#       print("student marks AVG is: ",sum/3)



# s1=Student("vivek",[95,96,96])
# s1.avg()    
   


# class Account:
#     def __init__(self,bal,acc_no):
#         self.balance=bal
#         self.account_no=acc_no


#     def debit(self):
#         self.deb=int(input("enter amount to debit"))
#         self.balance=self.balance-self.deb
#         print(self.balance)


#     def credit(self):
#         self.cred=print("cred  amount to in :",self.acc_no))
#         self.balance+=    

# amt=Account(10000,78688)
# amt.debit()

        
# def fact(n):
#     if n==0 or n==1:
#         return 1
#     for i in range(1,n):
#         n=i*(n-1)
#     return n

# print(fact(2))        
        
# # inter view questions
# def append_item(item, lst=[]):
#     lst.append(item)
#     return lst

# print(append_item(1))
# print(append_item(2))
# print(append_item(3,[]))
# print(append_item(4))


# # Shallow Copy
# import copy

a = [[1, 2], [3, 4]]
# b = copy.copy(a)
# print(b)

# b[0].append(99)

# print(a)  # [[1, 2, 99], [3, 4]]

# Deep Copy
# import copy
# c = copy.deepcopy(a)
# c[0].append(100)
# print(a)  # unchanged
# a=1
# b=3
# c=4kbv vbjkojkvb cbkl;
# print(a,b,c)
l=[1,2,3,4]
# a=list(input("enter a number:"))
# l.append(a)
      
# print(l)

# class Student:
#     def __init__(self,name,marks):
#         self.name=name,
#         self.marks=marks


# s1=Student("vivek",[98,69,97])
# print(s1.name,s1.marks)



# class Account:
#     Bank_name="**Your bank Justone😇 Bank🏦***"

#     def __init__(self,Acc,bal):
#         self.Acc=Acc
#         self.bal=bal

#     def deb(self,wid):
#         wid=int(input("enter amount to widraw "))
#         self.bal=self.bal-wid
#         print("remaining balance is ",self.bal)

#     def cred(self,credit):
        
#         self.bal=self.bal+credit
#         print("total balance is :",self.bal)    

#     def getbal(self):
#         return self.bal 


# A1=Account(12345,1000000) 
# print(A1.Bank_name )
# A1.deb(1000)
# A1.cred(760000)
# A1.getbal()     



class Car:
    @staticmethod
    def car_start():
        print("car started")

    
    @staticmethod
    def car_stop():
        print("car stopped")



class toyotacar(Car):

    def __init__(self,name):
        self.name=name


class Fortuner(toyotacar):
    def __init__(self, type):
        self.type=type        
c1=Car()
c3=Fortuner("ev")
c3.car_start()
c3.car_stop()
