number = int(input("enter your number:"))
i=1;

while i<11:
    print(number,"*",i,"=",number*i);
    i+=1;


#Range function:
print(list(range(1,10)))
print(list(range(9)))
print(list(range(2,16,2)))
print(list(range(10,0,-1)))

#sequence:
#sets ,list,dictionaries all are sequences

for i in range (1,11):
    print(i)

for i in  "kolkata":
    print(i)

for i in [1,2,3,4,5]: #list
    print(i)

for i in (1,2,3,4):  #tupple
    print(i)

for i in {1,2,3,4,5}: #sets
    print(i)

rows = int(input("enter the number of rows:"))
for i in range(1,rows+1):
    for j in range(0,i):
        print("*",end=" ")
    print(" ")