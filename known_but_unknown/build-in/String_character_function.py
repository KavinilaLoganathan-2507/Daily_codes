#*****chr******
#The chr() function converts an integer (Unicode code point) into its corresponding character.
#chr(number)

a = 65

b = chr(a)

print(b)

#output A

# 65	A
# 66	B
# 97	a
# 98	b
# 48	0
# 49	1

#******ord******
#The ord() function converts a single character into its corresponding Unicode integer value.

a = 'A'

b = ord(a)

print(b)

#ouput 65

#********ASCII*******
#The ascii() function returns a string representation of an object, replacing non-ASCII characters with escape sequences.
#ascii(object)

a = "Python"
b = ascii(a)

print(b)

#output 'Python'

a = "café"
print(ascii(a))

#output'caf\xe9'

#*******format()********
#The format() function inserts values into placeholders and returns a formatted string

#"string {}".format(value)

name = "Kavinila"
age = 20

print("My name is {} and I am {} years old".format(name, age))

#My name is Kavinila and I am 20 years old
#format() helps you insert and display values neatly inside strings.

# Syntax	Meaning
# {}	Default formatting
# {:d}	Integer formatting
# {:f}	Floating-point formatting
# {:.2f}	2 decimal places
# {:10}	Minimum width of 10 characters
