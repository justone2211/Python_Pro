# # Write a Python program to generate a random number.
# import random
# print(random.randint(1,1000))

# #Write a Python program to convert kilometers to miles.
# km=int(input("enter a km to convert into meter:"))
# var=1000
# kilo=km*var
# print(f"{km} ={kilo} meter")
lower = 1
upper = 100
print("Prime numbers between", lower, "and", upper, "are:")
for num in range(lower, upper + 1):
    # print(num)
    if num > 1:
        for i in range(2, num):
            print(i)
            if (num % i) == 0:
                break
        else:
            print(num)
                    



