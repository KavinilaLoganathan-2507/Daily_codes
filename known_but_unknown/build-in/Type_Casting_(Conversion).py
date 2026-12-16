#*****int*****

#The int() function converts a value into an integer (whole number).

#int(value)

a = 10.8
b = int(a)

print(b)
print(type(b))


#********float********
# float(value)
# he float() function converts a value into a floating-point number (decimal number).

a = 25
b = float(a)

print(b)
print(type(b))

#***********bool*********
#The bool() function converts a value into a Boolean value (True or False).
#bool(value)

a = 1
b = 0

print(bool(a))
print(bool(b))


# Value	Output
# bool(1)	True
# bool(0)	False
# bool(10)	True
# bool(-5)	True
# bool("")	False
# bool("Hello")	True
# bool([])	False


#******Complex*******
#The complex() function converts a number into a complex number containing real and imaginary parts.
#complex(real, imaginary)

x = complex(5, 3)
print(x)

# (5 + 3j)


#**********str**********
#The str() function converts a given value into a string (text) data type.
#str(value)

a = 100
b = str(a)

print(b)
print(type(b))

#*********list*********

#The list() function converts an iterable into a list (a collection of elements enclosed in square brackets).
#list(iterable)


# - List uses square brackets [].
# - List is mutable (you can modify its elements).
# - list() converts an iterable into a list.


a = (10, 20, 30)
b = list(a)

print(b)
print(type(b))

#tuples --> list

name = "Python"
print(list(name))

#word --> letters

#********tuple********

#The tuple() function converts an iterable into a tuple (a collection of elements enclosed in parentheses).
#tuple(iterable)

# - Tuple uses parentheses ().
# - Tuple is immutable (you cannot modify its elements after creation).
# - tuple() converts an iterable into a tuple.

a = [10, 20, 30]
b = tuple(a)

print(b)
print(type(b))

#list --> tuple

name = "CAT"
print(tuple(name))

#words --> letters 

#*******set*******
#The set() function converts an iterable into a set, which stores unique elements without duplicates.

#set(iterable)

# - Set uses curly brackets {}.
# - Sets do not allow duplicate elements.
# - Sets are unordered.
# - Sets are mutable.

a = [10, 20, 10, 30, 20]
b = set(a)

print(b)
print(type(b))

#{10, 20, 30}
# <class 'set'>

#********dict*****

#The dict() function creates or converts data into a dictionary containing key-value pairs.
#dict(iterable)

# - Dictionary stores data as key-value pairs.
# - Dictionary uses curly brackets {}.
# - Keys must be unique.
# - Dictionaries are mutable.

a = [("name", "Kavinila"), ("age", 20)]
b = dict(a)

print(b)
print(type(b))

# {'name': 'Kavinila', 'age': 20}
# <class 'dict'>

#******Frozenset*****

#The frozenset() function creates an immutable set that stores only unique elements.
#frozenset(iterable)

a = [10, 20, 10, 30]

b = frozenset(a)

print(b)
print(type(b))

# frozenset({10, 20, 30})
# <class 'frozenset'>
#The resulting collection cannot be modifie

a = frozenset([1, 2, 3])

a.add(4)
print(a)

# AttributeError

#********Bytes*********
#The bytes() function converts data into a sequence of bytes (binary data) that cannot be modified.

#bytes(source, encoding, errors)

a = "Python"
b = bytes(a, "utf-8")

print(b)
print(type(b))

# b'Python'
# <class 'bytes'>
#utf-8 is the encoding format.

a = bytes([65, 66, 67])
print(a)

# b'ABC'


#*********Bytesarray**********
#The bytearray() function creates a mutable sequence of bytes, meaning its values can be modified.

#bytearray(source, encoding, errors)

a = bytearray([65, 66, 67])

print(a)
print(type(a))

# bytearray(b'ABC')
# <class 'bytearray'>

a = bytearray([65, 66, 67])

a[0] = 68

print(a)

# bytearray(b'DBC')

