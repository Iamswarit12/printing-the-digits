num = int(input("Enter a number :  "))
str1 = 0

while num > 0:
    str1 = str1  +  1
    num = num // 10

print(str1)