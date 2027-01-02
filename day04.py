# a = input("enter first number:") #input comes in string format
# b = input("enter the second number:")
# print(a+b)

# print(type(a))
# print(type(4))
# print(type(4.5))


#implicit conversion
print(1+2.5)
print(1+4+0j)
#explicit conversion
print(int('32')+1)
print(complex(4))
print(list('Hello'))

#type conversion is not a permanenet operation
a=4.4
print(int(a))
print( a)

first_num=input("enter first num ")
second_num=input("enter second num ")

result=first_num+second_num
print(result)

 #type conversion
first_num=int(input("enter first num"))
second_num=int(input("enter second num"))
result= first_num + second_num
print(result)


#literals:
#literals is a raw data given to a variable
#we have different type of literals:
# numeric literals
# string literals
# boolean literals
# special literals

#Numeric literals:

a = 0b1010 #binary literal
b = 100    #decimal literal
c = 0o310  #octal literal
d = 0x12c  #hexadecimal literal

print(a,b,c,d)

#float literal
float_1=10.5
float_2=1.5e2
float_3=1.5e-3

print(float_1,float_2,float_3)

#complex literal

x=3.14j
print(x,x.imag,x.real)


# string literal

string = 'this is python programming'
strings = "it is interpreted lang"
multiline_string="""at the end everything works out """
unicode= u"\U0001F600\U0001F606\U0001F923"
raw_str = r"raw\n <head>"

print(string,strings,multiline_string,unicode,raw_str,sep='\n')


#boolean literal
a=True + 4 #implicit conversion where true is 1
b=False + 3 #implicit conversion where false is 0
print("a:",a)
print("b:",b)

#special literal
#none is used to declare variable in python whose value is currently not known

k=None
print(k)