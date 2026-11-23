

name = "abhi"
age =22
marks =25.5
passed = True

#type
print(type(age))

a= 24
b= "abhii"
print(type(a))


#operators

#(odd or even)

a=23
if a%2==0:
 print("even")
else:
 print("odd")

 #Strings, lists, tuples and dictionaries

 s= "HELLO"
 print(s[0])
 print(s[::-1])
 print(s[0:-3])
 print(s[0:3])

 #list
 a=[10,20,30]
 a.append(40)
 print(a)

 #tuple
 a=(10,20,30)
 print(a[2])

 #Dictionary
 a = { "name":"abhi" ,"mark":15}
 print(a["name"])
 print(a["mark"])

 #List comprehension

 #create a list

 a = [x for x in range(1,6)]
 print(a)


 #With a condition:


 a =[x for x in range(1,6) if x%2 == 0 ]
 print(a)


 #if, else and elif

 #(check no. even or odd)

 a = 20
 if a%2 ==0:
  print("even")
 else:
  print("odd") 


  #print(result)
  #marks= 20
  #if marks >= 35:
   #print("pass")
  #else:
   #print("fail") 

   #Positive, negative or zero

a = -5

if a > 0:
   print("positive")

elif a < 0:
    print("negative") 

else:
    print("zero")       


#loops

#for loop

#for i in range(1,5):
# print(i)

#for i in range(1,6,2):
 #  print(i)

#for i in range(0,6,-1):
  #print(i)  

#print 1 to 10 
for i in range(1,11):
  print(i)    

#Print even numbers from 1 to 10   
for i in range(2,11,2):
  print(i)


#Sum of numbers from 1 to 5
s=0
for i in range(1,5):
    s=s+i
print(s) 


#Multiplication table
n = 5
for i in range(1,11):
  print(n,"x", i, "=" ,n*i)


#while loop
i=1
while i<=5:
  print(i)
  i=i+1
