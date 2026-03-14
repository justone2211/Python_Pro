# # 1-Write a Python program to get a string from a given string where all occurrences of its first char have been changed to '$', except the first char itself.
# # Sample String : 'restart'
# # Expected Result : 'resta$t'

# a='restart'
# b=a[0]
# a=a.replace(b,'$')
# print(a)
# c=b+a[1:]
# print(c)


# # 2--Write a Python program to get a string made of the first 2 
# # and the last 2 chars from a given a string. 
# # If the string length is less than 2, return instead of the empty string.
# a='vivek'
# if len(a)<2:
#     print('')
# else:
#     b=a[:2]+a[-2:]  
#     print(b)  


# # 3---Write a Python program to get a single string from two given strings, 
# # separated by a space and swap the first two characters of each string.
# a='vivek'
# b='yadav'
# c=a[1::-1]+a[2:]
# d=b[1::-1]+b[2:]
# output=c+' '+d
# print(output)

# # 4----Write a Python program to count the number of characters (character frequency)
# # in a string.
# # input='aabbccnnddhhjjaa'
# a='aabbccnnddhhjjaa'
# count=1
# result=''

# for i in range(1,len(a)):    
#     if a[i]==a[i-1]:
#         count+=1
#     else:
#         result+=a[i-1]+str(count)  
#         count=1  
# result+=a[-1]+str(count)
             
# print(result)

# # the dictionary method
# a='1232111122446776'
# d={}
# # count=1
# for i in a:
#      if i in d:
#           d[i]+=1
#      else:
#           d[i]=1 
# print(d)      
        
# # 5-----reverse the string
# a='vivek'
# rev=''
# for i in a:
#     rev=i+rev
#     print(rev)


# # 6------palindrom
# a='vijhghbv'
# rev=a[-1::-1]
# if a==rev:
#     print('its a palindrom ')
# else:
#     print("its not a palindrom")    

# # Count characters in string "i love india"
# n="i love indiaa"
# count=1
# res=''
# for i in range(1,len(n)):
#     if n[i]==n[i-1]:
#         count+=1
#     else:
#         res+=n[i-1]+str(count)
#         count=1
# res+=n[-1:]+str(count)        
# print(res)            

# char='vivek'
# n=''
# for i in char:
#     if i not in n:
#         n=n+i
# print(n)

