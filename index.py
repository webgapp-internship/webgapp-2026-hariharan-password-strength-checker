# # a=int(input("enter your number"))
# #  b=int(input("enter your number"))
# #  c=a+b
# #   print(c)
# # a=int(input("enter a number"))
# # if (a>50):
# #     print("pass")
# # elif (a<50):
# #     print("fail")
# # else:
# #     print("not valid")
# # password="harry"
# # x=input("enter your password")
# # if (x==password):
# #     print("login welcome")
# # else:
# #     print("try again")
# # x=int(input("enter a number"))
# # if (x%2==0):
# #     print("even") 
# # else:
# #     print("odd")
# # x=input("enter your name")
# # if (len(x)>7):
# #     print("name is too longer")
# # elif(len(x)<7):
# #     print("name is too short")
# # else:
# #     print("name is correct",x)
# # x=input("enter your name")
# # count=0
# # for i in x:
# #     count=count+1
# # print(count)
# # if (count>7):
# #     print("name is too longer")
# # elif(count<7):
# #     print("name is too short")
# # else:
# #     print("name is in correct lenght",x)
# # monthlysal=int(input("enter the montly salary:"))
# # yearlysal=int(input("enter the yearly salary:"))
# # if monthlysal>=30000 and yearlysal>=40000:
# #      print("eligible for loan")
# # else:
# #      print("not eligible for loan")
# # mark=int(input("enter the mark:"))
# # if mark>90:
# #     print("grade s")
# # elif mark>80 and mark<90:
# #     print("grade a")
# # elif mark>65 and mark<80:
# #     print("grade b")
# # elif mark>40 and mark<65:
# #     print("grade c") 
# # else:
# #  print("fail")
# # vowels="aeiou"
# # username=input("enter your name")
# # count=0
# # for i in username:
# #     if i in vowels:
# #         count=count+1
# # print(count)
# # email="harry14@gmail.com"
# # if '@gmail.com' in email:
# #     print("Your email is valid")
# # else:
# #     print("Enter correct email")
# string="AC30BD40"
# let=""
# dig=""
# for i in string:
#     if i.isalpha():
#         let=let+i
#     elif i.isdigit():
#         dig=dig+i
# print(let)
# print(dig)
# sumdigits=0
# for k in dig:
#     sumdigits=int(k)+sumdigits
# newchar=let+str(sumdigits)
# print(newchar)
# num=int(input("enter your number"))

# num=int(input("enter a number"))
# count=0
# for i in range(num,0,-1):
#     count=count+i
# print(count)
# def add(a,b):
#     c=a+b
#     print(c)
# add(10,30)
# add(100,100)

# def check_password_strength(pwd):
#     import re
#     if (len(pwd) >= 8 and
#         re.search(r"[A-Z]", pwd) and
#         re.search(r"[a-z]", pwd) and
#         re.search(r"[0-9]", pwd) and
#         re.search(r"[!@#$%^&*()_+]", pwd)):
#         return "Strong"
#     return "Weak"

# print(check_password_strength("Hello@123")) 

# correct_user = "admin"
# correct_pass = "1234"

# while True:
#     user = input("Enter username: ")
#     pwd = input("Enter password: ")

#     if user == correct_user and pwd == correct_pass:
#         print("Login Successful")
#         break
#     else:
#         print("Wrong credentials, try again!")
# rows = 5
# for i in range(1, rows + 1):
#     for j in range(rows - i):
#         print("*",end="")
#     for k in range(i):
#         print(" ", end="")
#     print()
