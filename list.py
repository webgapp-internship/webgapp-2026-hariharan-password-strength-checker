
# # # # num=[10,20,30,40]

# # # # for i in num:
# # # #     print(i)

# # # nums = [1, 2, 3, 4]
# # # rev = []

# # # for i in nums:
# # #     rev = [i] + rev
# # #     print(rev)

# # # print("Reversed:", rev)

# # # nums = [1, 2, 2, 3, 4, 4]
# # # unique = []

# # # for i in nums:
# # #     if i not in unique:
# # #         unique.append(i)


# # # print(unique)

# # # a=[1,2,3,4]
# # # a[2]=10
# # # print(a)

# # students = {}

# # while True:
# #     print("1. Add Student")
# #     print("2. View Students")
# #     print("3. Search Student")
# #     print("4. Delete Student")
# #     print("5. Exit")

# #     choice = input("Enter choice: ")

# #     if choice == "1":
# #         roll = input("Enter Roll No: ")
# #         name = input("Enter Name: ")
# #         mark = input("Enter Marks: ")

# #         students[roll] = {
# #             "name": name,
# #             "mark": mark
# #         }

# #         print("Student Added!")

    
# #     elif choice == "2":
# #         if len(students) == 0:
# #             print("No records found")
# #         else:
# #             for roll in students:
# #                 print("Roll:", roll,
# #                       "Name:", students[roll]["name"],
# #                       "Marks:", students[roll]["mark"])

# #     elif choice == "3":
# #         roll = input("Enter Roll No: ")

# #         if roll in students:
# #             print("Found:", students[roll])
# #         else:
# #             print("Student not found")

   
# #     elif choice == "4":
# #         roll = input("Enter Roll No: ")

# #         if roll in students:
# #             del students[roll]
# #             print("Deleted successfully")
# #         else:
# #             print("Student not found")

  
# #     elif choice == "5":
# #         print("Exiting...")
# #         break

# #     else:
# #         print("Invalid choice")
# # name=input("")
# # odd=""
# # even=""
# # result=""
# # for index,value in enumerate(name,start=1):
# #     if index % 2 != 0:
# #         odd=odd+value
# #     else:
# #         even=even+value
# # result = odd +" "+ even
# # print(result)
# # f = open("file.txt", "r")
# # print(f.read())   # read full file
# # f.close()
# # f = open("file.txt", "w")
# # f.write("Hello Subash!!")
# # f=open("file.txt","a")
# # f.write("\nwelcome to python file handling")
# # f.close()

# # z="CodEkaTa"

# # for x in z:
# #     if (x==z.isupper()):
# #         print(x.lower())
# #     elif x==z.islower():
# #         print(x.upper())
# #     else:
# #         print(x)
# # name=input()
# # result=""
# # for i in name:
# #     if i.islower():
# #         result=result+i.upper()
# #     elif i.isupper():
# #         result=result+i.lower()
# #     else:
# #         result=result+i
# # print(result)

# # name="hari haran"
# # count=0
# # for i in name:
# #     count=count+1
# # print(count)

# # day=input("enter the day")

# # if day=="monday":
# #     print("working day")
# # elif day=="tuesday":
# #     print("working day")
# # elif day=="wednesday":
# #     print("working day")
# # elif day=="thrusday":
# #     print("working day")
# # elif day=="friday":
# #     print("working day")
# # else :
# #     print("holiday")

# # x=input("enter a day to tell holiday or not : ")
# # a=x.lower()
# # if a=="sunday" or a=="saturday":
# #     print("it is holiday")
# # else:    
# #     print("it is not holiday")

# # name=input("enter your name : ")
# # unique=[]
# # for i in name:
# #      if i  not in unique:
# #        unique.append(i)
# # print(unique)

# nums = "hari"
# rev = ""

# for i in nums:
#     rev = i + rev
# print("Reversed:", rev)

import qrcode
from PIL import Image
data = "https://www.dropbox.com/scl/fi/0j6f5nvb2gwrzen7ra43f/IMG-20260314-WA0003.jpg?rlkey=07hvmn7gw8zvi1ry6pocvsqpo&st=ouml3gsp&dl=0"
qr = qrcode.make(data)
qr.show()