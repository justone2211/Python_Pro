# # Find the count of each element from the array. 
# arr=["apple","banana","orange","banana","pineapple","apple"]
# count={}
# for i in arr:
#     if i in count:
#         count[i]+=1
#     else:
#         count[i]=1
# print(count)   


# # Reverse a string using for loop. String="Anushree"
# String="Anushree"
# reverse=''
# print(reverse)
# for i in String:
#     reverse=i+reverse
#     print("in for loop ",reverse)


# print("end",reverse)

# # From the given array find largest number without using max inbuilt function. Arr=[5,8,10,15,85]
# Arr=[5,8,10,15,1,85]
# max=Arr[0]
# for i in Arr:
#     if i>max:
#         max=i

# print(max) 




# # Find the unique character from the given array. arr=[5,6,5,6,7,7,8]  
# arr=[5,6,5,6,7,7,8] 
# # print(set(arr))
# lst=[]
# for i in arr:
#     if arr.count(i)==1:
#         print(i)

#     if i not in lst:
#            lst.append(i)   
# print(lst)

#     #  Merge two sorted array result should be also sorted. a=[5,6,7,8,9] b=[1,3,10,11,13]
# a=[5,6,7,8,9]
# b=[1,3,10,11,13]
# print(a+b)
# a.sort()
# b.sort()
# c=a+b
# c.sort()
# print(c)

#  Find the unique character from the given array. arr=[5,6,5,6,7,7,8]

# arr=[5,6,5,6,7,7,8]
# for i in arr:
#     if arr.count(i)==1:
#         print(i)


# input=[1,2,3,2,4,1,5]   output=[1, 2, 3, 4, 5]

# n=input("enter a your name:")
# cnt=len(n)
# print(cnt)
# print(n.count("v"))

a='1232111122446776'
d={}
# count=1
for i in a:
     if i in d:
          d[i]+=1
     else:
          d[i]=1 
print(d)              
          





