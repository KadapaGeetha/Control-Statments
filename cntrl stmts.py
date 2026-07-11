# Check Even or Odd
Number = int(input())
if Number % 2 == 0:
    print("Even number")
else:
    print("Odd number")

#2. Divisible by 5 but Not by 10
Number = int(input())
if Number % 5 == 0 and Number % 10 != 0:
    print("Satisfy")
else:
    print("Not Satisfy")

#Biggest Among Two Numbers
a = int(input("Enter a: "))
b = int(input("Enter b: "))
if a > b:
    print("Biggest is:", a)
else:
    print("Biggest is:", b)

# Smallest Among Two Numbers
a = int(input())
b = int(input())
if a < b:
    print("Smallest is:", a)
else:
     print("Smallest is:", b)

#Divisible by 2, 3, and 6
number = int(input("Enter a number: "))
if number % 2 == 0 and number % 3 == 0:
    print("Satisfy")
else:
    print("Not Satisfy")

#Voting Eligibility
age = int(input("Enter age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

#7. Student Pass/Fail Based on All Subjects >= 35
maths = int(input())
physics = int(input())
chemistry = int(input())
if maths >= 35 and physics >= 35 and chemistry >= 35:
    print("Pass")
else:
    print("Fail")

#Student Pass if Passed Any One Subject (>= 35)
maths = int(input())
physics = int(input())
chemistry = int(input())
if maths >= 35 or physics >= 35 or chemistry >= 35:
    print("Pass")
else:
    print("Fail")

#9. Student Pass if Passed Any Two Subjects
maths = int(input())
physics = int(input())
chemistry = int(input())
count = 0
if maths >= 35:
    count += 1
if physics >= 35:
    count += 1
if chemistry >= 35:
    count += 1
if count >= 2:
    print("Pass")
else:
    print("Fail")

#10. Biggest Among Three Numbers
a= int(input())
b= int(input())
c= int(input())
if a > b and a > c:
    print("Biggest is:", a)
elif b > c:
    print("Biggest is:", b)
else:
    print("Biggest is:", c)

#Smallest Among Three Numbers
a= int(input())
b= int(input())
c= int(input())
if a < b and a < c:
    print("Smallest is:", a)
elif b < c:
    print("Smallest is:", b)
else:
    print("Smallest is:", c)

#Perfect Square or Not
number = int(input())
root = int(number ** 0.5)
if root * root == number:
    print("Perfect square")
else:
    print("Not perfect square")

#Cars Required for Members (Max 5 per car)
members = int(input())
if members % 5 == 0:
    cars = members // 5
else:
    cars = members // 5 + 1
print("Cars needed =", cars)

#Second Biggest Among Three Numbers
a= int(input())
b= int(input())
c= int(input())
if (a >= b and a <= c) or (a <= b and a >= c):
    print("Second biggest:", a)
elif (b >= a and b <= c) or (b <= a and b >= c):
    print("Second biggest:", b)
else:
    print("Second biggest:", c)

#Leap Year or Not
year = int(input())
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap year")
else:
    print("Not leap year")
