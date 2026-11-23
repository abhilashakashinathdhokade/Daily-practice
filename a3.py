#Program 1: Check whether a string is a palindrome

s = "madam"
if s==s[::-1]:
    print("is palinderome")
else:
    print("is not palindrome")

#Program 2: Find the sum of list elements   

a=[10,20,30]
print(sum(a))

#Program 3: Find the largest element
a=[1,2,3,4,5]
print(max(a))

#Program 4: Print only even numbers from a list
a=[1,2,3,4,5,6]
for i in a:
    if i%2 == 0:
        print(i)


#Program 5: Print dictionary keys and values
d = {"a": 10, "b": 20}

for k, v in d.items():
    print(k,v)

#Create square in list
a=[x*x for x in range(1,6)]
print(a)

#Select even numbers
a=[x for x in range(2,11,2)]
print(a)

#Convert strings to uppercase
a=["abhi","atharv","amit"]
b=[a.upper() for a in a]
print(b)
    
    