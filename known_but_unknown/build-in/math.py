num = int((input("Enter a number :")))
numb = int(input("Enter a number :"))
num_1 = float((input("Enter a number :")))

#******Absolute****** 

#Returns absolute positive value 
#abs(v) converts the negative value into its positive magnitud

print(abs(num))

#-----------------------------------------------------------------------------------------------------------------#

#******round****** 

#The round() function rounds a floating-point number to the nearest integer or specified decimal places.
#round(number, digits)


print(float(round(num_1)))
print(float(round(num_1,2)))

#-----------------------------------------------------------------------------------------------------------------#

#******pow******

#Definition: The pow() function returns the power of a number
#pow(base, exponent)

print(pow(num,2))

#-----------------------------------------------------------------------------------------------------------------#

#******divmod*****

#The divmod() function returns both the quotient and remainder of a division.
#divmod(number1, number2)

print(divmod(num,numb))

#-----------------------------------------------------------------------------------------------------------------#

#*****max*****

#The max() function returns the largest value among the given values.
#max(values)

#*****min*****

#The min() function returns the smallest value among the given values.
#min(values)

#*****sum*****

#The sum() function adds all the elements in an iterable and returns their total.
#sum(iterable)

numbers = input("list:").split()
print(max(numbers))
print(min(numbers))
print(sum(numbers))



#--------------------------------------------------------------------------------------------#
