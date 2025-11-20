'''a=int(input("enter the no"))
if(a>0):
    print("positive")
elif(a<0):
    print("negative")
else:
    print("zero")

b=int(input("enter the no"))
if(b%2==0):
    print("even")
else:
    print("odd")

c=int(input("enter the no"))
if((c%4==0) and (c%100!=0 or c%400==0)):
    print("leap ")
else:
    print("not a leap year")


d=int(input("enter 1"))
e=int(input("enter 2 no"))
if(d>=e):
    print(f"the greatest is {d}")
else:
    print(f"the greatest {e}")



f=int(input("enter the no"))
if(f>=18):
    print("done")
else:
    print("not")

g=int(input("enter the char"))
if(g=="A" or g=="E" or g== "I" or g=="o" or g=="U" or g=="a" or g=="e" or g=="i" or g=="o" or g=="u"):
    print("vowel")
else:
    print("consonant")

h=int(input("enter the no"))
if(h%5==0):
    print("divisible by 5")
else:
    print("not divisible")

i=(input("enter a no"))
if(len(i)==1):
    print("single")
elif(len(i)==2):
    print("double digit")
else:
    print("more than double digit")

j=int(input("enter the no"))
if(j>=40):
    print("student passed")
else:
    print("student failed")

k=int(input("enter the no"))
if(k%5==0 and k%7==0):
    print("divisible by 5 and 7")
else:
    print("not divisible by 5 and 7")


#ladder if and nested if

l=1
m=3
n=5
if(l>m and l>n):
    print(f"{l} is greatest")
elif(m>l and m>n):
    print(f"{m}is greatest")
else:
    print(f"{n} is greatest")


age=90
if(age<13):
    print("child")
elif(age>=13 and age<=19):
    print("teenager")
elif(age>=20 and age<=59):
    print("adult")
else:
    print("senior")

m=98
if(m>=90 and m<=100):
    print("A")
elif(m>=75 and m<=89):
    print("B")
elif(m>=50 and m<=74):
    print("c")
elif(m>=35 and m<=49):
    print("D")
else:
    print("fail")

s1=1
s2=4
s3=4
if(s1==s2==s3):
    print("equilateral")
elif(s1==s2 or s1==s3 or s2==s3):
    print("isosceles")
else:
    print("scales")

ch='a'
if(ch.isupper()):
    print("uppercase")
elif(ch.islower()):
    print("lowercase")
elif(ch.isdigit()):
    print("digit")
else:
    print("special character")

unit=178
if(unit<=100):
    res=unit*5
elif(unit>100 and unit<=200):
    res=unit*7
else:
    res=unit*10
print(res)

# WAP in Python to find greatest among 4 numbers using nested if

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))

if a > b:
    if a > c:
        if a > d:
            greatest = a
        else:
            greatest = d
    else:
        if c > d:
            greatest = c
        else:
            greatest = d
else:
    if b > c:
        if b > d:
            greatest = b
        else:
            greatest = d
    else:
        if c > d:
            greatest = c
        else:
            greatest = d

print("The greatest number is:", greatest)

a=int(input("enter the year"))
if((a%4==0) and (a%100==0 or a%400==0)):
    print("leap year and century")
else:
    print("not a leap year ")

w=int(input("enter the weight"))
if(w<18.5):
    print("underweight")
elif(w>=18.5 and w<=24.9):
    print("normal")
elif(w>=25 and w<=29.9):
    print("overweight")
else:
    print("obese")

# WAP in Python to find lowest among 3 numbers using nested if

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a < b:
    if a < c:
        lowest = a
    else:
        lowest = c
else:
    if b < c:
        lowest = b
    else:
        lowest = c

print("The lowest number is:", lowest)
'''

