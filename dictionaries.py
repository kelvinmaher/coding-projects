'''
Kelvin Maher
10/3/24
'''

'''
phonebook = {'kel' : 400891, 'mama' : 680089}

phonebook['ashley'] = 500212

#print(phonebook['ashley'])

phonebook['kel'] = 443088

#print(phonebook['kel'])

#create a custom function

def spam_call(user_number, msg):
	virtual_phone = sys.open_phone_app
	virtual_phone. call()
	

for key in phonebook:
	print(phonebook[key])
	automated_msg = 'jugger'
	spam_call = (phonebook[key] , automated_msg)
'''

'''
def add_four(number):
	new_number = number + 4
	return new_number
	
print(add_four(3))	
'''

'''
#print all even numbers between 0 and 25 (inclusively)

for number in range(0,25+1):
	if number % 2 == 0:
		print(number)
		
value = 0 
while value <= 25:
	if value % 2 == 0:
		print(value)
	value += 1

#print all even numbers between 10 and 125 (exclusevily)

value = 10 + 1
while value <= 125 - 1:
	if value % 2 == 0:
		print(value)
	value += 1
'''

'''
#print all even values between x and y 

def even_printer(lower_num,upper_num):
	number = lower_num
	while number <= upper_num:
		if number % 2 == 0:
			print(number)
		number += 1
		
#print all even numbers between 0 and 25 (inclusively)

even_printer(0,25)
'''

'''
#write a function that prints all the odd numbers not divisble by 3

def odd_printer(lower_num,upper_num):
	lyst = []
	number = lower_num
	while number <= upper_num:
		if number % 2 != 0:
			if number % 3 != 0:
				lyst.append(number)
		number += 1
	print(lyst)

#print odd numbers nor divisble by 3 between 10 and 30

odd_printer(10,30)


def add_three(numb):
	return numb + 3

def times_two(numb):
	return numb * 2

x = 4 
print(x)

x = add_three(x)
print(x)

x = times_two(x)
print(x)


#from math import sqrt
from dictionaries import times_two

print(times_two(4))

'''

def add_values (value1, value2 = 0, value3 = 0):
	return value1 + value2 + value3
	


x = add_values(5)

print(x)

def greeting(name, age = 'unknown'):
	msg = ''
	msg += (f'Hello {name}. \n')
	if age == 'unknown':
		msg += ('what is your age?')
	else:
		msg += (f'You are {age} years old?')
	return msg
	

print (greeting('kel', 20))


