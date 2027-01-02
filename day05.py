#Arithmetic operations:
x=5
y=5
print(x+y)
print(x-y)
print(x*y)
print(x/y)
print(x**y) #powerof
print(x//y) #integer division

#comparision operator/relational operator
print(x>y)
print(x<y)
print(x>=y)
print(x<=y)
print(x==y)
print(x != y)

#logical operators
x = True
y = False

print(x or y)
print(x and y)
print(not x)

#bitwise operators
x=2
y=3
print(x & y)
print(x | y)
print(x>>2)
print(y<<3)
print(~x)

#Assignment operator
a=3
print(a)

a+=3
print(a)
a-=1
print(a)
a*=3
print(a)
a/=3
print(a)


#identity operator: checks memory allocation is same or diff
a=3
b=3
print(a is b)

a="shreya"
b="shreya"
print(a is b)

a=[1,2,3]
b=[1,2,3]
print(a is b)

a="hello-world"
b="hello-world"
print(a is b)

#Membership operator
x="Delhi"
print("D" in x)
print("D" not in x)

x=[1,2,3]
print(3 in x)
print(5 in x)