var="i love india"
count=''
for i in var:
    # if i!=" ":
        if i in count:
            count[i]+=1
        else:
            count[i]=1
        
        
        
print(count)



# def OperationsBinaryString(str_input):
#     if str_input is None: return -1
#     res = int(str_input)
#     for i in range(1, len(str_input), 2):
#         op = str_input[i]
#         val = int(str_input[i+1])
#         if op == 'A': res &= val
#         elif op == 'B': res |= val
#         elif op == 'C': res ^= val
#     return res

# OperationsBinaryString("1C0C1C1A0B1")



# Problem 2: Rat Count HouseScenario: There are $r$ rats, 
# and each rat consumes unit amount of food. 
# You are given an array where each element represents the food available 
# in a house.Task: Find the minimum number of houses required to feed all the rats.
# Return $0$ if total food is insufficient, and $-1$ if the array is
# empty.Example: $r=7, unit=2, arr=[1, 2, 3, 4, 5, 6, 7]$.
# Python Logic:

# def rat_house(r, unit, arr):
#     if not arr: return -1
#     total_required = r * unit
#     sum_food = 0
#     for i, food in enumerate(arr):
#         sum_food += food
#         if sum_food >= total_required:
#             return i + 1
#     return 0

# print(rat_house(7,2,[1,2,3,4,5,6,7]))

