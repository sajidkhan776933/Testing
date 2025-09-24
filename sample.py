# search for the number x in this tuple using loop
num = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

x = 49
index = 1
for i in num:
    if(i == x):
        print("number found at :", index)
    index += 1



