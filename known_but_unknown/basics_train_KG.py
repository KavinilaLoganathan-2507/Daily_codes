#num 1 to 100
num = int(input())
for i in range (1,num+1):
    print(i)

#Even numbers between 100
num = int(input())
#for i in range (2,num+1,2)
for i in range (1,num+1):
    if i%2 == 0 :
        print(i)
#2
#4

#Odd numbers
num = int(input())
for i in range(1,num+1,2):
    print(i)

#1
#3
#5

# sum of 1 to n
n = int(input())
add = 0
for i in range (1,n+1):
    add = add + i
print(add)   

#3
#6
    
print("Hello", "World")
#Hello World
for i in range(5):
    print(i)
#0
# 1
# 2
# 3
# 4
a = int(input('Enter a value: '))

for i in range(a+1):
    print(i)
# Enter a value: 2
# 0
# 1
# 2

val = int(input('Enter a value: '))

for i in range(1 , val+1 , 2 ):
    print(i)
# Enter a value: 5
# 1
# 3
# 5

#Tables
num = int(input("Value:"))
for i in range(1,11):
    print(num , "X" , i , "=" , num*i)

#Factorial 

num = int(input())
fact = 1
for i in range(1,num+1):
    fact = fact*i  
print(fact)

# Count the number digits 

num = int(input("Enter a number greater than 0 :"))
count = 0

if num == 0:
    count = 1

while num > 0:
    count += 1        
    num = num // 10  

print("Total digits:", count)

num = int(input("Enter a number greater than 0 :"))
count = 0

 
# num = int(input("Enter a number greater than 0 : "))
# count = 0

# for digit in str(num):
#     count += 1

# print("Total digits:", count)

# if num == 0:
    count = 1

while num > 0:
    count += 1        
    num = num // 10  

print("Total digits:", count)

# Reverse the digits 

num = int(input())

reverse = 0

#n = input()
#print(n[::-1])

while num > 0:
    last_digit = num % 10
    reverse = reverse * 10 + last_digit
    num = num // 10

print(reverse)

# Prime numbers

num = int(input("Enter a number :"))
if num <= 1:
    print(num, "is not a prime number")
else:
    for i in range(2, num): #(2,(num**0.5) +1)
        if (num % i) == 0:
            print(num, "is not a prime number")
            break
    else:
        print(num, "is a prime number")

    # right triangle
num = int(input())

for i in range(1,num+1):
    print("*" * i)

# 5
# *
# **
# ***
# ****
# *****

    # inverted triangle
num = int(input())

for i in range(num, 0, -1):
    print("*" * i)

# 5
# *****
# ****
# ***
# **
# *

#Right Aligned triangle 
num = int(input())
for i in range (1,num+1):
    for j in range(1,num-i+1):
        print(" " , end="")
    print("*" * i)

# 5
#     *
#    **
#   ***
#  ****
# *****

#Printing star 
num = int(input())
for i in range (1,num+1):
    for j in range(1,i+1):
        print("*", end = " ")
    print("*" , end =" ")


#-----------------------------------------------------------------------------------------------------#
#seccond largest number in list 
val = input("Enter spaced numbers :").split()
sr = sorted(val)
print(sr[-2])

#min max values of list 
val = list(map(int, input("Enter spaced numbers : ").split()))
print("maximum value", max(val))
print("minimum value", min(val))

# both reminder and qu
num = int(input("Enter a number"))
numb = int(input("Enter a number"))
print(divmod(num,numb))

#powers of values in list 


val = list(map(int, input("Enter spaced numbers : ").split()))
p = int(input("Enter the power : "))

for num in val:
    print((pow(num, p)))

#abs of list 

val = list(map(int, input("Enter spaced numbers : ").split()))
for num in val:
    print((abs(num)))

#average of values in list 

val = list(map(int, input("Enter spaced numbers : ").split()))
size = len(val)
avr = sum(val)

print("avg" , avr/size)


#find value of 70 in chr 

print(chr(70))
# Output: F

#switch case 

num_1 = (input("Enter first number :"))
num_2 = (input("Enetr second number:"))
print("1.absolute of a number")
print("2.Rounding of")
print("3.powers")
print("4.divmod(Quotient, Reminder)")
print("5.Maximum")
print("6.Minimum")
print("7.Sum(addition)")
n = int(input("Enter the number for executing operation:"))

match n:
    case 1:
        print("Absolute values:", abs(int(num_1)), "and", abs(int(num_2)))
    case 2:
        print("Rounded values:", round(float(num_1)), "and", round(float(num_2)))
    case 3:
        print("Power (num_1 ^ num_2):", pow(int(num_1), (int(num_2))))
    case 4:
        print("Quotient and Remainder:", divmod(int(num_1), int(num_2)))
    case 5:
        print("Maximum:", max((int(num_1), int(num_2))))
    case 6:
        print("Minimum:", min(int(num_1), int(num_2)))
    case 7:
        print("Sum:", sum([(int(num_1)), int(num_2)]))
