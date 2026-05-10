# cities=["peshawar","islamabad","lahore","karachi"]
# Heros=["shahid khan","jahangir khan","Arbaz khan","arshad khan"]
# def Showlen(list): # function defination

#     print(len(list))


# Showlen(cities)
# Showlen(Heros) # function call 
# # to print the element of the list in one line 
# def showlist(list):
#     for i in list:
#         print(i,end=" ") # end is used to print the element in one line
# showlist(cities)
# showlist(Heros)
#  # to print the table of the number
# def showtable(num):
#     for i in range(1,11):
#         print(f"{num} x {i} = {num*i}")
# showtable(5) 
# # to find the factorial of the number 
# def Factorial(num):
#     fact=1
#     for i in range(1,num+1):
#         fact=fact*i
#     return fact
# num=int(input("Enter a number to find its factorial ")) 
# print(Factorial(num))
# to convert the USD INTO PKR 
def converter(usd):
    PKRValue=usd*280
    return PKRValue
try:
    usd=float(input("how many american doller you have "))
except:
    print("please enter the valid number ")
print(converter(usd))
