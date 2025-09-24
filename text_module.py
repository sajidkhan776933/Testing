# def subtract(num1, num2):
#     return num1 - num2

#------------------------------------------------------------------------------

# def dividebyanumber(num1, num2):
#     try:
#         return {"success": True, "result": num1 / num2}

#     except ZeroDivisionError:
#         return {"success": False, "error": "cannot divide by zero"}
#     except Exception as e:
#         return {"success": False, "error": str(e)}
        
# result = dividebyanumber(8, 0)
# print(result)

#------------------------------------------------------------------------------

# def check_even_odd(list):
#     try:
#         for i in range(0, len(list)):
#             if list[i] % 2 == 0:
#                 print(list[i], "this is even")
#             else: 
#                 print(list[i], "this is odd")
#     except Exception as e:
#         print(f"This is an error {str(e)}")

# list = [8, 3, 5, 6, 7, 2, 9, 10, 12, 14, 16, 18, 20]
# result = check_even_odd(list)
#------------------------------------------------------------------------------

# num1 = int(input("enter your first number"))
# num2 = int(input("enter your second number"))
# sum = num1 + num2
# print("the sum of two number is:", sum) 

#------------------------------------------------------------------------------

#str = "muslim"
#ch = str[1]
#length = len(str)
# print(ch)
# print(length)
#print(str[1:4])
#------------------------------------------------------------------------------

# age = 18

# if(age>= 18):
#     print("You are eligible to vote")
#     print("You can drive")
# else:
#     print("You are not eligible to vote")
#     print("You cannot drive")

#------------------------------------------------------------------------------

# marks = int(input("enter your marks:"))

# if(marks >= 90):
#     print("A")
# elif(marks >= 80 and marks < 90):
#     print("B")
# elif(marks >= 70 and marks < 80):
#     print("C")
# elif(marks >= 60 and marks < 70):
#     print("D")
# else:
#     print("Fail")
#------------------------------------------------------------------------------

# a = int(input("Enter your first number: "))
# b = int(input("Enter your second number: "))
# c = int(input("Enter your third number: "))

# if(a>b and a>c):
#     print(" first is the largest number", a)
# elif(b>a and b>c):
#     print("second is the largest number", b)
# else:
#     print("thirs is the largest number", c)
#------------------------------------------------------------------------------

# marks = [30.4, 40.2, 56.3, 95.4, 56.3, 78.4, 45.3, "sajid", "delhi"]
# print(marks)
# print(marks[0]) <--print the value of index 0
# print(len(marks))  <--print the length of list
# print(marks[7])

# marks[7] = "rahil"
# print(marks)

# print(marks[1:4])   <--slicing on list

#------------------------------------------------------------------------------
# functions of list 
# list = [3, 4, 5, 6,1]
# list.append(7)       <---add 7 at the end of list
# print(list)

# list.sort() 
# print(list)

# list.reverse() <----reverse the list
# print(list)

# list.insert(2, 8) <---insert 8 on index 2
# print(list)
 
# list.remove(5) <----remove 5 element from list
# print(list)

# list.pop(3) <----remove element from index 3
# print(list)
#-------------------------------------------------------------------------------

#functions of tuple

#tuple = (3, 4, 5, 6, 1, 3)
#print(tuple[1]) print the value of index 1

#print(tuple[1:4]) slicing on tuple

#print(tuple.index(6))  to find the postion of element

#print(tuple.count(3))  # to count the number of element in tuple


#-------------------------------------------------------------------------------

#example 1  create a list of movies and take input from user to add movies to the list and print the list
# movies = []
# movies.append(input("Enter your first movie name : "))
# movies.append(input("Enter your second movie name : "))
# movies.append(input("Enter your third movie name : "))
# print(movies)


#example 2  check palindrome or not
# list1 = [1, 2, 3]
# list2 = [1, 2, 3]

# copy_list1 = list1.copy()
# copy_list1.reverse()

# if(copy_list1 == list1):
#     print("palindrome")
# else:
#     print("not palindrome")

#example 3  count the number of A's in the tuple
# grade = ("A", "B", "C", "D", "E", "A", "B", "C", "D", "E")
# print(grade.count("A"))
#-------------------------------------------------------------------------------

#we are study loops

# count = 1
# while count <=5:
#     print("Hello world")
#     count += 1 

# prints number from 1 to 5
# i=1
# while i<=5:
#     print(i)
#     i+=1
#     i 

# example 1 
#print the multiplication table of a number n.

# n = int(input("Enter the number :"))
# i = 1
# while i <= 10:
#     print(n*i)
#     i += 1

#example 2 
#print the elements of the following list using a loop:

# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# i = 0
# while i < len(nums):
#     print(nums[i])
#     i += 1

#example 3 
# found the x number in the list.

# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# x = 36
# i = 0
# while i < len(nums):
#     if(nums[i] == x):
#         print("found the number at :", i)
#     i += 1
#-------------------------------------------------------------------------------

# i = 1
# while i <= 5:
#   print(i)
#       if(i == 3):
#        break  #break statement is used:
#     i += 1

#-------------------------------------------------------------------------------

#print the odd numbers 
# i= 1 
# while i<= 10:
#     if(i% 2 == 0 ):
#         i += 1
#         continue  #continue the statement till the loop end.
#     print(i)
#     i +=1

#-------------------------------------------------------------------------------
#  print the even numbers
# i= 1 
# while i<= 10:
#     if(i% 2 != 0 ):
#         i += 1
#         continue  #continue the statement till the loop end.
#     print(i)
#     i +=1
#-------------------------------------------------------------------------------





















