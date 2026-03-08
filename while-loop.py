#A while loop is used to continually run block of statements until a specific condition is met.
#while loops
#program to display numbers from 1 to 5
#initialize the variable
i = 1
n = 50
#while loop from i = 1 to 5 
while i <= n:
    print(i)
    i = i + 1

#infinite loop 
#age = 32
#while age > 18:
#    print("You can vote")

 #program to get the sum of first ten numbers 
num=int(input("Enter the number to find the sum"))
sum=0
for i in range (num + 1):
    sum=sum+i #can use sum+=i everything add i value to sum 
print("sum for first 10 natural numbers is", sum)